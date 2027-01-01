"""the added builtins of wide/ against the judge's machine: same price and same yes/no on scored shop transactions"""
import sys, json, subprocess, re
from pathlib import Path
H=Path(__file__).resolve().parent; R=H.parents[3]; sys.path.insert(0,str(H.parents[1]/"x-f4d10f/atlas"))
from tool import *
sys.path.insert(0,str(R/"lab/c3")); import cases
engine.FORCES.update({n:f for _,(n,_a,f) in MORE.items() if f})
V="[#unValueData (case [#unConstrData [#headList [#unListData (case (case [#unConstrData [#headList [#sndPair [#unConstrData c]]]] (\\ _ #tailList)) (\\ _ #headList))]]] (\\ _ fs (case fs (\\ _ #headList))))]"
F="[#sndPair [#unConstrData c]]"
E={"insertCoin":f"[#insertCoin $ $ 5 {V}]","insertCoin0":f"[#insertCoin $ $ 0 {V}]","union":f"[#unionValue {V} {V}]","scale":f"[#scaleValue 3 {V}]","valueData":f"[#valueData {V}]","lookup-after":f"(case [#subtractInteger [#lookupCoin $ $ [#insertCoin $ $ 7 {V}]] 7] 0)",
 "eq-after":f"(case [#equalsData [#valueData {V}] [#valueData {V}]] error 0)","array":f"[#indexArray [#listToArray {F}] 2]","array-out":f"[#indexArray [#listToArray {F}] 3]","length":f"(case [#lengthOfArray [#listToArray {F}]] error error error 0)","chooseData":"(case [#chooseData c 1 0 0 0 0] error 0)",
 "chooseUnit":"[#chooseUnit unit 3]","pair":"(case [#mkPairData c c] #equalsData)","mapData":"[#mapData [#mkCons [#mkPairData c c] [#mkNilPairData unit]]]","quot":"(case [#quotientInteger 7 9] 0)","rem":"(case [#remainderInteger 9 8] error 0)","mod":"(case [#modInteger 9 8] error 0)","len":"[#lengthOfByteString $]","index":"[#indexByteString $ 0]"}
rows=[r for r in json.loads((R/"lab/c3/work/shop.json").read_text())["rows"] if r["scored"]]; ctx=[c for r in rows for c in r["runs"]]; bad=0
for k,e in E.items():
    s=f"(\\ c [(\\ _ unit) {e}])"; (H/"run/ctl.tok").write_text(cases.tok(uplc.parse(s))+"\n")
    o=subprocess.run([H/"wide/target2/release/refill",R/"lab/c3/work/shop.cases",H/"run/ctl.tok","--wide","--check"],capture_output=True,text=True).stdout
    pr=float(re.search(r"approx ([\d.]+) bits (\d+)",o)[1]); b=int(re.search(r"bits (\d+)",o)[1])//8+1; by=b+(1 if b<24 else 2 if b<256 else 3)
    r=vm([dict(hex=hexof(s),args=[c]) for c in ctx]); ok=all(x["ok"] for x in r); run=sum(price(x) for x in r)/len(rows)
    same=(pr>1e8)==(not ok) and (not ok or abs(pr-44*by-run)<1.5); bad+=not same; print("same" if same else "DIFFERENT",k,"accepts" if ok else "refuses",round(pr-44*by,2) if ok else "",round(run,2), "" if ok else r[0]["why"][:60])
print(bad,"different")
