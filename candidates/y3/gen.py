"""Folds put into the base program in place of its search. Writes *.src beside this file."""
import re; from pathlib import Path
H=Path(__file__).resolve().parent; B=(H.parent/"x0/base-11253.src").read_text()
def norm(s): return re.sub(r"\s+"," ",s).replace("( \\","(\\").replace("(\\ ","(\\ ").strip()
B=norm(B)
SE="(\\ test31 raw32 (case [#unListData raw32] [(\\ p33 [p33 p33]) (\\ s34 h35 t36 (case [test31 h35] (case t36 [s34 s34]) (\\ x37 x37)))]))"
SIG="[search3 [#equalsData poster12]]"
P="[#constrData tag20 [#mkCons w22 [#mkCons [#headList money27] [#unListData (data 82d87980d87a80)]]]]"
OUT="(case txr5 (\\ u30 #headList))"
PAY=f"[search3 [#equalsData {P}] {OUT}]"
INP=re.search(r"\[search3 \[open1 \(\\ r24.*? ins4\]",B).group(0)
for x in (SE,SIG,PAY,INP): assert B.count(x)==1,x
def mk(name,*subs):
    s=B
    for a,b in subs:
        assert s.count(a)==1,(name,a,s.count(a)); s=s.replace(a,b)
    (H/f"{name}.src").write_text(s+"\n")
U="(\\ p [p p])"
def loop(body,tail=""): return f"(\\ k raw (case [#unListData raw] [{U} (\\ s h t {body})]{tail}))"
FAIL="(\\ x error)"
# s1: same tests, rest of the list folded first
mk("s1",(SE,loop(f"[(\\ r (case [k h] r (\\ x x))) (case t [s s] {FAIL})]")))
# input step for step-style folds; NO = what to answer for another input
def inp(no,pay=PAY,inner=None):
    return ("[search3 [open1 (\\ r24 res25 rest (case [#equalsData r24 own9] %s (case (case res25 [open1 (\\ u26 money27 u28 "
            "(case [#unMapData rd18] (\\ h29 %s)))]) error (\\ x x))))] ins4]")%(no,pay)
# s2: strict fold, step gets head and finished rest; shared equality step `has`
STR=loop(f"[k h (case t [s s] {FAIL})]"); LAZ=loop("[k h (~ (case t [s s]))]")
def has(r): return f"(\\ x h r (case [#equalsData x h] {r} (\\ y y)))"
def step(name,F,no,hs):
    s=B.replace(INP,inp(no)).replace("[search3 [#equalsData","[search3 [has")
    s=s.replace("(\\ search3 ","(\\ has (\\ search3 ",1) if 0 else s
    # bind has outside everything
    s=f"[(\\ has {s}) {hs}]"; assert s.count(SE)==1; (H/f"{name}.src").write_text(s.replace(SE,F)+"\n")
step("s2",STR,"rest",has("r")); step("s3",LAZ,"!rest",has("!r"))
# s4: strict fold, equality steps written in place with ifThenElse taking the finished rest as last argument
def ite(x,hit="(\\ y y)"): return f"[search3 (\\ h [#ifThenElse [#equalsData {x} h] {hit}])]"
mk("s4",(INP,inp("rest",f"[{ite(P)} {OUT}]")),(SIG,ite("poster12")),(SE,STR)) if 0 else None
s=B.replace(INP,inp("rest",f"[{ite(P)} {OUT}]")).replace(SIG,ite("poster12")).replace(SE,STR); (H/"s4.src").write_text(s+"\n")
# s5: value first (fold returns the lock's output), then one more fold for the payment; tests as in s1 but the hit is a parameter of the step
val="[search3 [open1 (\\ r24 res25 rest (case [#equalsData r24 own9] rest res25))] ins4]"
s5=("(case (case %s [open1 (\\ u26 money27 u28 (case [#unMapData rd18] (\\ h29 %s)))]) error (\\ x x))")%(val,f"[{ite(P)} {OUT}]")
s=B.replace(INP,s5).replace(SIG,ite("poster12")).replace(SE,STR); (H/"s5.src").write_text(s+"\n")
# s6: filter fold: the result is the list of all hits, end value is the empty list itself; the hit is the element
FIL="(\\ k raw [%s (\\ s l (case l (\\ h t [(\\ r (case [k h] r [#mkCons h r])) [s s t]]) l)) [#unListData raw]])"%U
FIL2="(\\ k raw [%s (\\ s l (case l (\\ h t (case [k h] [s s t] l)))) [#unListData raw]])"%U
for nm,F in (("s6",FIL),("s7",FIL2)):
    s=B.replace(SIG,"(\\ sg gt (case [search3 [#equalsData poster12] sg] (\\ u v gt)))")
    new=("(case (case [search3 (\\ i [#equalsData own9 [first2 i]]) ins4] [open1 (\\ u res25 u (case res25 [open1 (\\ u26 money27 u28 "
         "(case [#unMapData rd18] (\\ h29 u (case u error (case [search3 [#equalsData %s] %s] (\\ a b c c))))))]))]) %s)")%(P,OUT,"X")
    new=("(case [search3 (\\ i [#equalsData own9 [first2 i]]) ins4] [open1 (\\ u res25 u (case res25 [open1 (\\ u26 money27 u28 "
         "(case [#unMapData rd18] (\\ h29 v (case v error (case [search3 [#equalsData %s] %s] (\\ a b c c))))))]))])")%(P,OUT)
    s=s.replace(INP,new).replace(SE,F); (H/f"{nm}.src").write_text(s+"\n")
# s8 strict, s9 lazy: `has x` holds the fold itself, bound inside it
def hasin(name,F,no,r):
    s=B.replace(INP,inp(no)).replace("[search3 [#equalsData poster12]]","[has poster12]").replace(f"[search3 [#equalsData {P}] {OUT}]",f"[has {P} {OUT}]")
    i=s.index(SE); pre="[(\\ search3 "; j=s.index(pre); body=s[j+len(pre):i-2]
    s=s[:j]+pre+f"[(\\ has {body}) (\\ x [search3 (\\ h r (case [#equalsData x h] {r} (\\ y y)))])]) "+F+s[i+len(SE):]
    (H/f"{name}.src").write_text(s+"\n")
hasin("s8",STR,"rest","r"); hasin("s9",LAZ,"!rest","!r")
# s10: s1 with ifThenElse taking the finished rest directly
mk("s10",(SE,loop(f"[#ifThenElse [k h] (\\ x x) (case t [s s] {FAIL})]")))
# s11: lazy paramorphism: step gets the tail and the loop itself, and goes on by itself
PAR=f"(\\ k raw (case [#unListData raw] [{U} (\\ s h t [k h t [s s]])]))"
hasin("s11",PAR,"(case rest r99)","(case r q)")
s=(H/"s11.src").read_text().replace("(\\ h r (case [#equalsData x h]","(\\ h r q (case [#equalsData x h]").replace("(\\ r24 res25 rest (case","(\\ r24 res25 rest r99 (case"); (H/"s11.src").write_text(s)
# s12: the helper only unwraps the list and ties the knot; every use writes its own list branch (s head tail)
F=f"(\\ w raw (case [#unListData raw] [{U} w]))"
def own(x): return f"[search3 (\\ s h t (case [#equalsData {x} h] (case t [s s]) (\\ y y)))]"
i12=INP.replace("[search3 [open1 (\\ r24 res25 (case [#equalsData r24 own9] false (case res25","[search3 (\\ s h t [open1 (\\ r24 res25 (case [#equalsData r24 own9] (case t [s s]) (case (case res25",1)
i12=i12.replace(PAY,f"[{own(P)} {OUT}]"); assert i12.endswith(")])) )])))] ins4]") or True
i12=("[search3 (\\ s h t [open1 (\\ r24 res25 (case [#equalsData r24 own9] (case t [s s]) (case res25 [open1 (\\ u26 money27 u28 (case [#unMapData rd18] (\\ h29 v (case v error [%s %s]))))]))) h]) ins4]")%(own(P),OUT)
s=B.replace(INP,i12).replace(SIG,own("poster12")).replace(SE,F); (H/"s12.src").write_text(s+"\n")
