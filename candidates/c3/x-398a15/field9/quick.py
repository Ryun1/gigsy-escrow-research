"""quick.py FILE.src..: bits, steps and price on the scored transactions only (arrays too); no answers checked"""
import sys,json; from pathlib import Path; sys.setrecursionlimit(100000)
H=Path(__file__).resolve().parent; R=H.parents[3]; sys.path[:0]=[str(R/"lab/c3"),str(H.parent/"small")]
import pr, engine, tohex; from engine import uncbor; S={}
for a in sys.argv[1:]:
    f=Path(a); n=f.stem.split("-")[0]
    if n not in S:
        q=H/f"{n}.scored.json"
        if not q.exists(): q.write_text(json.dumps([r["runs"] for r in json.load(open(R/f"lab/c3/work/{n}.json"))["rows"] if r["scored"]]))
        S[n]=[[uncbor(bytes.fromhex(c)) for c in r] for r in json.load(open(q))]
    f.with_suffix(".hex").write_text(tohex.tohex(f.read_text())+"\n")
    r=engine.score(engine.Program(f.with_suffix(".hex")),S[n]); b=pr.bits(f.read_text()); print(f"{f.stem:28} {b} bits",{k:v for k,v in r.items()} if r else "refuses")
