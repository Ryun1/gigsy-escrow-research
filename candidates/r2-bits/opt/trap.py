import sys; from pathlib import Path
R=Path(__file__).resolve().parents[3]; sys.path[:0]=[str(R/"lab/r2"),str(R/"lab")]
import export,gen
W=Path(__file__).resolve().parent; cfg=gen.load_config("round2"); ref=gen.reference(cfg)
cs=[]
for s in gen.suites(cfg):
    n={"credentials":10**9,"output parts in the redeemer":45000,"a script stored on the lock":1200}.get(s.name)
    if n:
        k=min(n,s.full); st=max(1,s.full//k)
        cs+=[c for c in (s.case(i) for i in range(0,s.full,st)) if c.legal]
g=[c.runs() for c in cs]; print(len(g),flush=True)
print(export.write(W/"cases","samekey",g,[ref.answer(r)==1 for r in g]))
