"""hexcheck.py LEVEL FILE..: the original bytes against every stored transaction of the judge (accept = no failure and unit), beside our reading of the same bytes."""
import sys,json; from pathlib import Path
R=Path(__file__).resolve().parents[4]; sys.path[:0]=[str(R/'lab/r2'),str(R/'lab'),str(R/'lab/c3')]; sys.setrecursionlimit(100000)
import engine; from engine import uncbor
d=json.loads((R/f'lab/c3/work/{sys.argv[1]}.json').read_text()); print({k:(d['rows'][0][k] if k!='runs' else '..') for k in d['rows'][0]})
ref=R/'x'; import tempfile; t=Path(tempfile.mkdtemp())/'r.hex'; t.write_text(d['ours']); ref=engine.Program(t)
P=[engine.Program(Path(f)) for f in sys.argv[2:]]; bad=[0]*len(P); n=0; ex=[None]*len(P)
for r in d['rows']:
    for c in r['runs']:
        v=uncbor(bytes.fromhex(c)); a=engine.run(ref.f,v) is not None; n+=1
        for i,p in enumerate(P):
            if (engine.run(p.f,v) is not None)!=a: bad[i]+=1; ex[i]=ex[i] or (a,len(v.v[1][0].v[1][8].v))
print(n,'runs; differ from the reference:',list(zip([p.name for p in P],bad,ex)))
