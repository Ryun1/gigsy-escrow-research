"""What a region of 11,038 is worth: insert a second, unused copy of it in the award and take the wrapper off. An upper limit on what replacing it can save.
Beside it: serialiseData alone on the smallest piece holding the same facts."""
import sys; sys.path[:0]=["candidates/w3","lab/r2","lab"]
import ext3,engine,gen,price,uplc
from mk77 import B,KEYCASE,SEARCH,pay
cfg=gen.load_config("round2"); aw,_=price.contexts(cfg)
class Q(engine.Program):
    def __init__(s,src): s.term=uplc.parse(src); s.bits=uplc.bits(s.term); s.size=uplc.size(s.term); s.f=engine.comp(s.term); s.spare=0
def cost(src): q=engine.score(Q(src),aw); return q["bits"], q["mem"]*.0577+q["cpu"]*.0000721
def ins(e): return B.replace(KEYCASE,f"[(\\ _ {KEYCASE}) {e}]")
b0,r0=cost(ins("unit")); b0-=10; r0-=6.9
LV=pay("tag"); LV=LV[LV.index("[open (\\ _ #headList) [search"):LV.index(" [#unListData (data")]
E={"winner's key":"(case [#unConstrData (case [#unConstrData w] (\\ _ #headList))] (\\ kt ks [#headList ks]))",
 "poster and deadline (datum)":"(case opt [open [open (\\ a b _ _ a)]])",
 "poster among the signers":"(case g [search [#equalsData poster]])",
 "locked value":LV,"payment search with the locked value":SEARCH("tag"),"one opening (credential of w)":"(case [#unConstrData w] (\\ _ #headList))"}
for n,e in E.items():
    b,r=cost(ins(e)); print(f"{n:40} {b-b0:4} bits  run {r-r0:6.0f}  worth {(b-b0)*5.5+r-r0:6.0f}")
