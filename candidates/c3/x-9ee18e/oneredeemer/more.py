"""More END variants: picks at places both paths reach, an empty Value, the leftover lists."""
import gen as G
from gen import *
PICK = f"(case [#unMapData {SIG}] (\\ _ #chooseList))"
PT = lambda z: f"(case [(case tag #unMapData (\\ _ {z})) {SIG}] (\\ _ #chooseList))"
A0 = f"(\\ w ex [#equalsData {K}])"; R0 = f"[#lessThanEqualsInteger {START}]"
KT = KEY(i2="tag"); KS = KEY(i1="tag")
G.out.clear(); G.out.update({
 "UNSAFE-sb-slot": f"(case [(case {QB} (\\ _ l (case l (\\ s _ [#lessThanEqualsInteger [#unIData s]]) [#equalsData cre]))) (case fs (\\ w ex {KT}) {D})] unit)",
 "UNSAFE-sb-slot1": f"(case [(case {QB} (\\ _ l (case l (\\ s _ [#lessThanEqualsInteger [#unIData s]]) [#equalsData cre]))) (case fs (\\ w ex {KS}) {D})] unit)",
 "UNSAFE-pick-tail": f"(case [(case fs {A0} {R0}) [{PT('g')} cre {D}]] unit)",
 "UNSAFE-pick-fs": f"(case [(case [{PICK} fs nil] {A0} {R0}) (case tag cre {D})] unit)",
 "UNSAFE-pick-path": f"(case [[{PICK} (case fs {A0} {R0}) {R0}] (case tag cre {D})] unit)",
 "map-lambda": f"(case [(case fs {A0} {R0}) [(case tag (\\ m (case [#tailList [#unMapData m]] error cre)) (\\ _ {D})) {SIG}]] unit)",
 "tail-end": f"(case [#unMapData {SIG}] (\\ _ t (case (case [(case fs {A0} {R0}) (case tag cre {D})] (case tag t nil)) error unit)))",
 "UNSAFE-start-tail-named": f"(case (case {QB} (\\ _ l (case fs (\\ w ex [#equalsData cre {KEY('[O [#chooseList l] w]')}]) [#lessThanEqualsInteger [#unIData [#headList l]] {D}]))) unit)",
 "UNSAFE-ift-both": f"(case (case [(case tag #unMapData (\\ _ dl)) {SIG}] [#ifThenElse (case fs (\\ w ex [#equalsData cre {K}]) [#lessThanEqualsInteger {START} {D}])]) error unit)",
 "UNSAFE-ift-bound": f"(case (case {QB} (case fs (\\ w ex [#ifThenElse [#equalsData cre {K}]]) (\\ _ l [#lessThanInteger {D} [#unIData [#headList l]]]))) error unit)",
})
if __name__ == "__main__":
    for k in G.out: show(k)
