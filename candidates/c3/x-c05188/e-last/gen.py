"""gen.py: last steps on d6b's front part. Each entry: name, lets, last step. Prints bits, run, price, run on award / refund and the bits against d6b.
Usage: gen.py [NAME ..]"""
import sys; sys.path.insert(0,'/Users/xxxx/auto-research/gigsy-escrow-research/candidates/c3/x-c05188/fractions')
import price as P, uplc
from pathlib import Path
H=Path(__file__).resolve().parent; ctx=P.scored('escrow')
N=r"(\ _ #headList)"; SIG="(case g [W [#equalsData cre]])"; MAP=f"[#unMapData {SIG}]"
FIRST=lambda x:f"(case [#unConstrData {x}] {N})"
START=f"[#unIData {FIRST('bnd')}]"; DL="[#unIData [#headList dl]]"; LE="#lessThanEqualsInteger"; J=r"(\ d _ [#unIData d])"
def pay(o='kt',i='kt',ex='ex',cl='closed'):
    return rf"[W [#equalsData [#constrData {o} [#mkCons w [#mkCons [O {N} [W [O (\ r res (case [#equalsData r own] false (constr 1 res)))] ins]] [#mkCons [#constrData {i} {ex}] {cl}]]]]] (case tx {N})]"
def key(c=None,unc=True,**k):
    c=c or FIRST('w'); c=f"[#unConstrData {c}]" if unc else c
    return rf"(case {c} (\ kt {pay(**k)}))"
def keyd(c,o='tag',i='tag'):            # the credential's tag as a drop count
    return rf"[{pay(o,i)} (case [#unConstrData {c}] #dropList)]"
def prog(final,lets=''):
    return rf"(let (W (\ test raw (case [#unListData raw] [(\ p [p p]) (\ s h t (case [test h] (case t [s s]) #headList))])) O (\ k x (case [#unConstrData x] (\ _ fs (case fs k)))) {lets}) [O [O (\ ins tx cr (case cr (\ red (case [#unConstrData red] (\ tag fs more (case more [O (\ own opt _ (case opt [O [O (\ cre dl nil _ (case [#dropList 6 tx] [O [O (\ bnd closed _ g {final})]]))]]))]))))))]])"
E=lambda x:f"(case {x} unit)"
PICK=f"[(case tag #unMapData (\\ _ dl)) {SIG}]"      # a list with nothing behind its head on both paths, if there's one redeemer
CT="[O [#chooseList t] w]"
out={
 'ctl-d6b': E(rf"[(case fs (\ w ex [#equalsData {key()}]) [{LE} {START}]) (case [(case tag #tailList (\ _ dl)) {MAP}] {J} cre)]"),
 # 1 the tag picks a list, both with an empty tail; its head is the deadline
 'UNSAFE-tail-kt': E(rf"(case {PICK} (\ h t (case fs (\ w ex [#equalsData cre {key(CT)}]) [{LE} {START} [#unIData h]])))"),
 'UNSAFE-tail-tag': E(rf"(case {PICK} (\ h t (case fs (\ w ex [#equalsData cre {key(CT,o='tag')}]) [{LE} {START} [#unIData h]])))"),
 'UNSAFE-tail-first': E(rf"(case {PICK} (\ h t [(\ f (case fs (\ w ex [#equalsData cre {key('[f w]',o='tag')}]) [{LE} [#unIData [f bnd]] [#unIData h]])) [O [#chooseList t]]]))"),
 'UNSAFE-tail-first-in': E(rf"(case {PICK} (\ h t [(\ f (case fs (\ w ex [#equalsData cre {key('[f w]',i='tag')}]) [{LE} [#unIData [f bnd]] [#unIData h]])) [O [#chooseList t]]]))"),
 'UNSAFE-tail-first-drop': E(rf"(case {PICK} (\ h t [(\ f (case fs (\ w ex [#equalsData cre {keyd('[f w]')}]) [{LE} [#unIData [f bnd]] [#unIData h]])) [O [#chooseList t]]]))"),
 'tail-drop': E(rf"(case {PICK} (\ h t (case fs (\ w ex [#equalsData cre {keyd(CT)}]) [{LE} {START} [#unIData h]])))"),
 # 2 a reader made by the tag, used three times
 'reader-three': E(rf"[(\ k (case fs (\ w ex [#equalsData cre {key('[O k w]')}]) [{LE} [O k bnd] (case dl k)])) (case {MAP} (\ _ (case tag #chooseList (\ _ {J}))))]"),
 # 3 the converter is the tag's: #unConstrData or #unIData, read three times
 'convert-three': E(rf"[(\ z (case {MAP} (\ _ t (case fs (\ w ex [#equalsData (case t error cre) {key('[O z w]',unc=False)}]) [{LE} [O z bnd] (case dl z)])))) (\ h _ [(case tag #unConstrData #unIData) h])]"),
 # 4 #chooseList gives the whole award's answer, the number behind it is the wrong one
 'UNSAFE-choose-answer': E(rf"[(case {MAP} (\ _ (case tag #chooseList (\ _ {LE})))) (case fs (\ w ex [#equalsData cre {key()}]) {START}) {DL}]"),
 # 5 path by a list the tag picks: map or the redeemer's own fields
 'path-by-fields-or-map': E(rf"(case [(case tag #unMapData (\ _ fs)) {SIG}] (\ _ t [#equalsData cre (case fs (\ w ex {key(CT,i='tag')}))]) [{LE} {START} {DL}])"),
 # 6 the fields' function takes head and tail of the picked list
 'UNSAFE-fields-take-list': E(rf"(case {PICK} (case fs (\ w ex _ t [#equalsData cre {key(CT,o='tag')}]) (\ d _ [{LE} {START} [#unIData d]])))"),
}
def show(k,s,save=True):
    p=P.price(s,ctx)
    if save: (H/f'{k}.src').write_text(s+'\n')
    if p is None: print(f'{k:26} refuses a scored one, bits {uplc.bits(uplc.parse(s))}'); return
    e=[P.price(s,[c])[1] for c in ctx]; print(f'{k:26} {p[0]} bits ({p[0]-1460:+d})  run {p[1]:.1f}  ({e[0]:.1f} / {e[1]:.1f})  {p[2]:.2f}  lacks {p[2]-10173:.1f}')
if __name__=='__main__':
    for k,s in out.items():
        if len(sys.argv)<2 or any(a in k for a in sys.argv[1:]): show(k,prog(s) if isinstance(s,str) else prog(*s))
