"""12,755 design (d4) with changes aimed at 4 fewer steps: how lists, the signer search and nil arguments are fed."""
import sys,itertools; sys.path[:0]=['candidates/auto','lab']
from core import *
import re
base=core_s=None
import cost,core
T=core.show(core.named(cost.load('candidates/n2-cleanroom/d4.src')))
def price(s):
    try: t=named(uplc.parse(s)); rt=runtime(comp(t))
    except Exception as e: return repr(e)[:60]
    return (None if rt is None else (round(award(bitsof(t),rt),1),bitsof(t),round(rt,1)))
def sub(s,a,b):
    assert s.count(a)==1,(s.count(a),a); return s.replace(a,b)
V={"base":T}
V["exact on Constr"]=T
# u: argument order / case arms
V["value takes one arg via headList"]=sub(T.replace("(case money26 value3)","[value3 [#headList money26]]").replace("(case p36 value3)","[value3 [#headList p36]]"),"(\\ v44 y45 [","(\\ v44 [")
V["own money read once, partial LE outside"]=sub(sub(T,"[#lessThanEqualsInteger (case money26 value3) (case p36 value3)]","[le (case p36 value3)]"),"(case (case [#tailList txr7]","(let (le [#lessThanEqualsInteger (case money26 value3)]) (case (case [#tailList txr7]")
V["own money read once, partial LE outside"]=V["own money read once, partial LE outside"].replace("extra33)))) (case","extra33))))) (case")
V["signers before walk"]=T
V["search inline list start"]=sub(T,"(\\ g37 [start4 (\\ s38 h39 t40 (case [g37 h39] (case t40 [s38 s38]) (\\ y41 unit)))])","(\\ g37 raw y41 [(\\ w (case [#unListData raw] [w w])) (\\ s38 h39 t40 (case [g37 h39] (case t40 [s38 s38]) unit))])")
V["walk start inline for inputs"]=sub(sub(T,"[start4 (\\ s21","[(\\ w (case [#unListData ins6] [w w])) (\\ s21"),"error lock24)))]]))]) ins6]","error lock24)))]]))])]")
V["ld arms swapped by listData first"]=T
V["poster eq partial shared"]=sub(sub(T,"[search5 [#equalsData poster14]]","[search5 isp]"),"[#equalsData poster14 (case","[isp (case").replace("(\\ range18 sg19 [","(\\ range18 sg19 (let (isp [#equalsData poster14]) [").replace("ins6])))]]))]))))]])","ins6]))))]]))]))))]])")
for n,s in V.items(): print(n,price(s))
