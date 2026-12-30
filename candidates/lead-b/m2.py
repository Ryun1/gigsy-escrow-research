"""Cheaper ways to refuse extra award fields on ramosn's 12,701 shape."""
import sys; sys.path[:0]=['candidates/auto','lab','candidates/lead-b']
from mix import *
import mix, uplc
def best(b,o,SS=None):
    B=None; old=mix.S
    if SS: mix.S=SS
    for g,s in lays(o,b):
        try:t=named(uplc.parse(s))
        except Exception: continue
        if closed(t):
            n=bitsof(t)
            if B is None or n<B[0]: B=(n,s,t)
    mix.S=old
    if B is None: return ("open",)
    try: rt=runtime(comp(B[2]))
    except Exception as e: return ("bad",repr(e)[:50])
    return (round(award(B[0],rt),1),B[0],round(rt,1),B[1]) if rt else (B[0],"FAIL")
o=dict(sig="fn",out="fn",chk="build",first="top",val="top",ref="joint",opts="out",tail="free"); b=prog(o)
CHK="[#equalsData [#constrData tag [#mkCons poster rest]] [first win]]"; assert CHK in b
BN=CHK.replace("rest","nil")
FIND="[search [open (\\ a p (case [#equalsData a win] false [#lessThanEqualsInteger (case money value) (case p value)]))]]"; assert FIND in b
LD="[#equalsData poster (case [#unConstrData [first win]] (\\ ct (case ct #headList #listData)))]"
def go(n,x,SS=None):
    r=best(x,o,SS); print(n,r[:3]); 
    if len(r)==4: open(f"candidates/lead-b/m2-{n}.src","w").write(r[3]+"\n")
go("free",b)
S2="(\\ g [walk (\\ h t s (case [g h] [(case t s) s] (\\ _ r r)))])"
i=b.index("(case [#unConstrData red]"); d=0
for j in range(i,len(b)):
    d+=b[j] in"(["; d-=b[j] in")]"
    if d==0: break
OLD="(case "+b[i:j+1]+" lock)"; assert OLD in b
for n,c in(("walk-build",BN),("walk-ld",LD)):
    A2="(case [#unConstrData red] (\\ tag fields (case tag (case fields (\\ win (case "+c+" (case [#tailList txr] "+FIND+")))) (case [#lessThanEqualsInteger [#unIData [first [first [first range]]]] [#unIData [#headList dl]]] fields))))"
    go(n,b.replace(OLD,"(case "+A2+" error lock)").replace("poster dl _ _","poster dl nil _"),S2)
