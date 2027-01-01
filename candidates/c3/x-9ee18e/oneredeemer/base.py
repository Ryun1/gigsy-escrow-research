"""The frame with neither the redeemer's tag nor 'one redeemer' proved."""
import gen as G
from gen import *
G.out.clear(); G.out.update({
 "UNSAFE-base-no-tag-no-single": f"(case [(\\ _ (case fs (\\ w ex [#equalsData cre {K}]) [#lessThanEqualsInteger {START} {D}])) {SIG}] unit)",
 "UNSAFE-ift-no-tag": f"(case (case [#unMapData {SIG}] (case fs (\\ w ex [#ifThenElse [#equalsData cre {K}]]) (\\ _ _ [#lessThanInteger {D} {START}]))) error unit)",
})
if __name__ == "__main__":
    for k in G.out: show(k)
