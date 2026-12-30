"""Single and combined changes on candidates/n2-cleanroom/g1.pm.src (every loop inline, whole check in the signer hit). Pad 1."""
import sys,itertools
sys.path[:0]=['candidates/n2-product','lab']
import uplc
from gen import firstpad,runtime,comp,named
S=open('candidates/n2-cleanroom/g1.pm.src').read()
def r(s,*ab):
    for a,b in zip(ab[::2],ab[1::2]):
        if s is None or s.count(a)!=1: return None
        s=s.replace(a,b)
    return s
PAID="[#lessThanEqualsInteger (case money value) (case p value)]"; G=f"(case [#equalsData a win] false {PAID})"
LE="(case [#lessThanEqualsInteger [#unIData [first [first [first range]]]] [#unIData [#headList dl]]] fields)"
CONS="[#equalsData [#constrData tag [#mkCons poster extra]] [first win]]"
O={
'ld':lambda s:r(s,CONS,"[#equalsData poster (case [#unConstrData [first win]] (\\ c (case c #headList #listData)))]"),
'flow':lambda s:r(s.replace("[#mkCons poster extra]","[#mkCons poster nil]"),"(\\ win extra ","(\\ win ","(\\ y extra)","(\\ y i i)"),
'mark':lambda s:r(s,G,f"[#equalsData (case {PAID} poster a) win]"),
'lt':lambda s:r(s,f"(case {G} (case tp [q q]) ",f"(case (case [#equalsData a win] true [#lessThanInteger (case p value) (case money value)]) ","(\\ y extra))","(\\ y extra) (case tp [q q]))"),
'fields':lambda s:r(s,"(case tag (case fields (\\ win extra ","(case fields (\\ win extra (case tag ","(\\ y extra)))])","(\\ y extra)))]))",LE,LE.replace("fields)","tag)"),")))) (case [#less","))) (case [#less") if "(\\ win extra " in s else None,
'nest':lambda s:r(s,"first [open (\\ a b a)] ","","[first win]","[open (\\ a b a) win]",LE,"[open [open [open (\\ a _ _ _ (case [#lessThanEqualsInteger [#unIData a] [#unIData [#headList dl]]] fields))]] range]"),
'part':lambda s:r(s,"value (\\ v y [#lookupCoin $ $ [#unValueData v]])","value [#lookupCoin $ $]","(case money value)","[value [#unValueData [#headList money]]]","(case p value)","[value [#unValueData [#headList p]]]"),
'zeq':lambda s:r(s,"[#equalsData z lock]","[z lock]","error lock)","error [#equalsData lock])"),
'optfirst':lambda s:r(s,"[(\\ w1 unit) [start","(case unit [(\\ w1 unit) [start"," ins]]","ins])") if 0 else None,
'lp':lambda s:r(s,"start (\\ p raw (case [#unListData raw] [p p]))","lp (\\ p l (case l [p p])) start (\\ p raw [lp p [#unListData raw]])","(case tl [s s])","[lp s tl]","(case t [q q])","[lp q t]","(case tp [q q])","[lp q tp]"),
}
R=[]
for k in range(6):
    for c in itertools.combinations(O,k):
        s=S
        for n in c: s=s and O[n](s)
        if not s: continue
        try: t=uplc.parse(s); rt=runtime(comp(named(t))); b=uplc.bits(t)-firstpad(t)+1
        except Exception as e:
            if k<2: print(c,repr(e)[:70])
            continue
        if rt: R.append((44*(b//8+3)+rt,b,rt,c,s))
        elif k<2: print(c,"does not run")
R.sort(key=lambda x:x[:4]); print(len(R),"products")
for x in R:
    if len(x[3])<2: print("single %.1f %d %.1f"%x[:3],*x[3])
for x in R[:15]: print("%.1f %d %.1f"%x[:3],*x[3])
