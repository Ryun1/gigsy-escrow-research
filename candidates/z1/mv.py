import sys; sys.path[:0]=["lab"]
import uplc
for n in ["j0","j1","k0","k1","k2","k3","l1","g0"]:
    s=open(f"candidates/z1/{n}.src").read()
    for m in range(1,4):
        t=s; k=m
        for a,b in ((r"\ c ds _ _",r"\ c ds"),(r"\c ds _ _",r"\c ds")):
            if a in t: t=t.replace(a,b+" _"*(2-min(k,2)),1); k-=min(k,2)
        if k: t=t.replace("ref jd _","ref jd",1)
        assert t.count("error unit")==1,n
        t=t.replace("error unit","error (\\"+" _"*m+" unit)")
        b=uplc.bits(uplc.parse(t)); print(n,m,uplc.bits(uplc.parse(s)),"->",b)
        open(f"candidates/z1/m_{n}_{m}.src","w").write(t)
