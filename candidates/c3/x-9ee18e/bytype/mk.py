"""mk.py  writes every design as NAME.src (macros below)"""
import re
def ex(s,m):
    for _ in range(12): s=re.sub(r'@(\w+)',lambda g:m[g[1]],s)
    return ' '.join(s.split())+'\n'
P={}
# ---------------- two-of-three
T=dict(
 S=r'[#unListData [#headList (case [#unConstrData tx] (\ _ [#dropList 8]))]]',
 K=r'[#unListData (case [#unConstrData [#headList (case [#unConstrData (case r (\ _ #headList))] #dropList)]] (\ _ #headList))]',
 EQ='[#equalsData y k]', KNOT=r'(\ q (case @K [q q]))')
def two(b,**kw): return ex(r'(\ c (case (case [#unConstrData c] #dropList) (\ tx r '+b+')))',{**T,**kw})
# t-stack: the opened walk waits on the stack, so p has no name; a hit takes one copy, the second hit finds none left for the next step
P['t-stack']=two(r'[(\ w [(\ _ unit) [(case @S w) w w]]) [@KNOT (\ h k n y (case @EQ [(case n [h h] (\ _ m w [(case m w) w])) y] (\ m w (case m w unit))))]]')
# t-arity: a hit wants one argument more than is there the second time; a function is as good as a list for the wrapper
P['t-arity']=two(r'[(\ w [(\ _ unit) [(case @S w) w unit]]) [@KNOT (\ h k n y (case @EQ [(case n [h h] (\ _ m w [(case m w) w])) y] (\ m w _ [(case m w) w])))]]')
# t-list-state, t-list-state-w: what a hit does waits below the search: a list that runs out, or a function
P['t-list-state']=two(r'[(\ p [(\ w [(case @S w) [#tailList r]]) [p (\ h k n y (case @EQ [(case n [h h] (\ _ m (case m [p h]))) y] (\ m t (case t (\ _ [(case m [p h])]) unit))))]]) @KNOT]')
P['t-list-state-w']=two(r'[(\ p [(\ w [(case @S w) (\ m [(case m w) (\ _ unit)])]) [p (\ h k n y (case @EQ [(case n [h h] (\ _ m (case m [p h]))) y] (\ m t [t m])))]]) @KNOT]')
# t-half: the signer travels as a half-applied comparison
P['t-half']=two(r'[(\ p [(\ w [(\ _ unit) (case (case @S w) w)]) (\ y [[p (\ h k n e (case [e k] [(case n [h h] (\ _ m (case m (\ y [p h [#equalsData y]])))) e] (\ m m)))] [#equalsData y]])]) @KNOT]')
P['t-half-once']=two(r'[(\ p [(\ o [(\ w [(\ _ unit) (case (case @S w) w)]) (\ y [o [#equalsData y]])]) [p (\ h k n e (case [e k] [(case n [h h] (\ _ m (case m (\ y [p h [#equalsData y]])))) e] (\ m m)))]]) @KNOT]')
# t-data: a hit gives Data (#listData, 11 bits), the step that opens the next list is shared with the first
P['t-data']=two(r'[(\ p [(\ g [(\ _ unit) [g [g @SD]]]) [(\ w d (case [#unListData d] w)) [p (\ h k n y (case @EQ [(case n [h h] (\ _ m (case m [p h]))) y] #listData))]]]) @KNOT]',SD=r'[#headList (case [#unConstrData tx] (\ _ [#dropList 8]))]')
# ---------------- counter
C=dict(
 J=r'(\ k x (case [#unConstrData x] (\ _ f (case f k))))', RT='[#headList [#dropList 8 T]]',
 PICK=r'(case [#unMapData @RT] (\ _ #chooseList))', INS='[#unListData ins]', OUTS=r'[#unListData (case T (\ _ #headList))]',
 OM=r'(\ z [z z])', HD=r'(\ _ #headList)')
def cnt(b,**kw): return ex(r'[(\ J '+b+') @J]',{**C,**kw})
MAIN=r'[(case [#tailList q] W) [J (\ n _ _ r _ [(\ S (case [#subtractInteger [#unIData (case [#unConstrData [S (\ _ _ S) @OUTS]] @HD)] [#unIData n]] error unit)) (case r W)])] @INS]'
LOOP=r'[@OM (\ z l (case l [J (\ a (case [#equalsData key a] (\ _ [z z]) (case V k)))] @END))]'
P['c-u0']=cnt(r'[J [J (\ ins T q [(\ W '+MAIN+r') [J (\ key V _ k '+LOOP+')]])]]',END=r'(case k (\ w (case [#equalsData w (case V @PICK)] error #headList)))')
# c-gate: the value test has no error branch, it picks the redeemers field or a list, which #unMapData refuses
P['c-gate']=cnt(r'[J [J (\ ins T q [(\ W '+MAIN+r') [J (\ key V _ k '+LOOP+')]])]]',
  END=r'(case k (\ w R (case R @PICK)))',RT=r'(case [#dropList 8 T] [#ifThenElse [#equalsData w [#headList V]]])')
# c-gate-t1: the same with our value named by W
P['c-gate-t1']=cnt(r'''[(\ W [J [J (\ ins T q [(case [#tailList q] W) [J (\ n _ r _ [(\ S (case [#subtractInteger [#unIData (case [#unConstrData [S (\ _ S) @OUTS]] @HD)] [#unIData n]] error unit)) (case r W)])] @INS])]])
  (\ T [J (\ key V _ (case V (\ v _ (\ k [@OM (\ z l (case l [J (\ a (case [#equalsData key a] (\ _ [z z]) [k v]))] (case k (\ w R (case R @PICK)))))]))))])]'''.replace('(case [#tailList q] W)','(case [#tailList q] [W T])').replace('(case r W)','(case r [W T])'),
  RT=r'(case [#dropList 8 T] [#ifThenElse [#equalsData w v]])')
# c-own: the walker is its own handler: a hit gives k the old fields, the found output's fields come from the stack
P['c-own']=cnt(r'''[J [J (\ ins T q [(\ G [J (\ ref [G ref (\ V r _ (case V [J (\ n _ _ (case [#subtractInteger [#unIData (case [#unConstrData [J (\ ad [@OM [G ad]]) [#headList r] @OUTS]] @HD)] [#unIData n]] error unit))]))]) (case q @HD) @INS])
  (\ key k V [@OM (\ z l (case l [J (\ a (case [#equalsData key a] (\ _ [z z]) [k V]))] (case V (\ w (case [#equalsData w (case k @PICK)] error #headList)))))])])]]''')
P['c-own-m']=cnt(r'''[(\ M [J [J (\ ins T q [(\ G [J (\ ref [G ref (\ V r _ (case V [J (\ n _ _ (case [#subtractInteger [#unIData (case [#unConstrData [J (\ ad [M [G ad]]) [#headList r] @OUTS]] @HD)] [#unIData n]] error unit))]))]) (case q @HD) @INS])
  (\ key k V [M (\ z l (case l [J (\ a (case [#equalsData key a] (\ _ [z z]) [k V]))] (case V (\ w (case [#equalsData w (case k @PICK)] error #headList)))))])])]]) @OM]''')
# c-drop: the difference is a drop count: of [redeemer, info] exactly the last must be left, and the third walk's k is that rest
P['c-drop']=cnt(r'''[J [J (\ ins T q [(\ W [(case [#tailList q] W) [J (\ n _ _ r _ [(\ S (case [#dropList [#subtractInteger [#unIData (case [#unConstrData [S (\ _ _ S) @OUTS]] @HD)] [#unIData n]] q] (\ _ e (case e error unit)))) (case r W)])] @INS]) [J (\ key V _ k '''+LOOP+''')]])]]''',END=r'(case k (\ w (case [#equalsData w (case V @PICK)] error #headList)))')
if __name__=='__main__':
    for n,s in P.items(): open(n+'.src','w').write(s)
