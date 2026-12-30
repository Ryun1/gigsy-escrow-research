import sys; sys.path[:0]=["lab","candidates/y3"]
import uplc, gen2 as g
def b(s): t=uplc.conv(uplc.read(uplc.tokens(s)),["open","first","search","second","ins","own","x"]); return uplc.bits(t,24)-24
v=lambda r:f"[open (\\ _ #headList) [search [open (\\ r res rest (case [#equalsData r own] {r} [#headList res]))] ins]]"
for n,x in dict(helper=g.SE,strict_same=g.loop(f"[(\\ r (case [k h] r #headList)) (case t [s s] {g.FAIL})]"),strict_step=g.STR,lazy_step=g.LAZ,elem=g.SE.replace("#headList","h"),
  val_base=g.VAL,val_strict=v("rest"),val_lazy=v("!rest"),val_elem="[second [second [search (\\ i [#equalsData own [first i]]) ins]]]",second="[open (\\ _ #headList)]",
  eq_base="[#equalsData x]",eq_strict="(\\ h r (case [#equalsData x h] r #headList))",eq_lazy="(\\ h r (case [#equalsData x h] !r #headList))").items(): print(n,b(x))
