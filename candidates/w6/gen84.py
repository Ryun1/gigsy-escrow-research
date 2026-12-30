"""Q84: keyed lookups, built from 11,038's text. usage: gen84.py"""
import re, sys
sys.argv = ["x"]; exec(open(__file__.replace("gen84", "gen")).read().split("# A: a test")[0])
def loop(params, step, hit): return "(\\ " + params + " raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t " + step.format(miss="(case t [s s])", hit=hit) + ")]))"
CRED = "[#unConstrData (case [#unConstrData w] (\\ _ #headList))]"
def pay(v): return "[#constrData kt [#mkCons w [#mkCons " + v + " " + NN + "]]]"
VO = "[open (\\ _ #headList) {}]"
G = "(case g " + SIG + ")"
# k1: the loop hands (key, rest) to its body through an opener given at the use; `whole x` opens a bare item as (item, x). Hit = head of rest.
op = "[op (\\ k r (case [#equalsData key k] {miss} {hit})) h]"
WH = " whole (\\ x k h [k h x]) open "
sg = "(\\ sg rd "
make("k1-opener", (LOOP + " open ", loop("op key", op, "[#headList r]") + WH),
  (G, "(case g (\\ sg rd [search [whole rd] poster sg]))"),
  ("(\\ kt " + PAY + ")", "(\\ kt kf [search [whole kf] " + pay(VO.format("[search open own ins]")) + " " + OUTS + "])"))
# k1b: the same, whole written as a two-argument lambda that gives the item as its own rest; a hit returns bare headList, the input's rest is reopened outside
# k2: the loop compares a view of the item with the key and returns the item
view = "(case [#equalsData key [v h]] {miss} h)"
make("k2-view", (LOOP + " open ", loop("v key", view, "") + " open "),
  (G, "(case g (\\ sg [(\\ _ #headList) [search (\\ z z) poster sg]]))"),
  ("(\\ kt " + PAY + ")", "(\\ kt [(\\ _ #headList) [search (\\ z z) " + pay(VO.format("[open (\\ _ #headList) [search [open (\\ a _ a)] own ins]]")) + " " + OUTS + "]])"))
# k3: key and rest-check both given; a wrong rest refuses and the lookup goes on. Outputs are looked up by address; kt must then be shown to be 0 separately.
chk = "[op (\\ k r (case (case [#equalsData key k] false [j r]) {miss} {hit})) h]"
make("k3-refuse", (LOOP + " open ", loop("op j key", chk, "#headList") + " open "),
  (G, "(case g [search (\\ k h [k h h]) (\\ _ true) poster])"),
  ("(\\ kt " + PAY + ")", "(\\ kt (case kt [search open (\\ r [#equalsData [#listData r] [#listData [#mkCons " + VO.format("[search open (\\ r (constr 1 r)) own ins]") + " " + NN + "]]]) w " + OUTS + "]))"))
# k4: own loop for the inputs (keyed, unnamed), the shared loop only compares whole items
whole = "(case [#equalsData key h] {miss} {hit})"
make("k4-twoloops", (LOOP, loop("key", whole, "#headList")), (G, "(case g [search poster])"),
  (PAY, "[search " + pay("(case [#unListData ins] [(\\ p [p p]) (\\ s h t [open (\\ r res (case [#equalsData r own] (case t [s s]) " + VO.format("[#headList res]") + ")) h])])") + " " + OUTS + "]"))
# k5: 11,038 itself, but the test's own refusal moved into the loop for all three searches (rest always seen)
