from ramo import *
LT = "[#lessThanEqualsInteger [#unIData (case [#unConstrData x] (\\ _ #headList))] [#unIData [#headList dl]]]"
fused = lambda fb, eq="#equalsData": f"(case [(case tag {eq} (\\ _ x {LT})) SIG [cred (case fields (case [#tailList txr] [find KK]) {fb})]] unit)"
# a returned address or a range, opened by the same cred, then compared by an operator chosen by the tag
kk = dict(find=P["find"].replace("(\\ k v c raw [", "(\\ k raw _ v c [").replace("[(\\ w", "[(\\ w"), lock="[find open ins ref ref false]", sig="[(case sg [find (\\ x x)]) cre true]")
make("UNSAFE-r5-one-comparison-hole", final=fused("range"), **kk)
make("r6-one-comparison", final=fused("(case tag error range)"), **kk)
# lock opened around the body, so its field list and the output's field list feed one lovelace reader
make("r7-lock-as-output", lov2=LV, fund="[open (\\ _ lm FINAL) LOCK]", paid="[#lessThanEqualsInteger [lov lm] [lov more]]")
make("r8-lock-as-output-ada", fund="[open (\\ _ lm FINAL) LOCK]", paid="[#lessThanEqualsInteger [ada [#unValueData [#headList lm]]] [ada [#unValueData [#headList more]]]]")
# one value reader with a continuation, run on the lock with "drop the address, compare" and on outputs
make("r9-shared-paid-reader", lov2="val (\\ h [open (\\ a more [h a [#lookupCoin $ $ [#unValueData [#headList more]]]])])",
     fund="(let (funded [val (\\ _ #lessThanEqualsInteger) LOCK]) FINAL)", K="(\\ j [val (\\ a l [j (case [funded l] cre a)])])")
