"""which builtins run, and what each costs, on the first scored transaction: steps.py CONTRACT FILE.."""
from raw import *
import collections
S=load(sys.argv[1])
for f in sys.argv[2:]:
    cnt=collections.Counter(); old=dict(engine.BI)
    for n,g in old.items():
        def w(*a,n=n,g=g):
            c=engine.C_[0]; r=g(*a); x=engine.C_[0]-c; cnt[n,x>>60,x&engine.MEM-1]+=1; return r
        engine.BI[n]=w
    p=engine.Program(f); engine.run(p.f,S[0][0]); engine.BI.update(old)
    print(f); print('  '.join(f'{n}x{k} {(m*.0577+c*.0000721)*k:.2f}' for (n,m,c),k in sorted(cnt.items(),key=lambda z:-(z[0][1]*.0577+z[0][2]*.0000721)*z[1])))
