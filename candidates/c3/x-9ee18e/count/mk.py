"""mk.py  writes every design as NAME.src (macros below)"""
import re
M=dict(
 J=r'(\ k x (case [#unConstrData x] (\ _ f (case f k))))',
 RED='[#unMapData [#headList [#dropList 8 T]]]',
 PICK=r'(case @RED (\ _ #chooseList))',
 INS='[#unListData ins]', OUTS=r'[#unListData (case T (\ _ #headList))]',
 OM=r'(\ z [z z])', EQ='[#equalsData key a]',
 DIFF='[#subtractInteger [#unIData m] [#unIData n]]',
 # n fetched from info at the very end, by what is still in scope
 NT=r'[J (\ _ D (case D [J (\ n _ _ (case @DIFF error unit))])) (case q (\ _ #headList))]',
)
def ex(s,**kw):
    m={**M,**kw}
    for _ in range(12): s=re.sub(r'@(\w+)',lambda g:m[g[1]],s)
    return s
def prog(main,W,**kw): return ex(r'[(\ J [J [J (\ ins T q [(\ W '+main+') '+W+r'])]]) @J]',**kw)
P={}
# a1: the end of the list owns every fact; handlers carry nothing, the output search is its own handler
P['a1-end-owns-all']=prog(r'[(case [#tailList q] W) (\ r _ [(\ S [S S @OUTS]) (case r W)]) @INS]',
 r'[J (\ key V _ k [@OM (\ z l (case l [J (\ a (case @EQ (\ _ [z z]) k))] @END))])]',
 END=r'(case k (\ w (case [#equalsData w (case V @PICK)] error (\ R (case R [J (\ m _ _ @NT)])))))')
# a2: a join. Outer walk over the outputs; each one is looked up in the one-element list [our output]; the answer is the walk's state
S0=r'(\ v D R _ (case [#equalsData v (case R @PICK)] error (case D [J (\ m _ _ (case @DIFF error unit))])))'
P['a2-join']=prog(r'[(case [#tailList q] W) [J (\ n _ _ r _ [@OM (\ z s l (case l (\ o [z z [W o o s r]]) s)) '+S0+r' @OUTS])] @INS]',
 r'[J (\ key V _ k [@OM (\ z l (case l [J (\ a (case @EQ (\ _ [z z]) (case V k)))] k))])]')
# a3: a filter that collects, then a one-element check
P['a3-filter']=prog(r'''(case [(case [#tailList q] W) @INS] [J (\ _ r _ (case [(case r W) @OUTS] (\ o t (case t error
   [J (\ _ R (case r [J (\ _ V _ (case R (\ w (case [#equalsData w (case V @PICK)] error (\ D (case D [J (\ m _ _ @NT)]))))))])) o]))))])''',
 r'[J (\ key _ _ [@OM (\ z l (case l (\ x r [J (\ a _ (case @EQ (\ y y) [#mkCons x])) x [z z r]]) l))])]')
# a4: our reference from the only redeemer's purpose; the rest of the redeemers map is the walk's first state and has to be empty at every hit
P['a4-map-is-state']=prog(r'[(case @RED (\ p (case p [W W]))) @INS]',
 r'''(\ g [J (\ key V _ [@OM (\ z k l (case l [J (\ a (case @EQ (\ _ [z z k]) (case k error (case V (\ _ _ [z z]) (\ R _ [(case R [g g]) k @OUTS])))))] @END))])])''',
 END=r'(case k (\ w (case [#equalsData w [#headList V]] error (\ R (case R [J (\ m _ _ @NT)])))))')
# a5: the difference picks which field of our own output the new value is compared with: only 1 gives the value
P['a5-diff-picks-field']=prog(r'''[(case [#tailList q] W) [J (\ n _ _ r _ (case [(case r W) (\ _ _ (case r W)) @OUTS]
   (\ w D (case D [J (\ m _ _ (case [#equalsData w (case [#dropList @DIFF (case [#unConstrData [#headList r]] #dropList)] @PICK)] error unit))]))))] @INS]''',
 r'[J (\ key V _ k [@OM (\ z l (case l [J (\ a (case @EQ (\ _ [z z]) (case V k)))] k))])]')
# a6: inputs last. The outer walk is over the outputs and carries what a hit has to do; each output fetches our input again and compares addresses
P['UNSAFE-a6-inputs-last']=ex(r'''[(\ J [J [J (\ ins T q (case [#tailList q] [J (\ key V _ (case V [J (\ n _ _
  [@OM (\ z s l (case l [J (\ a D [z z [@OM (\ y l (case l [J (\ b (case [#equalsData key b] (\ _ [y y])
       (\ R _ (case R [J (\ c X _ (case [#equalsData a c] s [s D X]))]))))])) @INS]])] s))
   (\ D X (case D (\ v R (case [#equalsData v (case X @PICK)] error (case R [J (\ m _ _ (case @DIFF error unit))])))))
   @OUTS])]))]))]]) @J]''')
# a7: a4 with info as the key record, so n comes along; the redeemers' tail is still the first state
P['a7-one-loop-map-state']=prog(r'[(case [#tailList q] [W W]) [#tailList @RED] @INS]',
 r'''(\ g [J (\ key V _ [@OM (\ z k l (case l [J (\ a (case @EQ (\ _ [z z k]) (case k error (case V (\ v t (case t (\ _ _ [z z])
    [J (\ n _ R _ (case [#subtractInteger [#unIData (case [#unConstrData [(case R [g g]) k @OUTS]] (\ _ #headList))] [#unIData n]] error unit)) v]))))))] @END))])])''',
 END=r'(case k (\ w (case [#equalsData w [#headList V]] error #headList)))')

# probes: the counter without its one-redeemer check, to see what that check may cost
VAL=r'(case R (\ w (case [#equalsData w v] error #headList)))'
Wt=lambda end:r'[J (\ key V _ k [@OM (\ z l (case l [J (\ a (case @EQ (\ _ [z z]) (case V k)))] '+end+'))])]'
P['UNSAFE-p1-no-redeemer-check']=prog(r'[(case [#tailList q] W) [J (\ n _ _ r _ [(\ S (case [S (\ v _ R [S [#subtractInteger [#unIData (case [#unConstrData '+VAL+r'] (\ _ #headList))] [#unIData n]]]) @OUTS] error unit)) (case r W)])] @INS]',Wt('k'))
# p2: the opener's own leftover [] is the third walk's state, for nothing
P['UNSAFE-p2-free-nil-no-redeemer-check']=prog(r'[(case [#tailList q] W) [J (\ n _ _ r _ [(\ S [S (\ v _ R [J (\ m (case @DIFF error S)) '+VAL+r']) @OUTS]) (case r W)])] @INS]',Wt('(case k error unit)'))
# a8: p2 with the redeemers' tail walked too: the check is an ordinary pick on the value found
P['a8-free-nil']=prog(r'[(case [#tailList q] W) [J (\ n _ _ r _ [(\ S [S (\ v _ R (case R (\ w (case [#equalsData w v] error (\ D [J (\ m (case @DIFF error S)) (case D @PICK)]))))) @OUTS]) (case r W)])] @INS]',Wt('(case k error unit)'))
if __name__=='__main__':
    for n,s in P.items(): open(n+'.src','w').write(' '.join(s.split())+'\n')
