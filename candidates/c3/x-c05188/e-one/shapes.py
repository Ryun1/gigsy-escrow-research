"""shapes.py [names]: escrow programs in which award and refund share one expression. Writes NAME.src, prints bits, run (award, refund), price."""
import sys; C="/Users/xxxx/auto-research/gigsy-escrow-research/candidates/c3/x-c05188/"
sys.path[:0]=[C+"fractions"]; sys.dont_write_bytecode=True
import price as P; from pathlib import Path
H=Path(__file__).resolve().parent; ctx=P.scored("escrow")
N="(\\ _ #headList)"; E="[#equalsData cre]"; SIG=f"(case g [W {E}])"; OUTS=f"(case tx {N})"; CRED=f"(case [#unConstrData w] {N})"
VAL=f"[O {N} [W [O (\\ r res (case [#equalsData r own] false (constr 1 res)))] ins]]"
START=f"[#unIData (case [#unConstrData bnd] {N})]"; DLN="[#unIData [#headList dl]]"; J="(\\ d _ [#unIData d])"
def PAY(a="kt",b="kt",w="w",ex="ex",closed="closed"): return f"[#constrData {a} [#mkCons {w} [#mkCons {VAL} [#mkCons [#constrData {b} {ex}] {closed}]]]]"
def FIND(**k): return f"[W [#equalsData {PAY(**k)}] {OUTS}]"
def KEY(cred=CRED,**k): return f"(case [#unConstrData {cred}] (\\ kt {FIND(**k)}))"
L=f"[(case tag #tailList (\\ _ dl)) [#unMapData {SIG}]]"; V=f"(case {L} {J} cre)"
HEAD="(let (W (\\ test raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [test h] (case t [s s]) #headList))])) O (\\ k x (case [#unConstrData x] (\\ _ fs (case fs k)))) %s)\n[O [O (\\ ins tx cr (case cr (\\ red (case [#unConstrData red] (\\ tag fs more (case more [O (\\ own opt _ (case opt [O [O (\\ cre dl nil _ "
def top(body,lets=""): return HEAD%lets+body+")]]))]))))))]])"
def prog(final,lets=""): return top(f"(case [#dropList 6 tx] [O [O (\\ bnd closed _ g\n {final})]])",lets)
K0="(case [#unMapData m] (\\ _ #chooseList))"
def named(body): return f"(case [(\\ m {body}) {SIG}] unit)"
S={}
S["d6b"]=prog(f"(case [(case fs (\\ w ex [#equalsData {KEY()}]) [#lessThanEqualsInteger {START}]) {V}] unit)")
# 1 one opener for the winner's credential and the start's bound; the tag then says what the opened list is for
first=lambda aw: f"(case [#unConstrData (case fs (\\ w _ {CRED}) bnd)] (\\ kt {aw}))"
S["UNSAFE-open-tag"]=prog(f"(case [(case {L} (\\ d _ z [#lessThanEqualsInteger [#unIData z] [#unIData d]]) {E}) {first(f'(case tag (case fs (\\ w ex {FIND()})) #headList)')}] unit)")
S["UNSAFE-open-fs"]=prog(f"(case [(case {L} (\\ d _ z [#lessThanEqualsInteger [#unIData z] [#unIData d]]) {E}) {first(f'(case fs (\\ w ex {FIND()}) #headList)')}] unit)")
# 2 the branch is what the range's opener runs
S["range-arg"]=top(f"(case [#dropList 6 tx] (\\ range g\n (case [O [O (case fs (\\ w ex _ closed _ [#equalsData {KEY()}]) [O (\\ s _ _ _ [#lessThanEqualsInteger [#unIData s]])])] range {V}] unit)))")
# 3 one walk over the outputs for both: a refund's test looks at no output
HL=f"(case tag (\\ m (case fs (\\ w _ (case [#unConstrData [O {K0} w]] #dropList)))) (\\ _ closed))"
S["UNSAFE-one-walk"]=prog(f"(case [#equalsData cre [W (case fs (\\ w ex [#equalsData {PAY('tag','tag')}]) (\\ _ [#lessThanInteger {DLN} {START}])) {OUTS} [{HL} {SIG}]]] unit)")
# 4 the redeemer compared whole with the True that closes the bound; nothing else looks at a refund's tag or fields
S["UNSAFE-whole-red"]=prog(named(f"(case [#equalsData red [#headList closed]] (case fs (\\ w ex [#equalsData cre {KEY('[O '+K0+' w]')}])) [#lessThanEqualsInteger {START} {DLN}])").replace(PAY(),PAY('kt','tag')))
# 5 one comparison of numbers: the tag is the award's own bound
S["UNSAFE-one-number"]=prog(named(f"[#lessThanEqualsInteger (case fs (\\ w ex (case [#equalsData cre {KEY('[O '+K0+' w]')}] 1)) {START}) (case tag tag {DLN})]"))
# 6 one #equalsData for both: a refund's answer is turned into Data
S["UNSAFE-one-equal"]=prog(named(f"[#equalsData (case tag cre red) (case fs (\\ w ex {KEY('[O '+K0+' w]')}) (case [#lessThanEqualsInteger {START} {DLN}] cre))]"))
# 7 the tag drops from [poster, deadline]
S["UNSAFE-drop-pick"]=prog(named(f"[(case fs (\\ w ex [#equalsData {KEY('[O '+K0+' w]',b='tag')}]) (\\ v [#lessThanEqualsInteger {START} [#unIData v]])) [#headList [#dropList tag [#mkCons cre dl]]]]"))
# 9 one search for both: the payment among the outputs, or the redeemer itself in the list that closes the bound; what lies behind is the key or the deadline
S["one-search"]=prog(named(f"[(case tag {E} (\\ v [#lessThanEqualsInteger {START} [#unIData v]])) [W [#equalsData (case fs (\\ w ex {PAY('tag','tag')}) red)] (case tag {OUTS} [#listData closed]) (case fs (\\ w _ (case [#unConstrData [O {K0} w]] #dropList)) dl)]]"))
# 10 the tag drops from [redeemers, deadline]: the signature's own #headList takes what is left
S["UNSAFE-sign-drops"]=prog(f"(case [(case fs (\\ w ex [#equalsData {KEY(b='tag')}]) (\\ v [#lessThanEqualsInteger {START} [#unIData v]])) (case g (\\ sg rs [(case tag (\\ m (case [#tailList [#unMapData m]] error cre)) (\\ v v)) [W {E} sg (case tag rs dl)]]))] unit)")
# 8 the walk's result is the branch: signature's stack holds what the tag chose
S["UNSAFE-base"]=prog(named(f"(case fs (\\ w ex [#equalsData cre {KEY()}]) [#lessThanEqualsInteger {START} {DLN}])"))
WHY={"UNSAFE-open-fs":"lets out tag 0 without a field: the poster's key is compared with the start, and unequal is good","UNSAFE-open-tag":"lets out tag 1 with a winner whose credential holds a number: it is read as the start","UNSAFE-one-walk":"refuses 4 refunds: a refund needs an output to walk over","UNSAFE-whole-red":"lets out tag 1 with a winner and a hash, tag 2 with a winner and a datum",
"UNSAFE-one-number":"lets out tag 0 without a field, and tag 1 with a winner when the deadline is 0 or less","UNSAFE-one-equal":"lets out tag 1 with a winner: the redeemer never equals the winner's key","UNSAFE-drop-pick":"lets out tag 1 with a winner and a hash","UNSAFE-sign-drops":"lets out tag 1 with a winner and a hash","UNSAFE-base":"neither the tag nor one redeemer is proved"}
def show(n,s):
    r=P.price(s,ctx); t=[P.price(s,[c]) for c in ctx]
    print(f"{n:16}", f"{r[2]:.2f} {r[0]} bits, run {r[1]:.1f} ({t[0][1]:.1f}, {t[1][1]:.1f})" if r else f"refuses a scored one {[bool(x) for x in t]}",flush=True)
if __name__=="__main__":
    for n,s in S.items():
        if len(sys.argv)>1 and n not in sys.argv[1:]: continue
        (H/f"{n}.src").write_text((f"; {WHY[n]}\n" if n in WHY else "")+s+"\n"); show(n,s)
