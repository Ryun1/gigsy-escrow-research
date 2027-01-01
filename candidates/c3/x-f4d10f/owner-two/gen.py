"""gen.py: writes the hand-made layouts of owner-two as NAME.src (no search; every layout is spelled out below)."""
from pathlib import Path
L="[#unListData [#headList (case [#unConstrData tx] (\\ t [#dropList 8]))]]"
I="(case rest (\\ t #headList))"
OL=f"(case [#unConstrData {I}] #dropList)"
O=f"[#headList {OL}]"
key=lambda o:f"(case [#unConstrData {o}] (\\ t #headList))"
K=key(O)
ctx=lambda b:f"(\\ c (case (case [#unConstrData c] #dropList) (\\ tx rest {b})))"
P={}
P['key-handed-on']=ctx(f"[(\\ g (case {L} [g {K} g])) (\\ k s x r (case [#equalsData x k] (case r [s k s]) unit))]")
P['test-handed-on']=ctx(f"[(\\ g (case {L} [g [#equalsData {K}] g])) (\\ e s x r (case [e x] (case r [s e s]) unit))]")
P['datum-handed-on']=ctx(f"[(\\ g (case {L} [g {O} g])) (\\ d s x r (case [#equalsData x {key('d')}] (case r [s d s]) unit))]")
# rest stays under the search's arguments on the stack; a miss gives it back
P['rest-on-stack']=f"(\\ c (case (case [#unConstrData c] #dropList) (\\ tx (case {L} [(\\ g [g g]) (\\ s x r rest (case [#equalsData x {K}] [(case r [s s]) rest] unit))]))))"
# first round reads the long way, a miss hands on a list from which the same code reads the key: only the test function fits
P['key-by-case']=ctx(f"(case (case [#unConstrData {O}] #dropList) (\\ k n [(\\ g (case {L} [g g])) (\\ s x r (case [#equalsData x k] (case r [s s]) unit))]))")
P['key-by-lambda']=ctx(f"[(\\ k [(\\ g (case {L} [g g])) (\\ s x r (case [#equalsData x k] (case r [s s]) unit))]) {K}]")
P['test-by-lambda']=ctx(f"[(\\ e [(\\ g (case {L} [g g])) (\\ s x r (case [e x] (case r [s s]) unit))]) [#equalsData {K}]]")
# option's case starts the recursion: d, [] ; the [] says "load the signers"
P['UNSAFE-nil-loads-signers']=ctx(f"(case {OL} [(\\ g [g g]) (\\ s d l (case l (\\ x r (case [#equalsData x {key('d')}] [s s d r] unit)) [s s d {L}]))])")
# option put in front of the signers: one list, one case binds both
P['option-consed']=ctx(f"(case [#mkCons {O} {L}] (\\ d l [(\\ g (case l [g g])) (\\ s x r (case [#equalsData x {key('d')}] (case r [s s]) unit))]))")
P['key-consed']=ctx(f"(case [#mkCons {K} {L}] (\\ k l [(\\ g (case l [g g])) (\\ s x r (case [#equalsData x k] (case r [s s]) unit))]))")
# picks in the loop
P['pick-ifthenelse']=ctx(f"(case {OL} (\\ d n [(\\ g [g g]) (\\ s l (case l (\\ x [#ifThenElse [#equalsData x {key('d')}] (\\ r unit) [s s]]))) {L}]))")
P['bytes-compared']=ctx(f"(case {OL} (\\ d n [(\\ g (case {L} [g g])) (\\ s x r (case [#equalsByteString [#unBData x] [#unBData {key('d')}]] (case r [s s]) unit))]))")
P['tail-for-drop']=ctx(f"[(\\ g (case {L} [g g])) (\\ s x r (case [#equalsData x {key(f'[#headList (case [#unConstrData {I}] (\\ t #tailList))]')}] (case r [s s]) unit))]")
# signers' field by case: the later fields stay under everything and the hit eats them
P['fields-under-hit']=ctx(f"(case (case [#unConstrData tx] (\\ t [#dropList 8])) (\\ a (case [#unListData a] [(\\ g [g g]) (\\ s x r (case [#equalsData x {K}] (case r [s s]) (\\ y unit)))])))")
# chain opener on lists: [w [w [info]]] = [key], [w [tx..]] = tx's fields
P['list-opener']=f"[(\\ w (\\ c (case (case [#unConstrData c] #dropList) (\\ tx rest (case [w [w [#tailList rest]]] (\\ k n [(\\ g (case {L} [g g])) (\\ s x r (case [#equalsData x k] (case r [s s]) unit))])))))) (\\ l (case [#unConstrData [#headList l]] #dropList))]"
# two readings of the option in the hit/miss: info bound by lambda only
P['info-by-lambda']=ctx(f"[(\\ i [(\\ g (case {L} [g g])) (\\ s x r (case [#equalsData x {key('[#headList (case [#unConstrData i] #dropList)]')}] (case r [s s]) unit))]) {I}]")
# headList named AND option by case
P['headlist-named-inside-key']=ctx(f"(case {OL} (\\ d n [(\\ g (case {L} [g g])) (case [#unConstrData d] (\\ t f s x r (case [#equalsData x [#headList f]] (case r [s s]) unit)))]))")
for n,s in P.items(): Path(n+'.src').write_text(s+'\n')
print(*P)
