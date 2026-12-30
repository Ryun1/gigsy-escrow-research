"""eqs.py FILE.src: every #equalsData on the 12 priced awards: sizes, price, answer; then the average by kind"""
import sys; sys.path[:0]=["lab/r2","lab","candidates/r2-steps"]
import prof,uplc,collections
old=uplc.run_builtin; log=[]
def rb(n,a):
    r=old(n,a)
    if n=="equalsData": log.append((uplc.dsize(a[0][1]),uplc.dsize(a[1][1]),r[1]*.0000721+r[2]*.0577,r[0][1],a[0][1][0]))
    return r
uplc.run_builtin=rb; t=uplc.parse(open(sys.argv[1]).read()); tot=collections.Counter(); n=0
for r in prof.AW:
    for a in r:
        log.clear(); prof.run(t,("data",prof.totup(a)),{},{}); n+=1
        print(" | ".join(f"{x[4]} {x[0]}v{x[1]} {x[2]:.1f} {'T' if x[3] else 'F'}" for x in log)); 
        for x in log: tot[(min(x[0],x[1]),x[3])]+=x[2]
for k,v in sorted(tot.items()): print(k,round(v/n,1))
