"""best N distinct designs of the second line, with their best let placement"""
import sys,pickle; sys.path.insert(0,'candidates/n2-product')
import run2 as run, gen2 as gen, uplc, cost
n,B,T=pickle.load(open('candidates/n2-product/sweep2.pkl','rb')); seen=set(); k=0
extra=[(b,r,o) for b,r,o in B if b in(1736,1744,1747,1755,1763)]
def emit(b,r,o,f):
    pb,p,s=run.placements(o); open(f,'w').write(s+'\n')
    a=44*(b//8+3)+r; c=cost.score(uplc.parse(s)) if o['lov']!='vc' else {}
    print(f"{f} model {a:.1f} bits {b} placed {pb} lab {c.get('award')} {c.get('bits')} | {run.desc(o)}",flush=True)
for b,r,o in T:
    key=tuple((a,v) for a,v in o.items() if a not in("fall","fix","start"))
    if key in seen or not gen.valid(o): continue
    seen.add(key); k+=1; emit(b,r,o,f'candidates/n2-product/r{k:02d}.src')
    if k==20: break
for b,r,o in extra: emit(b,r,o,f'candidates/n2-product/p{b}.src')
