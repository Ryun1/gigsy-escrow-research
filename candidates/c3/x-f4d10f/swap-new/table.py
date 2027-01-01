"""table.py FILE.src: every builtin call on each scored transaction, in order: name, cpu, mem, lovelace"""
import sys; from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent)); import px; from px import engine
M=engine.MEM; log=[]
for n,f in list(engine.BI.items()):
    def w(*a,n=n,f=f):
        b=engine.C_[0]; r=f(*a); c=engine.C_[0]-b; log.append((n,c&M-1,c>>60)); return r
    engine.BI[n]=w
rows=[]
for tx in px.S:
    log.clear(); p=engine.Program(sys.argv[1])
    for c in tx: assert engine.run(p.f,c) is not None
    rows.append(list(log))
a,b=rows
print("| Call | cpu | mem | lovelace | second transaction |\n|---|---|---|---|---|"); T=0
for x,y in zip(a,b):
    v=x[1]*.0000721+x[2]*.0577; T+=v; print(f"| {x[0]} | {x[1]:,} | {x[2]} | {v:.3f} | {'same' if x==y else f'{y[1]:,}, {y[2]}: {y[1]*.0000721+y[2]*.0577:.3f}'} |")
print(f"\n{len(a)} and {len(b)} calls, {T:.3f} on the first")
