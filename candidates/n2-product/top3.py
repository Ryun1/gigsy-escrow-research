"""best N distinct designs of the second line, with their best let placement"""
import sys,pickle; sys.path.insert(0,'candidates/n2-product')
import run3 as run, gen3 as gen, uplc, cost
n,B,T=pickle.load(open('candidates/n2-product/sweep3.pkl','rb')); seen=set(); k=0
extra=[(b,r,o) for b,r,o in B if b <1768]
def emit(b,r,o,f):
    pb,p,s=run.placements(o); open(f,'w').write(s+'\n')
    a=44*(b//8+3)+r; c=cost.score(uplc.parse(s)) if o['lov']!='vc' else {}
    print(f"{f} model {a:.1f} bits {b} placed {pb} lab {c.get('award')} {c.get('bits')} | {run.desc(o)}",flush=True)
for b,r,o in T:
    key=tuple((a,v) for a,v in o.items() if a not in("fall","fix","start"))
    if key in seen or not gen.valid(o): continue
    seen.add(key); k+=1; emit(b,r,o,f'candidates/n2-product/s{k:02d}.src')
    if k==20: break
for b,r,o in extra: emit(b,r,o,f'candidates/n2-product/q{b}.src')
