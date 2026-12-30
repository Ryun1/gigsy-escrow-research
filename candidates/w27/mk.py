# Builds W27's count checks by text substitution from W26's whole-map forms. Run from the repo root.
import pathlib
W=pathlib.Path('candidates/w26'); O=pathlib.Path('candidates/w27')
def sub(s,*prs):
    for a,b in prs:
        assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
    return s
snap=(W/'UNSAFE-tail-snap.src').read_text(); c10=(W/'UNSAFE-tail-c10.src').read_text()
K='[#unListData (data 82d87980d87a80)]'; N='[#unListData (data 81d87a80)]'
# 1 nullList eats extra where it waits; its answer goes through a gate in front of tailList
(O/'gate-null-snap.src').write_text(sub(snap,('(case tag (case fields (\\ w (case','(case tag (case (case fields (\\ w (case'),
  ('poster] #tailList)))','poster] #nullList))) error #tailList)')))
# 2 extra as the fields of NoDatum, tag twice, constant [None]
(O/'nodatum-c10.src').write_text(sub(c10,('(\\ w (case','(\\ w extra (case'),(K,'[#mkCons [#constrData tag extra] '+N+']')))
# 3 the joint datum slot: payment's constructor is kt, tag only in the datum slot. Hole: Constr 1 [w, hash]
s=sub(snap,('(case tag (case fields (\\ w (case','(case fields (\\ w extra (case'),(K,'[#mkCons [#constrData tag extra] '+N+']'),
  ('poster] #tailList)))','poster] #tailList))'),('[#headList dl]]] fields)','[#headList dl]]] tag)'))
(O/'UNSAFE-joint-slot.src').write_text(s)
# 4 as 3, with nothing proving tag or extra: extra thrown away. Sets the budget only
(O/'UNSAFE-drop-both.src').write_text(sub(snap,('(case tag (case fields (\\ w (case','(case fields (\\ w _ (case'),
  ('poster] #tailList)))','poster] #tailList))'),('[#headList dl]]] fields)','[#headList dl]]] tag)')))
(O/'UNSAFE-drop-c10.src').write_text(sub(c10,('(\\ w (case','(\\ w _ (case')))
(O/'UNSAFE-drop-snap.src').write_text(sub(snap,('(\\ w (case','(\\ w _ (case')))
