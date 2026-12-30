"""Each inlined seed gets its own beam."""
import sys,time,itertools
from run_lib import *
f=sys.argv[1]; W=int(sys.argv[2]); D=int(sys.argv[3]); LIM=float(sys.argv[4])
t=name(uplc.parse(open(f).read())); L=lets_of(t); small=[x for x,b,n in L[:4]]; best=score(t)[0]; T0=time.time(); final=9e9; print(best)
for r in range(len(small),-1,-1):
    for w in itertools.combinations(small,r):
        beam=[(0,inline_lets(t,set(w)))]; seen=set()
        for d in range(max(D,r+2)):
            cand=[]
            for _,u in beam:
                fam=[]
                for gain,Tm,n,ms in abstractions(u,lo=-15 if d<r+1 else -25):
                    for x in realise(u,Tm,n,ms):
                        k=key(x)
                        if k in seen: continue
                        seen.add(k); s=score(x)
                        if s:
                            fam.append((s[0],x))
                            if s[0]<best-.01: best=s[0]; print('BEST',s,flush=True); open(f+'.lib.uplc','w').write(show(x))
                cand+=fam
            uniq={}
            for x in sorted(cand,key=lambda x:x[0]): uniq.setdefault(round(x[0],1),x)
            beam=list(uniq.values())[:W]
            if not beam or time.time()-T0>LIM: break
        final=min(final,beam[0][0]) if beam else final; print([small.index(x) for x in w],'depth',d,len(seen),round(time.time()-T0),[round(x[0]) for x in beam[:5]],flush=True)
        if time.time()-T0>LIM: sys.exit()
