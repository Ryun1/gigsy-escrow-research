"""Builds w6's whole programs from 11,038's text by replacing named parts. usage: gen.py  (writes *.src here)"""
from pathlib import Path
H = Path(__file__).parent
base = (H.parent / "x0/base-11038.src").read_text()
LOOP = "(\\ test raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [test h] (case t [s s]) #headList))]))"
SIG = "[search [#equalsData poster]]"
NN = "[#unListData (data 82d87980d87a80)]"
OUTS = "(case txr (\\ _ #headList))"
IN = "[search [open (\\ r res (case [#equalsData r own] false (constr 1 res)))] ins]"
VAL = "[open (\\ _ #headList) " + IN + "]"
PAY = "[search [#equalsData [#constrData kt [#mkCons w [#mkCons " + VAL + " " + NN + "]]]] " + OUTS + "]"
def make(name, *reps):
    s = base
    for a, b in reps:
        assert s.count(a) == 1, (name, s.count(a), a)
        s = s.replace(a, b)
    (H / (name + ".src")).write_text(s)
P2 = "[#equalsData [#constrData kt [#mkCons w [#mkCons [open (\\ _ #headList) [#headList res]] " + NN + "]]]]"
# A: a test may answer constr 2 newtest newlist: the loop starts again on another list. Self is handed over at the use.
SW = "[search search [open (\\ r res (case [#equalsData r own] false (constr 2 " + P2 + " " + OUTS + ")))] ins]"
make("UNSAFE-a-switch",
  (PAY, SW), (SIG, "[search search [#equalsData poster]]"),
  (LOOP, "(\\ s p d (case [#unListData d] (\\ h t (case [p h] [s s p [#listData t]] #headList [s s]))))"))
# A2: the same with the cheap inner loop and the knot outside
make("UNSAFE-a2-switch",
  (PAY, SW.replace("search search", "search")),
  (LOOP, "[(\\ q [q q]) (\\ z test raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [test h] (case t [s s]) #headList [z z]))]))]"))
BIN = "(\\ h [#equalsData {} h])"
def boolfix(name, src, reps):
    s = (H / (src + ".src")).read_text()
    for a, b in reps:
        assert s.count(a) == 1, (name, s.count(a), a); s = s.replace(a, b)
    (H / (name + ".src")).write_text(s)
# A with every test answering in constr (a boolean may not meet a third branch)
def cs(t): return "(\\ h (case [" + t + " h] (constr 0) (constr 1)))"
OPENIN = "(case [#equalsData r own] false (constr 2 "
for n in ("a", "a2"):
    boolfix(n + "c-switch", "UNSAFE-" + n + "-switch", [(P2, cs(P2)), ("[#equalsData poster]", cs("[#equalsData poster]")), (OPENIN, OPENIN.replace("false", "(constr 0)"))])
# B: switch and plain hit share branch 1: the loop restarts on what waits; so a plain hit returns the loop itself
L = "[(\\ q [q q]) (\\ s p d (case [#unListData d] (\\ h t (case [p h] [s s p [#listData t]] [s s]))))]"
TIN = "[open (\\ r res (case [#equalsData r own] false (constr 1 " + P2 + " " + OUTS + ")))]"
s = base
i = s.index("(search "); j = s.index(" open (\\ k x"); s = s[:i + 1] + s[j + 1:]
a = s.index("(case [#unMapData"); b = s.index(") range] error unit")
rest = s[a:b + 1]
rest = rest.replace("(case g " + SIG + ")", "[#headList rd]")
old = "(case [#equalsData (case [#unConstrData (case [#unConstrData w] (\\ _ #headList))] (\\ kt " + PAY + ")) poster] #chooseList)"
assert old in rest
K = "(case [#unConstrData (case [#unConstrData w] (\\ _ #headList))] (\\ kt kf "
rest = rest.replace(old, K + "[(\\ _ (case [#equalsData [#headList kf] poster] #chooseList)) [f " + TIN + " ins]]))")
(H / "b-restart.src").write_text(s[:a] + "(case g (\\ sg rd [(\\ f " + rest + " ) [" + L + " [#equalsData poster] sg]]))" + s[b + 1:])
