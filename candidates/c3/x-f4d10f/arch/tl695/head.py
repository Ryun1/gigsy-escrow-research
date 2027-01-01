"""head.py: every context, datum, order and loop of ../stack/orders.py with #headList named once, plus the same with #headList written out. Prints bits, run and what's missing."""
import sys,itertools; from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent)); import tab
sys.argv=["x"]; src=(Path(__file__).parents[1]/"stack/orders.py").read_text().split("out=pathlib.Path")[0]
ns={}; exec(compile(src,"orders","exec"),ns)
lim=lambda b:min((4995.0-44*(n+2) for n in [b//8+1]))
rows=[]
for k,s in ns["timelock"]():
    for named in (0,1):
        t="[(\\ h "+s.replace("#headList","h")+") #headList]" if named else s
        try: p=tab.price(t)
        except Exception as e: rows.append((9e9,k,named,repr(e)[:30])); continue
        rows.append((p[0],p[1],round(p[3],2),p[4][0],"named" if named else "written",k,t))
rows.sort(key=lambda r:r[0]); print(len(rows),"programs",sum(r[0]>8e9 for r in rows),"failed")
best={}
for r in rows:
    if r[0]<8e9 and (r[1] not in best or r[2]<best[r[1]][2]): best[r[1]]=r
front=[];low=9e9
for b in sorted(best):
    if best[b][2]<low-1e-6: low=best[b][2]; r=best[b]; print(f"{r[0]:.2f} bits {r[1]} run {r[2]} steps {r[3]} over the limit by {r[2]-(4995.0-44*r[1]//1*0-44*tab.uplc.size(tab.uplc.parse(r[6]))):.2f} {r[4]} {r[5]}")
