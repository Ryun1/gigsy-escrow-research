"""routes.py: exact bits, steps and run cost of each way, on a context with one redeemer (t = the transaction's fields after the first; X, L, P, k, R in hand)"""
import sys,json; from pathlib import Path
H=Path(__file__).resolve().parent; R=H.parents[3]; sys.path[:0]=[str(R/"lab/c3"),str(H.parent/"small")]
import pr, engine, uplc, tohex
from engine import uncbor, MEM
q=H/"shop.scored.json"; ctx=[uncbor(bytes.fromhex(c)) for c in json.load(open(q))[0]]
M="[#unMapData [#headList [#dropList 8 t]]]"; P="(\\ _ #chooseList)"
T={"D8":"[#headList [#dropList 8 t]]","A8":"[#indexArray [#listToArray t] 8]","M":M,"M by array":"[#unMapData [#indexArray [#listToArray t] 8]]","empty":f"[#tailList {M}]","true":f"(case {M} (\\ _ #nullList))","one":f"[#lengthOfArray [#listToArray {M}]]",
"pick":f"(case {M} {P})","pick rest":f"(case [#dropList 8 t] (\\ m (case [#unMapData m] {P})))","gate K":f"(case [#tailList {M}] error K)","head of L":f"(case L (case {M} {P}))","first of pair":f"(case PAIR (case {M} {P}))"}
free=["t","L","PAIR","K"]
def go(term):
    b=uplc.bits(uplc.conv(uplc.read(uplc.tokens(term)),free),0)
    src=f"(\\ c [(\\ t L PAIR K [(\\ _ unit) {term}]) (case [#unConstrData (case [#unConstrData c] (\\ _ #headList))] (\\ _ #tailList)) nil [#unConstrData c] unit])".replace(" nil [#un"," (case [#unConstrData c] (\\ _ f f)) [#un")
    f=H/"_r.hex"; f.write_text(tohex.tohex(src)+"\n"); r=engine.run(engine.Program(f).f,ctx[0]); return b,r
b0,r0=go("t")
import inspect
for n,t in T.items():
    b,r=go(t); m=r//MEM-r0//MEM; c=r%MEM-r0%MEM; print(f"{n:14} {b:4} bits  mem {m} cpu {c} run {m*.0577+c*.0000721:.2f}  {t}")
(H/"_r.hex").unlink()
