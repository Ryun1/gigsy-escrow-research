"""gen2.py: the end as a check. `(case X #chooseList)` instead of `(case X unit)`: the list to be empty lies on the stack, then unit, then a leftover [] as the wrong answer."""
from gen import *
def left(s): return s.replace(r"(\ cre dl nil _ ",r"(\ cre dl nil ")      # the option's leftover [] stays on the stack
def endc(x): return f"[(case {PICK} (\\ h (case {x} #chooseList))) unit]"
RF=f"[{LE} {START} [#unIData h]]"
EN=left(prog(endc(rf"(case fs (\ w ex [#equalsData cre {key(o='tag')}]) {RF})")))
QO=r'[O (case [#unMapData m] (\ _ #chooseList)) w]'
o2={
 'UNSAFE-end-kt': left(prog(endc(rf"(case fs (\ w ex [#equalsData cre {key()}]) {RF})"))),
 'UNSAFE-end-tag': EN,
 'UNSAFE-end-in': left(prog(endc(rf"(case fs (\ w ex [#equalsData cre {key(i='tag')}]) {RF})"))),
 'UNSAFE-end-drop': left(prog(endc(rf"(case fs (\ w ex [#equalsData cre {keyd(FIRST('w'))}]) {RF})"))),
 'UNSAFE-end-tag-cre': left(prog(endc(rf"[(case fs (\ w ex [#equalsData {key()}]) [{LE} {START}]) (case tag cre [#unIData h])]"))),
 # one first-field reading for winner's credential and start; the tag picks the record
 'first-of-either': prog(E(rf"[(\ y m (case fs (\ w ex [#equalsData (case [#tailList [#unMapData m]] error cre) {key('y')}]) [{LE} [#unIData y] {DL}])) {FIRST('(case tag [#headList fs] bnd)')} {SIG}]")),
 # 9ee18e's: one reading for own reference and start
 'own-or-start': prog(E(rf"[(\ y m (case fs (\ w ex [#equalsData cre {key(QO).replace('own','y')}]) [{LE} [#unIData y] {DL}])) {FIRST('(case tag [#headList more] bnd)')} {SIG}]")),
}
if __name__=='__main__':
    for k,s in o2.items():
        if len(sys.argv)<2 or any(a in k for a in sys.argv[1:]): show(k,s)
