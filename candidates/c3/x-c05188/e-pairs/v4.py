from v2 import *
print('---')
# the search's own #headList opens the winner's address; the hash comes out by a drop on the credential's tag, so a script leaves nothing.
# The payment's two tags are then the redeemer's: they prove tag 0 and "nothing after the winner" together on an award.
def pay2(t1="tag", t2="tag"):
    p = pay().replace("[#constrData kt [#mkCons w", f"[#constrData {t1} [#mkCons w").replace("[#constrData kt ex]", f"[#constrData {t2} ex]")
    p = p.replace(f"(case [#unConstrData (case [#unConstrData w] {N})] (\\ kt ", "(case [#unConstrData w] (\\ _ ")
    return f"[#headList (case [#unConstrData {p}] #dropList)]"
K2 = pay2()
live = lambda aw, rf, arg: prog(f"(case [(case fs {aw} {rf}) {arg}] error unit)")
AWL = lambda K: f"(\\ w ex (case [{C} {K}] #tailList))"
LTE = f"[#lessThanEqualsInteger {START} {DLI}]"; ML = f"[#unMapData {MAP}]"
show("t-live", live(AWL(K2), f"[#lessThanInteger {DLI}]", f"[(case tag #unMapData (\\ _ {START})) {MAP}]"))
show("t-d6b", prog(frame(f"(case {L} {I} cre)", KEY=K2)))
show("UNSAFE-t-notag", live(AWL(K2), f"(\\ _ [#lessThanInteger {DLI} {START}])", ML))
show("t-ret", live(AWL(K2), f"(\\ _ (case {LTE} tag))", ML))
SG = f"(case [#tailList {ML}] #lookupCoin cre)"
show("UNSAFE-t-garb", prog(f"(case [(case fs (\\ w ex [#equalsData {K2}]) (\\ _ {LTE})) {SG}] unit)"))
show("t-garb-tag", prog(f"(case [(case fs (\\ w ex [#equalsData {K2}]) (\\ _ (case tag error {LTE}))) {SG}] unit)"))
