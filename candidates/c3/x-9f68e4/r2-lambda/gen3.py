"""gen3.py: third round on two-of-three. z takes the LIST of keys: z p l = (case l (case SIGNERS [p p])), so the end of the signers is [z p] and main is [r [r KEYS]]"""
from gen import w,KEYS,SIGS
def tt(main,dl=1): return f'(\\ c (case (case [#unConstrData c] {"#dropList" if dl else "(\\ _ q q)"}) (\\ tx ri (case (case [#unConstrData tx] (\\ _ [#dropList 8])) (\\ sg _ {main})))))'
EQ={'b':'[#equalsByteString [#unBData k] [#unBData x]]','d':'[#equalsData k x]'}
U='(\\ _ unit)'
for e,E in EQ.items():
  s='' if e=='b' else '-d'
  # s2 with #dropList
  w('two__s2x'+s, tt(f'[(\\ z [(\\ r [{U} (case (case {KEYS} r) r)]) [z (\\ p x sr k (case {E} [(case sr [p p] (\\ _ kr (case kr [z p]))) k] (\\ kr kr)))]]) (\\ p (case {SIGS} [p p]))]'))
  # s4
  w('two__s4'+s, tt(f'[(\\ z [(\\ r [{U} [r [r {KEYS}]]]) [z (\\ p x sr k (case {E} [(case sr [p p] (\\ _ [z p])) k] (\\ kr kr)))]]) (\\ p l (case l (case {SIGS} [p p])))]'))
  # s5: itself last, so the end of the signers is z alone; r gets a dummy
  w('two__s5'+s, tt(f'[(\\ z [(\\ r [{U} [r [r {KEYS}]]]) [z (\\ x sr p k (case {E} [(case sr p z) p k] (\\ kr kr))) c]]) (\\ p _ l (case l [(case {SIGS} p) p]))]'))
  # s6: s5, the signers opened once
  w('two__s6'+s, tt(f'[(\\ z [(\\ r [{U} [r [r {KEYS}]]]) [z (\\ x sr p k (case {E} [(case sr p z) p k] (\\ kr kr))) c]]) (\\ p _ [(\\ y l (case l y)) [(case {SIGS} p) p]])]'))
