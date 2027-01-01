from gen import *
def ctx(body,names="cre _ _ _"): return f"[O [O (\\ ins tx cr (case cr (\\ red more (case more [O (\\ own opt _ (case opt [O [O (\\ {names} {body}"
MAP='[#unMapData (case [#dropList 7 tx] [W [#equalsData cre]])]'
MAP6='[#unMapData (case u [W [#equalsData cre]])]'
def pay(k,w,tail,h=""): return f"[W [#equalsData [#constrData {k} [#mkCons {w} [#mkCons {VAL} {tail}]]]] {OUT}{h}]"
C1='[#unConstrData (case [#unConstrData w] (\\ _ #headList))]'
ND='[#mkCons [#constrData tag ex] '+NON+']'
ONE='(\\ _ r (case r error unit))'
put("a1","award: constant tail, tag by one case, leftovers and the map's tail by chooseList, winner opened by O",
  ctx(f"(case [(case {MAP} (\\ _ (case [#unConstrData red] (\\ tag fs (case tag (case fs [O (\\ c _ (case [#equalsData cre (case [#unConstrData c] (\\ kt {pay('kt','[#headList fs]',CON)}))] #chooseList))])))))) cre] error unit)"))
put("a5","a1, winner named",
  ctx(f"(case [(case {MAP} (\\ _ (case [#unConstrData red] (\\ tag fs (case tag (case fs (\\ w (case [#equalsData cre (case {C1} (\\ kt {pay('kt','w',CON)}))] #chooseList)))))))) cre] error unit)"))
put("a6","tag twice in the payment, key by dropping the credential's tag, map's tail by itself",
  ctx(f"(case [#unConstrData red] (\\ tag fs (case fs (\\ w ex (case [#equalsData cre {pay('tag','w',ND,' (case '+C1+' #dropList)')}] (case {MAP} {ONE}))))))"))
put("a7","a6 with the winner opened by O",
  ctx(f"(case [#unConstrData red] (\\ tag fs (case fs [O (\\ c _ ex (case [#equalsData cre {pay('tag','[#headList fs]',ND,' (case [#unConstrData c] #dropList)')}] (case {MAP} {ONE})))])))"))
put("a8","a6 with [None] from the lower bound",
  ctx(f"(case [#dropList 6 tx] [O [O (\\ _ closed _ u (case [#unConstrData red] (\\ tag fs (case fs (\\ w ex (case [#equalsData cre {pay('tag','w',ND.replace(NON,'closed'),' (case '+C1+' #dropList)')}] (case {MAP6} {ONE}))))))))"))
put("a9","constant tail, tag, leftovers and map's tail each by a case",
  ctx(f"(case [#unConstrData red] (\\ tag fs (case tag (case fs (\\ w ex (case [#equalsData cre (case {C1} (\\ kt {pay('kt','w',CON)}))] (case ex error (case {MAP} {ONE}))))))))"))
