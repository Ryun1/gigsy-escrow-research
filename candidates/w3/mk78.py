"""Q78 programs and the refund at fixed offsets. Priced with ext3 (byteStringToInteger added to the engine in this process)."""
import sys; sys.path[:0]=["candidates/w3","lab/r2","lab"]
import ext3,engine,gen,price
from mk77 import B,O,KEYCASE,SEARCH,pay,S
def w(n,s): assert s!=B; (O/f"{n}.src").write_text(s+"\n"); N.append(n)
N=[]; b2i=lambda x:f"[#byteStringToInteger true {x}]"
KEY=KEYCASE[len("(case [#equalsData "):-len(" poster] #chooseList)")]; assert f"(case [#equalsData {KEY} poster] #chooseList)"==KEYCASE
R0="(\\ _ [open [open [open (\\ s _ _ _ (case [#lessThanEqualsInteger [#unIData s] [#unIData [#headList dl]]] fields))]]])"; assert R0 in B
# award
w("i0-keyint",B.replace(KEYCASE,f"(case [#equalsInteger {b2i(f'[#unBData {KEY}]')} {b2i('[#unBData poster]')}] #chooseList)"))
w("UNSAFE-i1-slice-int",B.replace(KEYCASE,f"(case [#equalsInteger {b2i('[#unBData poster]')} {b2i(f'[#sliceByteString 11 28 {S}]')}] [(\\ _ #chooseList) {SEARCH('tag')}])"))
w("UNSAFE-del-lastchecks",B.replace("#chooseList)","(\\ _ _ _ true))"))      # extra redeemer fields and the other redeemers no longer checked
# refund, range = d8799f d8799f d87a9f 1b SSSSSSSSSSSSSSSS ff .. ; no start: d8799f d8799f d87980 d87a80 ff ..
w("UNSAFE-f1-bytes",B.replace(R0,"(\\ _ rg (case [#lessThanEqualsByteString [#sliceByteString 9 9 [#serialiseData rg]] [#serialiseData [#headList dl]]] fields))"))
w("UNSAFE-f2-int",B.replace(R0,f"(\\ _ rg (case [#lessThanEqualsInteger {b2i('[#sliceByteString 10 8 [#serialiseData rg]]')} [#unIData [#headList dl]]] fields))"))
if __name__=="__main__":
    cfg=gen.load_config("round2"); aw,rf=price.contexts(cfg)
    for n in ["../x0/base-11038"]+N:
        p=engine.Program(O/f"{n}.src"); a=engine.score(p,aw); r=engine.score(p,rf); print(f"{n:28}",a and (a["award"],a["bytes"],a["bits"],round(a["steps"],1)),"refund",r and r["award"])
