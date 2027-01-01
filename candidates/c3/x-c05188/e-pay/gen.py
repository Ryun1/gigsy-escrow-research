"""gen.py: the payments built on d6b (step 2). Writes NAME.src and prints bits, run and price, plain and with #headList named (H) or (\\ _ #headList) named (N)."""
import sys; sys.path[:0]=['/Users/xxxx/auto-research/gigsy-escrow-research/candidates/c3/x-c05188/fractions']
import price as p
from parts import src,IT,OUT,V,ND,C,OUTS,ctx
N=r"(\ _ #headList)"; L2="[#mkCons "+ND+" closed]"
def EXP(v=V,z="kt",nd=ND,w="w",tl="closed"): return f"[#constrData {z} [#mkCons {w} [#mkCons {v} [#mkCons {nd} {tl}]]]]"
def aw(pay,cred=C,outs=OUTS): return rf"(\ w ex [#equalsData (case [#unConstrData {cred}] (\ kt [W [#equalsData {pay}] {outs}]))])"
old=aw(EXP()); assert src.count(old)==1
def T(t,cred=C): return rf"(\ w ex [#equalsData (case [#unConstrData {cred}] (\ kt [W {t} {OUTS}]))])"
IN=lambda hit:rf"[W [O (\ r res (case [#equalsData r own] false {hit}))] ins]"
FLD=r"(case [#unConstrData o] (\ _ f f))"
TG=ND.replace('kt','tag')
A={
 'd6b':old,
 'winner-from-fields':rf"[O (\ c _ ex [#equalsData (case [#unConstrData c] (\ kt [W [#equalsData {EXP(w='[#headList fs]')}] {OUTS}]))])]",
 'search-opens-redeemer':rf"(\ w ex [#equalsData (case [#unConstrData (case [#unConstrData [W [#equalsData {EXP(z='tag',nd=TG)}] {OUTS} fs]] {N})] (\ kt (case kt #headList)))])",
 'value-in-hit':aw(EXP(IN(r"(case res [O (\ _ t _ (constr 1 t))])"))),
 'output-changed':aw(rf"[O (\ _ t [#constrData kt [#mkCons w [#mkCons [#headList t] {L2}]]]) {OUT}]"),
 'output-fields-changed':aw(rf"[#constrData kt [#mkCons w (case [#unConstrData {OUT}] (\ _ f [#mkCons [#headList [#tailList f]] {L2}]))]]"),
 'nested-true':rf"(\ w ex [#equalsData (case [#unConstrData {C}] (\ kt {IN('[(' + chr(92) + ' _ true) [W [#equalsData '+EXP('[O '+N+' [#headList res]]')+'] '+OUTS+']]')}))])",
 'nested-open':rf"(\ w ex [#equalsData (case [#unConstrData {C}] (\ kt {IN('(case res [O ('+chr(92)+' _ t _ [('+chr(92)+' _ true) [W [#equalsData '+EXP('[#headList t]')+'] '+OUTS+']])])')}))])",
 'nested-key-in-hit':rf"(\ w ex [#equalsData (case [#unConstrData {C}] (\ kt kf {IN('(constr 1 [#mkCons [W [#equalsData '+EXP('[O '+N+' [#headList res]]')+'] '+OUTS+' kf] kf])')}))])",
 'UNSAFE-lists-compared':T(rf"(\ o [#equalsData [#listData {FLD}] [#listData [#mkCons w [#mkCons {V} {L2}]]]])"),
 'UNSAFE-address-then-rest':T(rf"[O (\ a rest (case [#equalsData a w] false [#equalsData [#listData rest] [#listData [#mkCons {V} {L2}]]]))]"),
 'constr-kt-named':rf"(\ w ex [#equalsData (case [#unConstrData {C}] (\ kt [(\ z [W [#equalsData [z [#mkCons w [#mkCons {V} [#mkCons [z ex] closed]]]]] {OUTS}]) [#constrData kt]]))])",
 'eq-search-named':None,
 'own-first':rf"(\ w ex [(\ o [#equalsData (case [#unConstrData {C}] (\ kt [W [#equalsData {EXP('[O '+N+' o]')}] {OUTS}]))]) {OUT}])",
 'outputs-by-two-cases':aw(EXP(),outs="").replace(' ]))])',']))])') if 0 else None,
 'credential-by-drop':rf"(\ w ex [#equalsData (case [#unConstrData {C}] (\ kt kf [W [#equalsData {EXP(z='tag',nd=TG)}] {OUTS} [#dropList kt kf]]))])",
 'UNSAFE-any-credential':rf"(\ w ex [#equalsData [O [O (\ k _ _ k)] [W [#equalsData {EXP(z='tag',nd=TG)}] {OUTS} fs]]])",
 'UNSAFE-payment-n3':aw(EXP(nd='bnd')),
 'UNSAFE-payment-n4':aw(EXP(nd='bnd')).replace(r"(\ w ex [","(\\ w ex (case ex error [")[:-1]+"))",
}
def variants(s):
    yield 's',s
    yield 'H',s.replace('#headList','H').replace('(let (','(let (H #headList ',1)
    yield 'N',s.replace(N,'N').replace('(let (',r'(let (N (\ _ #headList) ',1)
WHY={
 'UNSAFE-lists-compared':"; lets out a script winner with a hash beside it: only the datum slot carries the credential's tag, and Constr 1 [hash] is a datum given by hash\n",
 'UNSAFE-address-then-rest':"; the same hole as UNSAFE-lists-compared\n",
 'UNSAFE-any-credential':"; the winner may be a script: the credential's tag isn't looked at\n",
 'UNSAFE-payment-n3':"; e-pairs' UNSAFE-d6b-n3: refuses awards with a start, lets out fields after the winner\n",
 'UNSAFE-payment-n4':"; e-pairs' UNSAFE-d6b-n4: refuses awards with a start\n",
 'UNSAFE-first-output':"; only the first output to the winner counts and only its value: datum, reference script, credential's tag and fields after the winner aren't checked\n",
}
def show(n,s,save=True):
    out=[]
    for k,x in variants(s):
        q=p.price(x,p.scored('escrow')); out.append('refused' if q is None else f"{q[2]:9.2f} {q[0]:4d} {q[1]:7.1f}")
        if k=='s' and save: open(n+'.src','w').write(WHY.get(n,'')+x+'\n')
    print(f"{n:28s}",' | '.join(out))
if __name__=='__main__':
    for n,a in A.items():
        if a: show(n,src.replace(old,a),n!='d6b')
    # [W [#equalsData X]] as a function of X, for the signature and the outputs
    s=src.replace(old,rf"(\ w ex [#equalsData (case [#unConstrData {C}] (\ kt [Q {EXP()} {OUTS}]))])").replace("[W [#equalsData cre]]","[Q cre]").replace(") [O [O (\\ ins",r" Q (\ x [W [#equalsData x]])) [O [O (\ ins",1)
    show('equals-search-named',s)
    # one function "second field of the one whose first field is k" for inputs and outputs. Only the first output to the winner counts, only its value
    P=r"(\ k [W [O (\ r res (case [#equalsData r k] false (constr 1 res)))]])"
    s=src.replace(old,rf"(\ w ex [#equalsData (case [#unConstrData (case [#unConstrData w] (\ _ (case [#equalsData [P w {OUTS}] [O {N} [P own ins]]] error #headList)))] {N})])").replace(") [O [O (\\ ins",rf" P {P}) [O [O (\ ins",1)
    show('UNSAFE-first-output',s)
