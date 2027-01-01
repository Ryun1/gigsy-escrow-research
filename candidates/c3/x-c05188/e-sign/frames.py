"""Frames round best-10174 for the signature question. frames.py writes the .src files."""
import re,sys
from pathlib import Path
H=Path(__file__).resolve().parent
W=r"(\ test raw (case [#unListData raw] [(\ p [p p]) (\ s h t (case [test h] (case t [s s]) #headList))]))"
O=r"(\ k x (case [#unConstrData x] (\ _ fs (case fs k))))"
N=r"(\ _ #headList)"
VAL=rf"[O {N} [W [O (\ r res (case [#equalsData r own] false (constr 1 res)))] ins]]"
OUTS=rf"(case tx {N})"
def exp(a="kt",b="kt",ex="ex",cl="closed",w="w",val=VAL): return f"[#constrData {a} [#mkCons {w} [#mkCons {val} [#mkCons [#constrData {b} {ex}] {cl}]]]]"
START=rf"[#unIData (case [#unConstrData bnd] {N})]"
DL="[#unIData [#headList dl]]"
SIG="(case g [W [#equalsData cre]])"
def frame(final,W=W,O=O,extra=""):
    return rf"""(let (W {W} O {O}{extra})
[O [O (\ ins tx cr (case cr (\ red (case [#unConstrData red] (\ tag fs more (case more [O (\ own opt _ (case opt [O [O (\ cre dl nil _ (case [#dropList 6 tx] [O [O (\ bnd closed _ g
 {final})]]))]]))]))))))]])"""
F={}
KEY=lambda cred: rf"(case [#unConstrData {cred}] (\ kt [W [#equalsData {exp()}] {OUTS}]))"
F["ctl"]=frame(rf"(case [(case fs (\ w ex (case [#equalsData cre {KEY(f'(case [#unConstrData w] {N})')}] #tailList)) [#lessThanInteger {DL}]) [(case tag #unMapData (\ _ {START})) {SIG}]] error unit)")
PICK=r"(case m (\ _ #chooseList))"
F["pick"]=frame(rf"(case [(case fs (\ w ex m [#equalsData cre {KEY(f'[O {PICK} w]')}]) [#lessThanEqualsInteger {START}]) [(case tag #unMapData (\ _ {DL})) {SIG}]] unit)")
if __name__=="__main__":
    for n,s in F.items(): (H/f"{n}.src").write_text(s+"\n")
