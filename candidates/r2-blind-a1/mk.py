"""mk.py FILE.txt..: '|' opens a bracket that closes by itself at the end of the enclosing one. Writes FILE.src."""
import re,sys
def rd(ts,stop):
    out=[]
    while ts:
        t=ts[0]
        if t in ")]": break
        ts.pop(0)
        if t in "([": 
            b=rd(ts,1); c=ts.pop(0); assert (t+c) in ("()","[]"),(t,c); out.append(t+b+c)
        elif t=="|": out.append("("+rd(ts,1)+")")
        else: out.append(t)
    return " ".join(out)
for f in sys.argv[1:]:
    s=re.sub(r";[^\n]*","",open(f).read()); ts=re.findall(r"[()\[\]|]|[^\s()\[\]|]+",s); r=rd(ts,0); assert not ts,ts[:9]
    open(f[:-4]+".src","w").write("("+r+")\n")
