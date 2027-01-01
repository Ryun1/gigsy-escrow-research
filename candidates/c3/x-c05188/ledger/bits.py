"""Bits of each road in the memo's tables, any name at 12 bits (needs no context; run cost isn't given here)."""
import sys; from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[4]/'lab')); import uplc
names='ctx tx t i info opt dat f g o K out v addr range low kind own k L B M a b ins'.split()
R=[('datum: info -> its fields by the tag -> opt -> first','(case [#unConstrData [#headList (case [#unConstrData info] #dropList)]] (\\ _ #headList))'),
('datum: from own output, own input known (inline only)','(case [#unConstrData [#headList [#dropList 2 L]]] (\\ _ #headList))'),
('datum: first of the witness map (hash only)','(case [#headList [#unMapData [#headList [#dropList 9 t]]]] (\\ _ d d))'),
('signers from the front','[#unListData [#headList [#dropList 8 L]]]'),
('signers after the range','(\\ range #headList)'),
('range -> start as a number','[#unIData (case [#unConstrData (case [#unConstrData (case [#unConstrData range] (\\ _ #headList))] (\\ _ #headList))] (\\ _ #headList))]'),
('range -> start with g','[#unIData (case [g [g [#unConstrData range]]] (\\ _ #headList))]'),
('range -> upper bound (wrong value)','(case [#unConstrData range] (\\ _ #tailList))'),
('outputs from t','(case t (\\ _ #headList))'),('outputs from all fields','[#headList [#dropList 2 L]]'),
('redeemers map from t','[#unMapData [#headList [#dropList 8 t]]]'),
('only entry','[#headList M]'),('its key','(case [#headList M] (\\ k _ k))'),('its redeemer','(case [#headList M] (\\ _ r r))'),
('our reference from the entry','(case [#unConstrData (case [#headList M] (\\ k _ k))] (\\ _ #headList))'),
('our reference from info','(case [#unConstrData info] (\\ _ #headList))'),('redeemer from the context','[#headList i]'),
('info from i','(case i (\\ _ #headList))'),
('ADA by lookupCoin','[#lookupCoin $ $ [#unValueData v]]'),('ADA as first twice','(case [#headList (case [#headList [#unMapData v]] (\\ _ #unMapData))] (\\ _ #unIData))'),
('empty name from the value','[#unBData (case [#headList [#unMapData v]] (\\ k _ k))]'),('$ (depends on the byte)','$'),
('refuse if a < b','(case [#lessThanInteger a b] K)')]
for n,s in R: print(f"{uplc.bits(uplc.conv(uplc.read(uplc.tokens(s)),names),0):4}  {n:52} {s}")
