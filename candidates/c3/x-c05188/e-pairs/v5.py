from v2 import *
print('---')
K = pay(); ML = f"[#unMapData {MAP}]"; LTS = f"[#lessThanEqualsInteger {START} [#unIData d]]"
EQ = f"[{C} {K}]"
# the list picks the path: empty = award, one element = refund
show("UNSAFE-p-list", prog(f"(case (case {L} (\\ d _ {LTS}) (case fs (\\ w ex {EQ}))) unit)"))
show("p-list-fs", prog(f"(case (case {L.replace('(\\ _ dl)', '(\\ _ (case fs error dl))')} (\\ d _ {LTS}) (case fs (\\ w ex {EQ}))) unit)"))
# the comparison picks the path: a refund compares the poster with the poster
show("p-eq", prog(f"(case [(case [{C} (case fs (\\ w ex {K}) cre)] #tailList [#lessThanInteger {DLI}]) [(case tag #unMapData (\\ _ {START})) {MAP}]] error unit)"))
# tag picks the path; one empty list proves "one redeemer" or "no field"
show("p-tag", prog(f"(case [(case tag (case fs (\\ w ex (case {EQ} #tailList))) (\\ _ (case [#lessThanEqualsInteger {START} {DLI}] fs))) {ML}] error unit)"))
# "skip one, take the head" named, on both
nam = lambda s: s.replace(N, "N").replace("(let (W", f"(let (N {N} W", 1)
show("d6b-n", nam(prog(frame(f"(case {L} {I} cre)"))))
show("d6i-n", nam(prog(frame(f"(case {L} I cre)", "[O I bnd]"), f"I {I}")))
