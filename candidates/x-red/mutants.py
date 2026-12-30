"""mutants.py: weakened copies of posted-11472, each missing one check. The families must catch every one, or they prove little."""
import sys, itertools; sys.path[:0] = ["lab/r2", "lab", "candidates/x-red"]
import engine, family as F
src = open("candidates/r3-orch/posted-11472.src").read()
M = {"extra-ignored": ("(case txr (\\ _ #headList)) extra]", "(case txr (\\ _ #headList)) [#tailList [#mkCons w [#unListData (data 80)]]]]"),
     "payment-tag-fixed": ("[#constrData tag ", "[#constrData 0 "),
     "script-winner": ("(case kt #headList)", "#headList"),
     "poster-wins": ("(case [#equalsData poster (case [#unConstrData [first w]] (\\ kt (case kt #headList)))] ", "(case false "),
     "others-may-run": ("[#tailList [#unMapData rd]]", "[#unListData (data 80)]"),
     "deadline-inclusive": ("[#lessThanEqualsInteger [#unIData [first [first [first range]]]] [#unIData [#headList dl]]]", "[#lessThanInteger [#unIData [first [first [first range]]]] [#unIData [#headList dl]]]"),
     "refund-any-tag": ("[#unIData [#headList dl]]] tag)", "[#unIData [#headList dl]]] 1)")}
for name, (a, b) in M.items():
    assert src.count(a) == 1, (name, src.count(a)); f = f"candidates/x-red/UNSAFE-{name}.src"; open(f, "w").write(src.replace(a, b)); p = engine.Program(f); got = {}
    for fam, step in ((F.lead, 7), (F.winners, 5), (F.datums, 5), (F.redeemers, 1), (F.crowds, 6)):
        for t in itertools.islice(fam(), 0, None, step):
            r = t.runs()
            if (p.answer(r) == 1) != (F.ref.answer(r) == 1): got[fam.__name__] = got.get(fam.__name__, 0) + 1
    print(name, "CAUGHT" if got else "MISSED", got, flush=True)
