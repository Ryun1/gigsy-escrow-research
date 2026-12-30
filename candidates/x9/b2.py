HEAD="""(let (open (\\ k x (case [#unConstrData x] (\\ _ fs (case fs k)))) search (\\ test raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [test h] (case t [s s]) #headList))])))
[open [open (\\ ins txr cr (case cr (\\ red more (case more [open (\\ own opt _ (case opt [open [open (\\ poster dl _ _
(case [#dropList 6 txr] [open [open (\\ bnd closed _ g
%s)]])
)]]))]))))]])"""
SIG="[#unMapData (case g [search [#equalsData poster]])]"
LO="[open (\\ _ #headList) [search [open (\\ r res (case [#equalsData r own] false (constr 1 res)))] ins]]"
def SE(t): return f"[search [#equalsData [#constrData {t} [#mkCons w [#mkCons {LO} [#mkCons [#constrData tag extra] closed]]]]] (case txr (\\ _ #headList))]"
FW="(case [#unConstrData w] (\\ _ #headList))"
def KEY(v):
    if v=='r1': return f"[{SE('tag')} (case [#unConstrData {FW}] #dropList)]"
    if v=='r2': return f"(case [#unConstrData {FW}] (\\ kt {SE('kt')}))"
    if v=='sum': return f"(case [#unConstrData {FW}] (\\ kt {SE('[#addInteger tag kt]')}))"
def E(v): return f"[#equalsData poster {KEY(v)}]"
LATE="[#lessThanEqualsInteger [#unIData (case [#unConstrData bnd] (\\ _ #headList))] [#unIData [#headList dl]]]"
def disp(v,aw,rf):       # aw, rf: what award and refund give; rf gets the word that must be right
    if v=='r2': return f"(case [#unConstrData red] (\\ tag fields (case tag (case fields (\\ w extra {aw})) (case {LATE} {rf('fields')}))))"
    return f"(case [#unConstrData red] (\\ tag fields (case fields (\\ w extra {aw}) (case {LATE} {rf('tag')}))))"
def body(v,train):
    if train=='plain': return f"(case {SIG} (\\ _ rest (case {disp(v,f'(case {E(v)} rest)',lambda x:x)} error unit)))"
    if train=='ite':   return f"(case (case {SIG} {disp(v,f'[#ifThenElse {E(v)}]',lambda x:f'(\\ _ _ {x})')}) error unit)"
    if train=='null':  return f"(case (case {SIG} (\\ _ {disp(v,f'(case {E(v)} #nullList)',lambda x:f'(\\ _ {x})')})) error unit)"
if __name__=='__main__':
    for v in('r1','r2','sum'):
        for t in('plain','ite','null'): open(f'candidates/x9/q-{v}-{t}.src','w').write(HEAD%body(v,t)+'\n')
