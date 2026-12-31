#!/usr/bin/env python3
"""claim-binder re-verification driver (stdlib only).

Executes reproduction handles and computes the four-way ClaimVerdict:
  Supported{artifacts,receipts} | Bounded{band,exclusion} | Refused{code,offender} | Unsupported

It judges SUPPORT, not truth. Unsupported is the alarm state: no handle, a handle
that could not run (CouldNotLook), or a handle that ran but failed to re-derive the
claimed value (drift). Every verdict is also emitted as a verdict-log/run/v1 CheckRun
row, so the binder's own run is journaled in the fleet's existing schema.

usage: reverify.py <bindings.jsonl> [--out DIR] [--only id,id] [--no-exec]
"""
import sys, json, hashlib, os, re, subprocess, time, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
WS = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))  # workspace root

CLAIM_CLASSES = {"measured-number","verdict-behavior","census","agreement-report","citation","registry-state"}
REFUSAL_CODES = {"REFUSE-STALE","REFUSE-BUDGET","REFUSE-INFEASIBLE","REFUSE-EVIDENCE",
    "REFUSE-MALFORMED","REFUSE-INCONSISTENT","REFUSE-ORIENTATION","REFUSE-DELTA",
    "REFUSE-UNCERTIFIED-CLAIM","REFUSE-RUNG"}

def now(): return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
def sha256_file(p):
    h=hashlib.sha256()
    with open(p,"rb") as f:
        for c in iter(lambda:f.read(65536),b""): h.update(c)
    return h.hexdigest()

def tree_fold(root, spec):
    """Re-derive a directory digest under a PINNED fold spec (the fleet has >1)."""
    files=[]
    for dp,dn,fn in os.walk(root):
        for f in fn:
            full=os.path.join(dp,f)
            rel=os.path.relpath(full,root).replace(os.sep,"/")
            if spec.get("include") and not any(rel.endswith(s) for s in spec["include"]): 
                if not spec.get("include_all"): continue
            files.append((rel, sha256_file(full)))
    style=spec["style"]; sort=spec["sort"]; trail=spec.get("trailing_newline",True)
    if sort=="path": files.sort(key=lambda e:e[0].encode())
    elif sort=="line": files.sort(key=lambda e:(e[1]+"  "+e[0]).encode())
    elif sort=="digest": files.sort(key=lambda e:e[1].encode())
    out=b""
    for rel,dig in files:
        if style=="sha256sum": line=dig+"  "+rel
        elif style=="mav2": line=rel+"\n"+dig
        else: raise ValueError("unknown fold style "+style)
        out+=line.encode()+(b"\n" if trail else b"")
    return hashlib.sha256(out).hexdigest(), len(files)

_cache={}
def run_command(h):
    key=(tuple(h["command"]), h.get("cwd","."))
    if key in _cache: return _cache[key]
    cwd=os.path.join(WS, h.get("cwd","."))
    try:
        p=subprocess.run(h["command"], cwd=cwd, capture_output=True, text=True,
                         timeout=h.get("timeout_s",600))
        res={"ran":True,"exit":p.returncode,"stdout":p.stdout,"stderr":p.stderr,"cause":None}
    except FileNotFoundError as e:
        res={"ran":False,"exit":None,"stdout":"","stderr":str(e),"cause":"broken_input"}
    except subprocess.TimeoutExpired:
        res={"ran":False,"exit":None,"stdout":"","stderr":"timeout","cause":"resource_limit"}
    _cache[key]=res
    return res

def extract(patterns, text):
    got={}
    for name,pat in patterns.items():
        m=re.search(pat, text)
        got[name]=m.group(1) if m else None
    return got

def coerce(v):
    if isinstance(v,str):
        s=v.strip()
        if re.fullmatch(r"-?\d+", s): return int(s)
        return s
    return v

def judge(b, res):
    """The algebra: return (verdict, detail)."""
    h=b["handle"]; exp=h.get("expect",{}); mode=exp.get("mode","values")
    if h["kind"] in ("none","literature"):
        return "Unsupported", {"cause":"no-handle","note":"no reproduction handle; claim rests on memory/prose"}
    if not res.get("ran"):
        return "Unsupported", {"cause":res.get("cause","could-not-look"),"note":res.get("stderr","")[:200]}
    text=res["stdout"]+"\n"+res["stderr"]
    got={k:coerce(v) for k,v in extract(exp.get("patterns",{}), text).items()}
    if exp.get("exit") is not None and res["exit"]!=exp["exit"]:
        # No evidence produced at all => could-not-look; evidence present but wrong => drift.
        produced=any(v is not None for v in got.values())
        cause="drift" if produced else "could-not-look"
        return "Unsupported", {"cause":cause,"note":f"exit {res['exit']} != expected {exp['exit']}",
                               "stderr":res["stderr"][:160],"got":got}
    if mode=="values":
        want=exp.get("values",{})
        mismatch={k:(got.get(k),v) for k,v in want.items() if got.get(k)!=v}
        if mismatch:
            produced=any(v is not None for v in got.values())
            cause="drift" if produced else "could-not-look"
            return "Unsupported", {"cause":cause,"mismatch":mismatch,"got":got}
        return "Supported", {"got":got,"artifacts":[a["sha256"][:16] for a in h.get("artifacts",[])]}
    if mode=="digest":
        want=exp["digest"]; g=got.get("digest")
        if g==want: return "Supported", {"digest":g}
        return "Unsupported", {"cause":"drift","expected":want,"got":g}
    if mode=="census":
        want=exp["count"]; g=got.get("count")
        if g==want: return "Supported", {"count":g}
        return "Unsupported", {"cause":"drift","claimed":want,"rederived":g}
    if mode=="bounded":
        g=got.get(exp["field"]); point=exp["point"]; band=exp["band"]
        if g==point: return "Supported", {"got":g}
        if g is not None and abs(g-point)<=band:
            return "Bounded", {"band":band,"observed":g,"point_claimed":point,
                               "note":"point claim not certified; evidence only encloses it within the declared band"}
        return "Unsupported", {"cause":"drift","observed":g,"band":band}
    if mode=="refusal":
        g=got.get(exp["field"]); code=exp["code"]
        if g==code: return "Refused", {"code":code,"offender":b["id"],"note":"re-verification refuses the claim with a closed code"}
        return "Unsupported", {"cause":"drift","expected_refusal":code,"got":g}
    return "Unsupported", {"cause":"unknown-expect-mode"}

def checkrun(b, verdict, detail, res, started, ended):
    status={"Supported":"pass","Bounded":"pass","Refused":"reject","Unsupported":"no_verdict"}[verdict]
    cause=None
    if verdict=="Unsupported":
        cause={"no-handle":"not_run","could-not-look":"broken_input","drift":"version_skew",
               "broken_input":"broken_input","resource_limit":"resource_limit"}.get(detail.get("cause"),"not_run")
    if verdict=="Refused": cause=None
    cov=None
    return {
        "check":b["id"], "tool":"claim-binder-prototype", "tool_version":"0.0.0",
        "started_at":started, "ended_at":ended,
        "exit_code":res.get("exit"), "status":status, "cause":cause,
        "coverage":cov, "peak_mem_bytes":None,
        "diagnostic":json.dumps(detail)[:400],
        "artifact":b["claim"]["ref"],
        "artifact_digest":(b["handle"].get("artifacts") or [{}])[0].get("sha256"),
        "timeline":[{"at":started,"event":"handle_start","detail":b["handle"]["kind"]},
                    {"at":ended,"event":"verdict","detail":verdict}],
        "extensions":{"claim_binder_verdict":verdict,"claim_class":b["claim"]["class"],
                      "provenance":b["claim"]["provenance"],"detail":detail}
    }

def main():
    path=sys.argv[1]
    out=os.path.join(HERE,"..","runs"); 
    if "--out" in sys.argv: out=sys.argv[sys.argv.index("--out")+1]
    only=set(sys.argv[sys.argv.index("--only")+1].split(",")) if "--only" in sys.argv else None
    noexec="--no-exec" in sys.argv
    os.makedirs(out,exist_ok=True)
    recs=[json.loads(l) for l in open(path,encoding="utf-8") if l.strip()]
    verdicts=[]; runs=[]
    for b in recs:
        if only and b["id"] not in only: continue
        started=now(); h=b["handle"]
        if noexec:
            res={"ran":False,"exit":None,"stdout":"","stderr":"no-exec","cause":"not_run"}
        elif h["kind"]=="command":
            res=run_command(h)
        elif h["kind"]=="digest-fold":
            root=os.path.join(WS,h["root"]); dig,n=tree_fold(root,h["fold"])
            res={"ran":True,"exit":0,"stdout":f"digest={dig} files={n}\n","stderr":"","cause":None}
        elif h["kind"]=="registry-census":
            art=os.path.join(WS,h["artifact"])
            if os.path.exists(art):
                d=json.load(open(art)); live=d.get("live")
                res={"ran":True,"exit":0,"stdout":f"count={live}\n","stderr":"","cause":None}
            else:
                res={"ran":False,"exit":None,"stdout":"","stderr":"census artifact missing","cause":"broken_input"}
        else:
            res={"ran":False,"exit":None,"stdout":"","stderr":"","cause":"not_run"}
        verdict,detail=judge(b,res)
        ended=now()
        verdicts.append({"id":b["id"],"claim_class":b["claim"]["class"],"provenance":b["claim"]["provenance"],
                         "ref":b["claim"]["ref"],"verdict":verdict,"detail":detail,"at":ended})
        runs.append(checkrun(b,verdict,detail,res,started,ended))
        print(f"{verdict:12s} {b['id']:34s} {detail.get('cause','') or detail.get('code','') or 'ok'}")
    with open(os.path.join(out,"verdicts.jsonl"),"w") as f:
        for v in verdicts: f.write(json.dumps(v,sort_keys=True)+"\n")
    with open(os.path.join(out,"run-log.jsonl"),"w") as f:
        for r in runs: f.write(json.dumps(r,sort_keys=True)+"\n")
    from collections import Counter
    c=Counter(v["verdict"] for v in verdicts)
    print("SUMMARY:",dict(c))
    print("wrote",os.path.join(out,"verdicts.jsonl"),"and run-log.jsonl (verdict-log/run/v1 rows)")

if __name__=="__main__": main()
