# builds Q89 variants from shared text pieces
from pathlib import Path
D=Path(__file__).parent
OPEN='open (\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))'
W='w (\\ p [p p])'
REF='(\\ _ [open [open [open (\\ s _ _ _ (case [#lessThanEqualsInteger [#unIData s] [#unIData [#headList dl]]] fields))]]])'
PAY='[#constrData kt [#mkCons w0 [#mkCons [open (\\ _ #headList) [#headList res]] [#unListData (data 82d87980d87a80)]]]]'
def frame(pre,mid):
    return f'''(let ({pre}) [open [open (\\ ins txr cr (case cr (\\ red more (case more [open (\\ own opt _ (case opt [open [open (\\ poster dl _ _ (case [#dropList 6 txr] (\\ range g
 {mid})))]]))]))))]])'''
def loop(L,test,hit,w='w',s='s',h='h',t='t'):
    return f'(case {L} [{w} (\\ {s} {h} {t} (case {test} (case {t} [{s} {s}]) {hit}))])'
# W1: three loops written in place, sharing only the self-application \p [p p]
sig=lambda w:'(case g (\\ sg '+loop('[#unListData sg]','[#equalsData poster h]','#headList',w)+'))'
outs=lambda w:loop('[#unListData (case txr (\\ _ #headList))]',f'[#equalsData {PAY} h]','#headList',w)
inn=lambda w,o:f'(case [#unListData ins] [{w} (\\ s h t [open (\\ r res (case [#equalsData r own] (case t [s s]) {o})) h])])'
award=lambda loops:f'(case fields (\\ w0 (case [#equalsData (case [#unConstrData (case [#unConstrData w0] (\\ _ #headList))] (\\ kt {loops})) poster] #chooseList)))'
def whole(w,pre): return frame(pre,f'''(case [(case [#unMapData {sig(w)}] (\\ _ (case [#unConstrData red] (\\ tag fields (case tag {award(inn(w,outs(w)))} {REF}))))) range] error unit)''')
D.joinpath('w1-inline.src').write_text(whole('w',W+' '+OPEN))
# --- one knot, three lists as state ---
PAYh=PAY
END='(case [#equalsData [#headList kf] poster] [#chooseList lf])'
KEY='[#unConstrData (case [#unConstrData w0] (\\ _ #headList))]'
def one(m1,m2,m3,curry=False,r=''):
    # curry: each level takes its own list, so waiting lists stay on the spine
    L=lambda x: f'(\\ {x} ' if curry else '('
    if curry:
        aw=f'(case fields (\\ w0 lf (case {KEY} (\\ kt kf (case i (\\ ih it [open (\\ r res (case [#equalsData r own] {m2} (\\ o (case o (\\ oh ot (case [#equalsData {PAY} oh] {m3} {END})))))) ih]))))))'
        # refund ignores i and o
        body=f'(\\ s g {r} (case g (\\ gh gt (case [#equalsData poster gh] {m1} (\\ i (case [#unConstrData red] (\\ tag fields (case tag {aw} (\\ _ {REF})))))))){")" if not r else ")"}'
    else:
        aw=f'(case fields (\\ w0 lf (case {KEY} (\\ kt kf (case i (\\ ih it [open (\\ r res (case [#equalsData r own] {m2} (case o (\\ oh ot (case [#equalsData {PAY} oh] {m3} {END}))))) ih]))))))'
        body=f'(\\ s g i o (case g (\\ gh gt (case [#equalsData poster gh] {m1} (case [#unConstrData red] (\\ tag fields (case tag {aw} {REF})))))))'
    lists='[#unListData sg] [#unListData ins] [#unListData (case txr (\\ _ #headList))]'
    return frame(OPEN,f'(case g (\\ sg rest (case [(case [#unMapData [#headList rest]] (\\ _ [(\\ p [p p]) {body} {lists}])) range] error unit)))')
D.joinpath('a1-onebody.src').write_text(one('[s s gt i o]','[s s g it o]','[s s g i ot]'))
D.joinpath('a2-waiting.src').write_text(one('[s s gt]','[s s g it]','[s s g i ot]',True))
B=(D.parent/'x0/base-11038.src').read_text()
def sub(a,b,s=B):
    assert s.count(a)==1,(a,s.count(a)); return s.replace(a,b)
SI='[open (\\ _ #headList) [search [open (\\ r res (case [#equalsData r own] false (constr 1 res)))] ins]]'
h1=sub(SI,'(case [#unListData ins] [(\\ p [p p]) (\\ s h t [open (\\ r res (case [#equalsData r own] (case t [s s]) [open (\\ _ #headList) [#headList res]])) h])])')
D.joinpath('h1-inputs-inline.src').write_text(h1)
# signer loop in place, the helper for the other two
SS='(case g [search [#equalsData poster]])'
D.joinpath('h2-signers-inline.src').write_text(sub(SS,'(case g (\\ sg '+loop('[#unListData sg]','[#equalsData poster h]','#headList','(\\ p [p p])')+'))'))
# w10's opposite: the search helper is itself tied to the contract: contract = \self test raw
