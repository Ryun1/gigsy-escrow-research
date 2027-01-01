import sys; sys.argv=["x"]; exec(open("chk.py").read().replace("main(sys.argv[1:])",""))
import uplc as u
def go(f):
    t=load(f); rs,_=rows(f.split("-")[0]); c=engine.uncbor(bytes.fromhex([r for s,w,r in rs if s][0][0])); print(c)
import os
go("counter-E.src")
def tr(src):
    t=uplc.parse(src); b,_=flat(t); h=engine.head(2,len(b))+b; tt,_=engine.unflat(b); 
    try: print(src[:60], "->", engine.comp(tt)(None))
    except engine.Bad: print(src[:60], "-> Bad")
for s in ["(ints 1 5)","(case (ints 1 5) (\\ a b a))","[#dropList 1 (ints 1 5 7)]","(case (bools 1 0) (\\ a b b))",
 "[(\\ g (case (ints 1 0) [g g])) (\\ s n r k l (case [#dropList n l] (\\ h [(case r [s s] (\\ k _ k)) [k h]]))) (\\ a b [#addInteger a b]) (ints 5 6 7 8)]"]: tr(s)
