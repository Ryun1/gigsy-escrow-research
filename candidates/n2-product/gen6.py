"""Self-award tests on the two cheapest exact walks (e1.pm: leftover list flows through; v02: not). Bits with pad 1, run time, award."""
import sys
sys.path[:0]=['candidates/n2-product','lab']
import uplc
from gen import firstpad,runtime,comp,named
import gen5
K=list(gen5.OPT)
def show(n,s):
    try: t=uplc.parse(s); rt=runtime(comp(named(t))); b=uplc.bits(t)-firstpad(t)+1; print("%-26s"%n,b,rt and round(rt,1),rt and round(44*(b//8+3)+rt,1))
    except Exception as e: print(n,repr(e)[:80])
E1=open('candidates/n2-cleanroom/e1.pm.src').read()
show("e1",E1); show("e2",open('candidates/n2-cleanroom/e2.pm.src').read())
C="[#equalsData [#constrData tag [#mkCons poster nil]] [first win]]"
assert E1.count(C)==1
T={
"ld":"[#equalsData poster (case [#unConstrData [first win]] (\\ c (case c #headList #listData)))]",
"ld, partial eq pushed":"(case [#unConstrData [first win]] (\\ c f [#equalsData poster [(case c #headList #listData) f]]))",
"drop+list":"[#equalsData [#listData [#mkCons poster nil]] (case [#unConstrData [first win]] (\\ c f [#listData [#dropList c f]]))]",
"win opened by case":"[#equalsData [#constrData tag [#mkCons poster nil]] (case [#unConstrData win] (\\ _ #headList))]",
"hash only, not exact":"[#equalsData poster [first [first win]]]",
}
for n,x in T.items(): show(n,E1.replace(C,x))
# refund and value forms on e1
R="(case [#lessThanEqualsInteger [#unIData [first [first [first range]]]] [#unIData [#headList dl]]] fields)"
print(E1.count(R)); show("refund by <, fields first",E1.replace(R,"(case fields error [#lessThanInteger [#unIData [#headList dl]] [#unIData [first [first [first range]]]]])"))
for n,(a,b) in {"case open win":("(case fields (\\ win ","(case fields (\\ win "),"eq-lock":("error lock)","error [#equalsData lock])")}.items():
    s=E1.replace(a,b)
    if n=="eq-lock": s=s.replace("[#equalsData z lock]","[z lock]")
    show(n,s)
