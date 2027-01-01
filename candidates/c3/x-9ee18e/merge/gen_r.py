from gen import *
LOOP=lambda L,hit: f"[(\\ s [(case [#unListData {L}] s) s]) (\\ x r s (case [#equalsData x cre] [(case r s) s] {hit}))]"
def ctx(body): return f"[O [O (\\ _ tx cr (case cr (\\ red i (case i [O (\\ _ opt _ (case opt [O [O (\\ cre dl _ _ {body}"
RED="(case [#unConstrData red] (\\ t n (case t error (case n error unit))))"
put("r7","refund: best-10289's opener, time-lock's loop",
 ctx(f"(case [#dropList 6 tx] (\\ rg u [O [O [O (\\ s _ _ _ (case [#lessThanEqualsInteger [#unIData s] [#unIData [#headList dl]]] {LOOP('[#headList u]',RED)}))]] rg]))"),defs=(O,))
put("r8","r7, the range opened in the branch itself and the loop fed by its rest",
 ctx(f"(case [#dropList 6 tx] [O [O [O (\\ s _ _ _ (\\ u (case [#lessThanEqualsInteger [#unIData s] [#unIData [#headList dl]]] {LOOP('[#headList u]',RED)})))]]])"),defs=(O,))
put("r9","r8 with the shared search helper",
 ctx(f"(case [#dropList 6 tx] [O [O [O (\\ s _ _ _ (\\ u (case [#lessThanEqualsInteger [#unIData s] [#unIData [#headList dl]]] (case (case u [W [#equalsData cre]]) error)))]]])"))
put("r9","r8 with the shared search helper, its hit handing on the redeemers map",
 ctx(f"(case [#dropList 6 tx] [O [O [O (\\ s _ _ _ (\\ u (case [#lessThanEqualsInteger [#unIData s] [#unIData [#headList dl]]] [(\\ _ {RED}) (case u [W [#equalsData cre]])])))]]])"))
put("r10","r9 with the map opened, as every merged program does",
 ctx(f"(case [#dropList 6 tx] [O [O [O (\\ s _ _ _ (\\ u (case [#lessThanEqualsInteger [#unIData s] [#unIData [#headList dl]]] (case [#unMapData (case u [W [#equalsData cre]])] (\\ _ _ {RED}))))) ]]])"))
