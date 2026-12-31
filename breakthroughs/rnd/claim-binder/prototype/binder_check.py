#!/usr/bin/env python3
"""claim-binder prototype checker (stdlib only).

Implements the load-time kill rule and canonical/digest verification for the
claim-binder/bind/v1 wire format. It judges SUPPORT, never truth (claim-surface
heritage): it reports what is claimed, where, and whether a reproduction handle
is present and well-formed -- it does not decide whether the claim is correct.

Subcommands:
  load      <bindings.jsonl> [--allow-unsupported]
              Strict-parse + canonical-encoding check + schema validation.
              KILL: a 'binding' record whose handle.kind is 'none' (or missing)
              FAILS TO LOAD (exit 1, names the offender). With --allow-unsupported
              such records are loaded as Unsupported instead (negative control).
  digests   <bindings.jsonl>
              Verify every pinned artifact sha256 against the actual bytes.
  digest    <file>
              Print the canonical SHA-256 of a file (the binder's own surface).
"""
import sys, json, hashlib, os

SCHEMA = "claim-binder/bind/v1"
CLAIM_CLASSES = {"measured-number","verdict-behavior","census","agreement-report","citation","registry-state"}
HANDLE_KINDS = {"command","json-file","digest-fold","registry-census","literature","none"}
PROVENANCE = {"DRAWN","SIMULATED","SHADOWED","REAL"}
REFUSAL_CODES = {"REFUSE-STALE","REFUSE-BUDGET","REFUSE-INFEASIBLE","REFUSE-EVIDENCE",
    "REFUSE-MALFORMED","REFUSE-INCONSISTENT","REFUSE-ORIENTATION","REFUSE-DELTA",
    "REFUSE-UNCERTIFIED-CLAIM","REFUSE-RUNG"}

def canon(obj):
    return json.dumps(obj, sort_keys=True, separators=(",",":"), ensure_ascii=False)

def sha256_file(p):
    h=hashlib.sha256()
    with open(p,"rb") as f:
        for chunk in iter(lambda:f.read(65536),b""): h.update(chunk)
    return h.hexdigest()

def fail(msg):
    print("REFUSE-MALFORMED: "+msg, file=sys.stderr); sys.exit(1)

def validate(rec, lineno, allow_unsupported):
    where=f"line {lineno}"
    if rec.get("schema")!=SCHEMA: fail(f"{where}: schema != {SCHEMA}")
    for k in ("id","record","claim","handle","expiry"):
        if k not in rec: fail(f"{where}: missing required field '{k}'")
    if rec["record"] not in ("binding","unsupported"): fail(f"{where}: record must be binding|unsupported")
    c=rec["claim"]
    for k in ("text","ref","class","provenance"):
        if k not in c: fail(f"{where}: claim missing '{k}'")
    if c["class"] not in CLAIM_CLASSES: fail(f"{where}: claim.class '{c['class']}' not in closed enum")
    if c["provenance"] not in PROVENANCE: fail(f"{where}: claim.provenance not in honest-core ladder")
    h=rec["handle"]
    if h.get("kind") not in HANDLE_KINDS: fail(f"{where}: handle.kind not in closed enum")
    # THE KILL RULE: a binding (support-bearing record) must carry a real handle.
    if rec["record"]=="binding" and h.get("kind") in ("none","literature"):
        if allow_unsupported:
            rec["_loaded_as"]="Unsupported"
        else:
            fail(f"{where}: binding '{rec['id']}' has no reproduction handle (kind={h.get('kind')}) "
                 f"-- claims without handles FAIL TO LOAD. Declare it record=unsupported or add a handle.")
    if rec["record"]=="unsupported" and h.get("kind") not in ("none","literature"):
        fail(f"{where}: unsupported record '{rec['id']}' carries a real handle; move it to record=binding")
    if h.get("kind")=="command" and not h.get("command"): fail(f"{where}: command handle needs argv")
    return rec

def cmd_load(path, allow_unsupported):
    recs=[]; noncanonical=0
    with open(path,encoding="utf-8") as f:
        for i,line in enumerate(f,1):
            line=line.rstrip("\n")
            if not line.strip(): continue
            try: rec=json.loads(line)
            except Exception as e: fail(f"line {i}: invalid JSON: {e}")
            if canon(rec)!=line:
                noncanonical+=1
                print(f"NOTE line {i}: non-canonical encoding (re-encode with sorted keys, no whitespace)",file=sys.stderr)
            recs.append(validate(rec,i,allow_unsupported))
    bindings=[r for r in recs if r["record"]=="binding"]
    unsup=[r for r in recs if r["record"]=="unsupported" or r.get("_loaded_as")=="Unsupported"]
    print(f"LOADED {len(recs)} records: {len(bindings)} bindings, {len(unsup)} unsupported; non-canonical lines: {noncanonical}")
    for r in recs:
        tag=r.get("_loaded_as") or ("unsupported" if r["record"]=="unsupported" else "binding")
        print(f"  {r['id']:34s} class={r['claim']['class']:16s} handle={r['handle']['kind']:15s} load={tag}")
    return recs

def cmd_digests(path):
    bad=0; n=0
    for line in open(path,encoding="utf-8"):
        if not line.strip(): continue
        rec=json.loads(line)
        for a in rec["handle"].get("artifacts",[]):
            n+=1
            p=a["path"]
            if not os.path.exists(p):
                print(f"  MISSING {rec['id']}: {p}"); bad+=1; continue
            got=sha256_file(p)
            ok = got==a["sha256"]
            print(f"  {'OK ' if ok else 'DRIFT'} {rec['id']}: {p} {got[:16]}")
            if not ok: bad+=1
    print(f"artifact digests: {n} checked, {bad} bad")
    sys.exit(1 if bad else 0)

def main():
    if len(sys.argv)<2: print(__doc__); sys.exit(2)
    cmd=sys.argv[1]
    if cmd=="load": cmd_load(sys.argv[2], "--allow-unsupported" in sys.argv)
    elif cmd=="digests": cmd_digests(sys.argv[2])
    elif cmd=="digest": print(sha256_file(sys.argv[2]))
    else: print(__doc__); sys.exit(2)

if __name__=="__main__": main()
