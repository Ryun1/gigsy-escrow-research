"""notes.py: datums that don't have the described shape. Notes only."""
import sys; sys.argv=["x"]
from attack import *
me=ref(100); mk=ME[1]; tok=(P1,b"token",50); x=C(0); W=open(HERE/"notes.txt","w")
def t(n,name,d,o):
    c=ctx(SPEND(me,some(d)),I(0),[(me,out(scr(OWN),val(2*10**6),C(2,d)))],[o]); a,b=(ans(Program(T/n/f),c)[0] for f in ("ours.hex",SRC[n])); W.write(f"{n} {a} {cbor(c).hex()}\n"); print(f"{n:8}{name:42} organiser {a} ours {b}","DIFFERENT" if a!=b else "")
P=[I(2*10**6)]; Q=[B(P1),B(b"token"),I(50)]
for n,f in (("shop",P),("swap",Q)):
    o=out(mk,val(2*10**6,[tok])); 
    t(n,"right",C(0,mk,*f),o); t(n,"tag 1",C(1,mk,*f),o); t(n,"tag 1, one field in front",C(1,x,mk,*f),o); t(n,"tag 2, one field in front",C(2,x,mk,*f),o); t(n,"a field too many",C(0,mk,*f,x),o); t(n,"a field missing",C(0,mk,*f[:-1]),o); t(n,"a list",L([mk,*f]),o); t(n,"amount as bytes",C(0,mk,*f[:-1],B(b"\1")),o)
    t(n,"amount as bytes, seller not paid",C(0,mk,*f[:-1],B(b"\1")),out(key("zz"),val(2*10**6)))
o=lambda d:out(scr(OWN),val(2*10**6),d)
for name,d in (("right",I(4)),("bytes",B(b"\4")),("record",C(0,I(4))),("list",L([I(4)]))): t("counter",name,d,o(C(2,I(5))))
