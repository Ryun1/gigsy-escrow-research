"""v.py NAME..: writes the named layouts (macros below) to NAME.src"""
import re,sys
M={}
M['J']=r'(\ k x (case [#unConstrData x] (\ _ f (case f k))))'
M['CL']=r'(case [#unMapData [#headList [#dropList 8 T]]] (\ _ #chooseList))'
M['INS']='[#unListData ins]'
M['OUTS']=r'[#unListData (case T (\ _ #headList))]'
def prog(main,W,**kw):
    s=r'[(\ J [(\ W '+main+') '+W+']) @J]'
    m={**M,**kw}
    for _ in range(9): s=re.sub(r'@(\w+)',lambda g:m[g[1]],s)
    return s
Wg=r'[J (\ key V _ f [(case V f) (\ k [(\ z [z z]) (\ z l (case l [J (\ a (case [#equalsData key a] (\ _ [z z]) k))] k))])])]'
mainq=r'[J [J (\ ins T q [(case [#tailList q] W) @F1])]]'
F2=r'(\ val _ H (case [H H @OUTS] (\ v (case [#equalsData v val] error #headList))))'
body=r'(case [#subtractInteger [#unIData [J @CL @D]] [#unIData n]] error unit)'
P={
 # both searches return the found element's fields as a value: walk with itself as continuation
 'g1':prog(mainq,Wg,F1=r'[J (\ n _ _ G '+body+')]',D='[(case [G G @INS] W) '+F2+']'),
 # inputs in continuation style
 'g2':prog(mainq,Wg,F1=r'[J (\ n _ _ G '+body+')]',D=r'[G (\ r _ [(case r W) '+F2+']) @INS]'),
 'g3':prog(mainq,Wg,F1=r'[J (\ n _ _ G '+body+')]',D=r'[(case [G (\ r _ r) @INS] W) '+F2+']'),
}
Wb=r'[J (\ key V _ k [(\ z [z z]) (\ z l (case l [J (\ a (case [#equalsData key a] (\ _ [z z]) (case V k)))] k))])]'
mainb=r'[J [J (\ ins T q [(case [#tailList q] W) @K1 @INS])]]'
Db=r'[S (\ v _ r (case r (\ w (case [#equalsData w v] error S)))) @OUTS]'
DIFF='[#subtractInteger [#unIData m] [#unIData n]]'
def b(k1,**kw): return prog(mainb,Wb,K1=k1,D=Db,DIFF=DIFF,**kw)
P.update({
 # k: the new datum opened by J with a continuation; the pick is on the final unit
 'k1':b(r'[J (\ n _ _ r _ [(\ S (case @D [J (\ m _ (case @DIFF error [@CL unit]))])) (case r W)])]'),
 'k2':b(r'[J (\ n _ _ r [@CL [(\ S (case @D [J (\ m _ _ (case @DIFF error unit))])) (case r W)]])]'),
 'k3':b(r'[J (\ n _ _ r _ [(\ S (case (case @D [J (\ m (case @DIFF error @CL))]) error unit)) (case r W)])]'),
 # the redeemers' tail walked by the output search itself
 'k4':b(r'[J (\ n _ _ r _ [(\ S (case (case [#unMapData [#headList [#dropList 8 T]]] (\ _ [S @D])) [J (\ m _ _ (case @DIFF error unit))])) (case r W)])]'),
})
OM=r'(\ z [z z])'
NEW='[#unIData [J @CL @X]]'
XX=r'(case r (\ w (case [#equalsData w v] error #headList)))'
def mi(main,W,**kw):
    return m('T',W='@none',main=main.replace('@WW',W),none='unit',**kw)
def m(k1,W=Wb,main=mainb,**kw): return prog(main,W,K1=k1,OM=OM,NEW=NEW,X=XX,DIFF='[#subtractInteger @NEW [#unIData n]]',**kw)
K1o=r'[J (\ n _ _ r _ '
P.update({
 # e: a hit gets the loop itself; the end of the list returns a builtin the hit needs (the rest of the list is worked out first)
 'e1':m(K1o.replace('r _','_ r _')+r'[(case r W) (\ val _ L r t (case [#subtractInteger [L t [J @CL (case r (\ w (case [#equalsData w val] error #headList)))]] [#unIData n]] error unit)) @OUTS])]',
        W=r'[J (\ key V _ k [@OM (\ z l (case l [J (\ a [(case [#equalsData key a] (\ L _ L) (case V k)) [z z]])] #unIData))])]'),
 # the same, the end returning the old count, which only the second search's own k can carry: k = (constr-free) list hit, so the end is k applied by the hit
 # x: what the third walk carries: the datum, its number as Data, the number, the difference
 'x1':m(K1o+r'[(\ S (case [#subtractInteger [#unIData [J @CL [S (\ v _ r [S @X]) @OUTS]]] [#unIData n]] error unit)) (case r W)])]'),
 'x2':m(K1o+r'[(\ S (case [#subtractInteger [#unIData [S (\ v _ r [S [J @CL @X]]) @OUTS]] [#unIData n]] error unit)) (case r W)])]'),
 'x3':m(K1o+r'[(\ S (case [#subtractInteger [S (\ v _ r [S @NEW]) @OUTS] [#unIData n]] error unit)) (case r W)])]'),
 'x4':m(K1o+r'[(\ S (case [S (\ v _ r [S @DIFF]) @OUTS] error unit)) (case r W)])]'),
 # h: one run. h1: W is its own fixed point, the element's field count tells the phase
 'h1':mi(W=r'[@OM (\ w [J (\ key V _ [@OM (\ z k l (case l [J (\ a (case [#equalsData key a] (\ _ [z z k]) (\ r (case r (\ x xs (case xs (\ d _ (case [#subtractInteger [#unIData [J @CL d]] [#unIData (case k [J (\ n _ _ n)])]] error (case [#equalsData x [#headList V]] error [z z unit]))) (\ _ [(case r [w w]) V @OUTS])))))))] k))])])]',
   main=r'[J [J (\ ins T q [(\ W [(case [#tailList q] W) @K1 @INS]) @WW])]]'),
 # h2: one loop that carries key, fields and state
 'h2':mi(W=r'(\ z key V _ k l (case l [J (\ a (case [#equalsData key a] (\ r [z z key V r k]) (\ r (case r (\ x xs (case xs (\ d _ (case [#subtractInteger [#unIData [J @CL d]] [#unIData (case k [J (\ n _ _ n)])]] error (case [#equalsData x [#headList V]] error [z z key V V unit]))) (\ _ [(case r [J [z z]]) V @OUTS])))))))] k))',
   main=r'[J [J (\ ins T q [(\ W [(case [#tailList q] [J [W W]]) @K1 @INS]) @WW])]]'),
 # h3: a hit is handed the loop, which takes a new k (and so a new phase); no name for the second search
 'h3':m(K1o.replace('r _','_ r _')+r'(case [#subtractInteger [#unIData [J @CL [#headList [(case r W) (\ v _ L r (case r (\ w (case [#equalsData w v] error L)))) @OUTS]]]] [#unIData n]] error unit))]',
        W=r'[J (\ key V _ [@OM (\ z k l (case l [J (\ a [(case [#equalsData key a] (\ L _ [L k]) (case V k)) [z z]])] k))])]'),
 'h4':m(K1o.replace('r _','_ r _')+r'(case [#subtractInteger [#unIData (case [#unConstrData (case [(case r W) (\ v _ L r (case r (\ w (case [#equalsData w v] error L)))) @OUTS] @CL)] (\ _ #headList))] [#unIData n]] error unit))]',
        W=r'[J (\ key V _ [@OM (\ z k l (case l [J (\ a (case [#equalsData key a] (\ _ [z z k]) [(case V k) [z z]]))] k))])]'),
 # h5: h4 with the loop's start shared by name, hits as in the best file (structure 1)
 'h5':m(K1o+r'[(\ S (case [#subtractInteger [#unIData (case [#unConstrData (case [S (\ v _ r (case r (\ w (case [#equalsData w v] error S)))) @OUTS] @CL)] (\ _ #headList))] [#unIData n]] error unit)) (case r W)])]',
        W=r'[J (\ key V _ [@OM (\ z k l (case l [J (\ a (case [#equalsData key a] (\ _ [z z k]) (case V k)))] k))])]'),
})
def st(body,k1=r'[J (\ n _ _ r [(case r W) (\ v _ r (case @DIFF error unit)) @OUTS])]'):
    return m(k1,W=r'[J (\ key V _ [@OM (\ z k l (case l [J '+body+'] k))])]')
P.update({
 # s: the loop's state is what a hit is given; a hit's answer becomes the state, and the walk always goes on
 's1':st(r'(\ a r [z z (case [#equalsData key a] k [(case V k) r])])'),
 's2':st(r'(\ a (case [#equalsData key a] (\ _ [z z k]) (\ r [z z [(case V k) r]])))'),
})
def en(E,k1,wb=r'(\ key V _ (case V (\ v _ (\ k [@OM (\ z l (case l [J (\ a (case [#equalsData key a] (\ _ [z z]) [k v]))] @E))]))))',**kw):
    return m(k1,W='[J '+wb+']',E=E,**kw)
P.update({
 # t: the third walk carries the whole output; the value is compared when the list has ended
 't0':m(K1o+r'[(\ S (case [#subtractInteger [#unIData [J @CL [S (\ _ _ S) @OUTS]]] [#unIData n]] error unit)) (case r W)])]',
        W=r'[J (\ key V _ k [@OM (\ z l (case l [J (\ a (case [#equalsData key a] (\ _ [z z]) (case V k)))] (case k (\ w (case [#equalsData w [#headList V]] error #headList)))))])]'),
 't1':en(r'(case k (\ w (case [#equalsData w v] error #headList)))',r'[J (\ n _ r _ [(\ S (case [#subtractInteger [#unIData [J @CL [S (\ _ S) @OUTS]]] [#unIData n]] error unit)) (case r W)])]'),
})
OP=r'[#unIData (case [#unConstrData @D] (\ _ #headList))]'
MM=r'[(\ J [J [J (\ ins T q [(\ W [@SITE1 @K1 @INS]) @WW])]]) @J]'
def f(**kw):
    m={**M,'OM':OM,'OP':OP,'SITE1':'(case [#tailList q] W)','WW':'[J @WB]','X':XX,
       'FIN':'(case [#subtractInteger @N1 [#unIData n]] error unit)',
       'JOP':'[#unIData [J @CL @D]]','LOOP':r'[@OM (\ z l (case l [J (\ a (case [#equalsData key a] (\ _ [z z]) @HIT))] @E))]','HIT':'(case V k)','E':'k',
       'WB':r'(\ key V _ k @LOOP)','K1':r'[J (\ n _ _ r _ [(\ S @BODY) (case r W)])]',**kw}
    s=m.get('MAIN',MM)
    for _ in range(14): s=re.sub(r'@(\w+)',lambda g:m[g[1]],s)
    return s
DT=r'[S (\ _ _ S) @OUTS]'
P.update({
 't0b':f(E=r'(case k (\ w (case [#equalsData w [#headList V]] error #headList)))',BODY='@FIN',N1='@JOP',D=DT),
 # u: the one-redeemer pick takes our value out of its list, at the end of the third walk
 'u0':f(E=r'(case k (\ w (case [#equalsData w (case V @CL)] error #headList)))',BODY='@FIN',N1='@OP',D=DT),
 'u1':f(E=r'(case k (\ w (case [#equalsData (case V @CL) w] error #headList)))',BODY='@FIN',N1='@OP',D=DT),
})
for h in ('h1','h2'):   # drop the unused outer let that mi() leaves
    t=P[h]; assert '[(\\ W [J [J' in t and t.count(') unit]')>=1, h
    i=t.rindex(') unit]'); t=t[:i]+t[i+7:]
    P[h]=t.replace('[(\\ W [J [J','[J [J',1)
RAW=dict(K1=r'(\ o _ r _ [(\ S @BODY) (case r W)])',FIN='(case [#subtractInteger @N1 [#unIData (case [#unConstrData o] (\\ _ #headList))]] error unit)')
UE=r'(case k (\ w (case [#equalsData w (case V @CL)] error #headList)))'
P.update({
 'u2':f(E=UE,BODY='@FIN',N1='@OP',D=DT,**RAW),   # the old datum opened without J
 'u4':f(E=UE,BODY='@FIN',N1='@OP',D=r'[(case r W) (\ _ _ (case r W)) @OUTS]',K1=r'[J (\ n _ _ r _ @BODY)]'),
 # the loop takes k, so the third walk needs no new start
 'u5':f(E=UE,BODY='@FIN',N1='@OP',D=DT,WB=r'(\ key V _ [@OM (\ z k l (case l [J (\ a (case [#equalsData key a] (\ _ [z z k]) (case V k)))] @E))])'),
 # k before the record, one skip for both leftovers
 'u6':f(E=UE,BODY='@FIN',N1='@OP',WW=r'(\ k [J (\ key V [@OM (\ z _ l (case l [J (\ a (case [#equalsData key a] [z z] (case V k)))] @E))])])',
        SITE1='(case [#tailList q] [W @K1])',MAIN=r'[(\ J [J [J (\ ins T q [(\ W [@SITE1 @INS]) @WW])]]) @J]',
        K1=r'[J (\ n _ _ r _ [(\ S @BODY) (\ k (case r [W k]))])]',D=DT),
})
P.update({
 # u7: the hit is handed the loop, so the second search has no name; its first k is (\ _ _ I), which leaves the loop, r and t as they lie
 'u7':f(E=UE,BODY='@FIN',N1='@OP',D=r'[(case r W) (\ _ _ L L) @OUTS]',K1=r'[J (\ n _ _ _ r _ @BODY)]',
        WB=r'(\ key V _ [@OM (\ z k l (case l [J (\ a [(case [#equalsData key a] (\ L _ [L k]) (case V k)) [z z]])] @E))])'),
 # u8: the search skips two arguments itself, so it is its own first k
 'u8':f(E=UE,BODY='@FIN',N1='@OP',SITE1='[W [#headList [#tailList q]] unit unit]',D='[S unit unit S @OUTS]',K1=r'[J (\ n _ _ r _ [(\ S @BODY) [W [#headList r]]])]',
        WB=r'(\ key V _ _ k @LOOP)'),
})
if __name__=='__main__':
    for n in sys.argv[1:] or P: open(n+'.src','w').write(P[n]+'\n')
