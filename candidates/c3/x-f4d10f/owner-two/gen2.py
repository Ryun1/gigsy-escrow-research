"""gen2.py: second batch of hand-made layouts (uses gen.py's pieces)."""
from pathlib import Path
from gen import L,I,OL,O,K,key,ctx
P={}
# first round reads the key, a miss enters an inner search with the test bound: the outer one has no self
P['first-round-apart']=ctx(f"(case {L} (\\ x r [(\\ e (case [e x] (case r [(\\ g [g g]) (\\ s x r (case [e x] (case r [s s]) unit))]) unit)) [#equalsData {K}]]))")
# the test keeps its waiting key by giving back a function: a round is [s s e], list on the stack
P['list-on-stack-test-handed']=ctx(f"[(\\ g [g g [#equalsData {K}] {L}]) (\\ s e l (case l (\\ x (case [e x] [s s e] (\\ r unit)))))]")
# option opened inside the loop by case, for a cheaper miss
P['option-case-in-loop']=ctx(f"[(\\ g (case {L} [g g])) (\\ s x r (case {OL} (\\ d n (case [#equalsData x {key('d')}] (case r [s s]) unit))))]")
# one pair-to-pair opener by the tag (exact): context to tx, info to option
P['pair-opener']=f"[(\\ p (\\ c [(\\ g (case [#unListData [#headList (case [p [#unConstrData c]] (\\ t [#dropList 8]))]] [g g])) (\\ s x r (case [#equalsData x (case [p [#unConstrData [#headList (case [#unConstrData c] (\\ t [#dropList 2]))]]] (\\ t #headList))] (case r [s s]) unit))])) (\\ y [#unConstrData [#headList (case y #dropList)]])]"
# the leftover [] is the search's r: loop first sees the option, then the signers
P['rest-and-bytes']=ctx(f"[(\\ g (case {L} [g g])) (\\ s x r (case [#equalsByteString [#unBData x] [#unBData {K}]] (case r [s s]) unit))]")
# option left under the search on the stack, the leftover [] eaten by the hit
P['option-under-search']=ctx(f"(case {OL} (case {L} [(\\ g [g g]) (\\ s x r d (case [#equalsData x {key('d')}] [(case r [s s]) d] (\\ n unit)))]))")
P['option-under-m']=ctx(f"(case {OL} (\\ d [(\\ g [g g]) (\\ s l (case l (\\ x (case [#equalsData x {key('d')}] [s s] (\\ r n unit))))) {L}]))")
for n,s in P.items(): Path(n+'.src').write_text(s+'\n')
print(*P)
