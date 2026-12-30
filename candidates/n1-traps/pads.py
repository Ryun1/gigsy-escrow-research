"""Where the two empty bytestrings land, for every legal let order of the lov variants."""
import sys,itertools,re
from pathlib import Path
H=Path(__file__).parent; sys.path.insert(0,str(H.parents[1]/'lab')); import uplc,cost
def split(src):
    ts=uplc.tokens(src); tree=uplc.read(ts); return tree
def show(x):
    if isinstance(x,str): return x
    return '['+' '.join(map(show,x[1:]))+']' if x[0]=='APP' else '('+' '.join(map(show,x))+')'
for f in sys.argv[1:]:
    t=split(Path(f).read_text()); ls=t[2][1]; body=t[2][2]; ds=list(zip(ls[0::2],ls[1::2])); out=[]
    for p in itertools.permutations(ds):
        s=show(['\\','ctx',['let',[y for q in p for y in q],body]])
        try: q=uplc.parse(s)
        except NameError: continue
        try: r=cost.score(q)
        except Exception as e: continue
        out.append((r['award'],r['bits'],r['bytes'],[n for n,_ in p],s))
    out.sort(key=lambda z:z[:2]); print(f)
    for o in out[:4]: print('  ',o[:4])
    best=out[0]; (H/(Path(f).stem+'-best.src')).write_text(best[4])
