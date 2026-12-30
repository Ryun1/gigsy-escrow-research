from h import *
B=open('../gigsy-217.src').read().strip()
def sub(name,*rs):
    s=B
    for a,b in rs:
        assert s.count(a)>=1,(name,a); s=s.replace(a,b)
    go(name,s)
FK="[find (\\ o (case [funded [ada [#unValueData [f1 o]]]] datum [f0 o]))]"
RE=[("find (\\ k v c raw _ ","find (\\ k raw _ v c "),("(case ins [find f0 [f0 purpose] false])","[(case ins [find f0]) [f0 purpose] false]"),("(case signers [find (\\ x x) [f0 datum] true])","[(case signers [find (\\ x x)]) [f0 datum] true]")]
S0=B[B.index("(case [#equalsData\n"):B.index(" unit)")+6]
SIGN="[(case signers [find (\\ x x)]) [f0 datum] true]"
OUTS="(case ins (\\ _ #tailList))"
LE2="[#lessThanEqualsInteger [#unIData x] [#unIData [f1 datum]]]"
sub('reorder',*[r for r in RE if 'signers' not in r[0]],(S0,f"(case [#equalsData [f0 [f0 (case (case tag {OUTS} [#lessThanEqualsInteger [#unIData [f0 [f0 [f0 range]]]] [#unIData [f1 datum]]]) (case fields (\\ w e a b [{FK[1:-1]} a b w e]) purpose))]] {SIGN}] unit)"))
def V(name,sel,op0="#equalsData"): sub(name,RE[0],RE[1],(S0,f"(case [(case tag {op0} (\\ _ x {LE2})) {SIGN} [f0 [f0 {sel}]]] unit)"))
V('op-UNSAFE',f"(case fields (case {OUTS} {FK}) [f0 range])")
V('op-err',f"(case fields (case {OUTS} {FK}) (case tag error [f0 range]))")
OP1X="[#lessThanEqualsInteger [#unIData x] [#unIData [f1 datum]]]"
RNG2="[f0 [f0 range]]"
# C: award op does the last f0 itself, so a winner-less award crashes reading a field of an integer
sub('op-f0',RE[0],RE[1],(S0,f"(case [(case tag (\\ x [#equalsData [f0 x]]) (\\ x _ {OP1X})) [f0 (case fields (case {OUTS} {FK}) {RNG2})] {SIGN}] unit)"))
# C+h: find returns the item itself. NO REST CHECK -> UNSAFE
H=[("(case c [f1 h] v)","h"),("[f0 [f0 z]]","[f0 [f0 [f1 z]]]"),("[#unValueData [f1 (case ins","[#unValueData [f1 [f1 (case ins")]
FO="[(case ins [find f0]) [f0 purpose] false]"
sub('op-h-UNSAFE',RE[0],H[0],H[1],("[f1 (case ins [find f0 [f0 purpose] false])]",f"[f1 [f1 {FO}]]"),(S0,f"(case [(case tag (\\ x [#equalsData [f0 x]]) (\\ x _ {OP1X})) [f0 [f0 (case fields (case {OUTS} {FK}) [f0 range])]] {SIGN}] unit)"))
