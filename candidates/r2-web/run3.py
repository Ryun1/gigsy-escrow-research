"""One independent part: python3 run3.py SEED.src LETS WIDTH DEPTH SECONDS   (LETS = which of the first 4 lets to inline first, e.g. 013 or -)"""
import sys,time
from run_lib import *
f,w,W,D,LIM=sys.argv[1],sys.argv[2].strip('-'),int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5])
T0=time.time(); t=name(uplc.parse(open(f).read())); base=score(t)[0]; small=[x for x,_,_ in lets_of(t)[:4]]
beam=[(0,inline_lets(t,{small[int(c)] for c in w}))]; seen=set(); best=9e9; log=[]; done=0
for d in range(D):
    cand=[]; cut=False
    for _,u in beam:
        for gain,Tm,n,ms in abstractions(u,lo=-15 if d<len(w) else -30):
            if time.time()-T0>LIM: cut=True; break
            for x in realise(u,Tm,n,ms):
                k=key(x)
                if k in seen: continue
                seen.add(k); s=score(x)
                if s: cand.append((s[0],x))
        if cut: break
    uniq={}
    for x in sorted(cand,key=lambda x:x[0]): uniq.setdefault(round(x[0],1),x)
    beam=list(uniq.values())[:W]
    if beam:
        log.append(round(beam[0][0]-base))
        if beam[0][0]<best: best=beam[0][0]; open(f"{f[:-4]}.{w or 'none'}.lib.uplc",'w').write(show(beam[0][1]))
    if cut or not beam: break
    done=d+1
print(f"{f} inline={w or '-'} full depths {done}/{D}{' (time cut)' if cut else ''} {len(seen)} terms, best per depth vs seed {log}, best {best-base:+.0f}",flush=True)
