"""gen2.py: second round on two-of-three, from two__staged (the walk of the signers is a value that waits for its key)"""
from gen import w,tt,eq,KEYS,SIGS
TXH='[#headList (case [#unConstrData tx] (\\ _ [#dropList 8]))]'
def ttx(main): return f'(\\ c (case (case [#unConstrData c] (\\ _ q q)) (\\ tx ri {main})))'
MAINF=f'[(\\ _ unit) [(case [(case {KEYS} r) r] r) r]]'
MAIN=f'[(\\ _ unit) (case (case {KEYS} r) r)]'
# s1: form B inside, f on the stack
GB=f'(\\ g x sr k (case {eq()} [(case sr [g g] (\\ _ kr f [(case kr f) f])) k] (\\ kr _ kr)))'
w('two__s1', tt(f'[(\\ r {MAINF}) [(\\ g (case {SIGS} [g g])) {GB}]]'))
# s1i: the signers are opened where they're used, once
w('two__s1i', ttx(f'[(\\ r {MAINF}) [(\\ g (case [#unListData {TXH}] [g g])) {GB}]]'))
# s2: two functions from one knot (polyvariadic tie): [p p] walks on, [z p] starts again with the next key
PHI=f'(\\ p x sr k (case {eq()} [(case sr [p p] (\\ _ kr (case kr [z p]))) k] (\\ kr kr)))'
Z=lambda s:f'(\\ p (case {s} [p p]))'
w('two__s2', tt(f'[(\\ z [(\\ r {MAIN}) [z {PHI}]]) {Z(SIGS)}]'))
w('two__s2i', ttx(f'[(\\ z [(\\ r {MAIN}) [z {PHI}]]) {Z("[#unListData "+TXH+"]")}]'))
# s2l: the list of signers named instead of its Data
w('two__s2l', tt(f'[(\\ z [(\\ r {MAIN}) [z {PHI}]]) [(\\ l p (case l [p p])) {SIGS}]]'))
# s3: no z, the start written twice
w('two__s3', tt(f'[(\\ r {MAIN}) [(\\ p (case {SIGS} [p p])) {PHI.replace("[z p]",f"(case {SIGS} [p p])")}]]'))
