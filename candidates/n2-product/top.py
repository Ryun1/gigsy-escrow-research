"""writes the best N distinct designs with their best let placement; prints model price against lab/cost.py"""
import sys,pickle; sys.path.insert(0,'candidates/n2-product')
import run, gen, uplc, cost
n,B,T=pickle.load(open('candidates/n2-product/sweep.pkl','rb')); seen=set(); k=0
for b,r,o in T:
    key=tuple((a,v) for a,v in o.items() if a not in("swap","fall","fix"))
    if key in seen or not gen.valid(o): continue
    seen.add(key); k+=1
    pb,p,s=run.placements(o); f=f'candidates/n2-product/t{k:02d}.src'; open(f,'w').write(s+'\n')
    c=cost.score(uplc.parse(s)) if o['lov']!='vc' else {}
    print(f"{f} model {44*(b//8+3)+r:.1f} bits {b} placed {pb} pad {p} lab {c.get('award')} {c.get('bits')} | {run.desc(o)}",flush=True)
    if k==22: break
