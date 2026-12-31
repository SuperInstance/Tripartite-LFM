#!/usr/bin/env python3
"""claim-binder registry-census handle: sweep the ledger names against crates.io.
Re-runnable; pins nothing itself. Output JSON has 'live' = count of HTTP 200.
usage: census.py [--out file]   (default: re-run the sweep)
"""
import re, json, subprocess, time, sys, os
WS=os.path.abspath(os.path.join(os.path.dirname(__file__),"..","..","..",".."))
txt=open(os.path.join(WS,"docs/PUBLICATIONS.md")).read()
names=list(dict.fromkeys(re.findall(r"^\| \x60([a-z0-9_-]+)\x60 \|", txt, re.M)))
UA="claim-binder-census/0.0 (fleet self-audit research)"
rows=[]
for n in names:
    r=subprocess.run(["curl","-s","-A",UA,"-w","\n%{http_code}",
                      "https://crates.io/api/v1/crates/"+n],capture_output=True,text=True,timeout=30)
    body,_,code=r.stdout.rpartition("\n")
    rec={"name":n,"http":code}
    if code=="200":
        try: rec["max_version"]=json.loads(body)["crate"]["max_version"]
        except Exception as e: rec["parse_error"]=str(e)
    rows.append(rec); time.sleep(1.0)
live=[r for r in rows if r["http"]=="200"]
out={"requested":len(rows),"live":len(live),"not200":[r for r in rows if r["http"]!="200"],"rows":rows}
if "--out" in sys.argv:
    p=sys.argv[sys.argv.index("--out")+1]; json.dump(out,open(p,"w"),indent=1); print("wrote",p)
print("live:",len(live),"requested:",len(rows))
