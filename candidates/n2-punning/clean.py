"""Based on candidates/r2-super/found/12938-1757-rf.src (the n2-cleanroom design), with names and swappable parts."""
from ramo import D
import uplc
def make(name, **kw):
    p = dict(
     defs="open (\\ p q (case [#unConstrData q] (\\ _ fs (case fs p)))) lov (\\ l [#lookupCoin $ $ [#unValueData [#headList l]]]) loop (\\ f l (case l [f f])) ",
     fst="fst [open (\\ a _ a)]", ctx="[open (let (FST) [open (\\ ins txr crest TXB)])]",
     txb="(case crest (\\ red more (case more PURP)))",
     purp="[open (\\ ref dopt _ (case dopt [open [open (\\ cre dl _ _ RNG)]]))]",
     rng="(case [#dropList 6 txr] (\\ range sg TOP))",
     sl="[#unListData [#headList sg]]",
     top="[loop (\\ self x (case [#equalsData cre x] [loop self] [(\\ _ _ unit) BODY])) SL]",
     body="[loop (\\ self [open (\\ r rest (case rest [open [open (\\ c st lm _ t OWN)]]))]) [#unListData ins]]",
     own="(case [#equalsData r ref] NOT (case DEC error HIT))",
     no="[(\\ z (case [#equalsData z c] z)) [loop self t]]", hit="c",
     dec="(case [#unConstrData red] (\\ tag fields (case tag (case fields (\\ w ex AWARD)) (case EARLY fields))))",
     early="[#lessThanEqualsInteger [#unIData [fst [fst [fst range]]]] [#unIData [#headList dl]]]",
     award="(case [#equalsData [#constrData tag [#mkCons cre ex]] [fst w]] [loop (\\ self [open (\\ a more (case (case [#equalsData a w] false [#lessThanEqualsInteger [lov lm] [lov more]]) [loop self] (\\ _ RET)))]) [#unListData (case txr (\\ _ #headList))]])",
     ret="ex"); p.update(kw)
    s = f"(let ({p['defs']}) {p['ctx']})"
    for k in ("fst", "txb", "purp", "rng", "top", "body", "own", "dec", "early", "award", "no", "hit", "sl", "ret"):
        s = s.replace({"no": "NOT"}.get(k, k.upper()), p[k])
    (D / f"{name}.src").write_text(s + "\n"); return s
make("q0-clean")
make("q1-fields-choose", dec="(case [#unConstrData red] (\\ tag fields (case fields (\\ w ex AWARD) (case EARLY tag))))", ret="(case tag ex)")
make("q2-signature-inside", top="[(\\ _ unit) BODY]", hit="[loop (\\ self x (case [#equalsData cre x] [loop self] (\\ _ c))) SL]")
make("q3-lock-as-test", no="[(\\ z (case [z c] z)) [loop self t]]", hit="[#equalsData c]")
make("q4-purpose-as-input", defs="open (\\ p q (case [#unConstrData q] (\\ _ fs (case fs p)))) deep (\\ k [open (\\ x rest (case rest [open [open [k x]]]))]) lov (\\ l [#lookupCoin $ $ [#unValueData [#headList l]]]) loop (\\ f l (case l [f f])) ",
     purp="[deep (\\ ref cre dl _ _ _ RNG)]", body="[loop (\\ self [deep (\\ r c st lm _ t OWN)]) [#unListData ins]]")
make("q5-double-opener", defs="open (\\ p q (case [#unConstrData q] (\\ _ fs (case fs p)))) oo (\\ k [open [open k]]) lov (\\ l [#lookupCoin $ $ [#unValueData [#headList l]]]) loop (\\ f l (case l [f f])) ",
     ctx="(let (FST) [oo (\\ ins txr crest TXB)])", purp="[open (\\ ref dopt _ (case dopt [oo (\\ cre dl _ _ RNG)]))]",
     body="[loop (\\ self [open (\\ r rest (case rest [oo (\\ c st lm _ t OWN)]))]) [#unListData ins]]")
make("UNSAFE-q6-tag-as-false", dec="(case [#unConstrData red] (\\ tag fields (case fields (\\ w ex AWARD) (case EARLY tag))))")
