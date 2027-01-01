"""mk.py: writes the built programs (macros below). Prices: tools-b87ff1/check.sh counter FILE; outputs test: outs.py FILE.."""
import re
from pathlib import Path
M=dict(
 J=r'(\ k x (case [#unConstrData x] (\ _ f (case f k))))',
 MAP='[#unMapData [#headList [#dropList 8 T]]]', PICK=r'(case @MAP (\ _ #chooseList))',
 INS='[#unListData ins]', OUTS=r'[#unListData (case T (\ _ #headList))]',
 OM=r'(\ z [z z])', EQ='[#equalsData key a]',
 OPEN=r'(case [#unConstrData @D] (\ _ #headList))', DIFF=r'[#subtractInteger [#unIData @OPEN] [#unIData n]]',
 END=r'(case k (\ w (case [#equalsData w (case V @PICK)] error #headList)))',
 LOOP=r'[@OM (\ z l (case l [J (\ a (case @EQ (\ _ [z z]) (case V k)))] @END))]',
 W=r'[J (\ key V _ k @LOOP)]', START=r'[(case [#tailList q] W) @KIN @INS]',
 KIN=r'[J (\ n _ _ r _ @B)]', B=r'[(\ S (case @DIFF error unit)) (case r W)]', D=r'[S (\ _ _ S) @OUTS]',
 VAL=r'(case R (\ w (case [#equalsData w v] error #headList)))')
def ex(**kw):
    m={**M,**kw}; s=r'[(\ J [J [J (\ ins T q [(\ W @START) @W])]]) @J]'
    for _ in range(16): s=re.sub(r'@(\w+)',lambda g:m[g[1]],s)
    return s
RET=dict(END='k',START=r'(case [(case [#tailList q] W) @KIN @INS] error unit)',D=None)
P={
 'u0':ex(),
 # e7746 and its two bits: the search written twice, no name
 'e7746':ex(**{**RET,'B':r'[(\ S [S (\ v _ R (case @MAP (\ _ (case @DIFF error S)))) @OUTS]) (case r W)]','D':'@VAL'}),
 'e-twice':ex(**{**RET,'B':r'[(case r W) (\ v _ R (case @MAP (\ _ (case @DIFF error (case r W))))) @OUTS]','D':'@VAL'}),
 # the loop's own self-argument is what a hit hands over: [k z]; first k is the starter (\ z .. [z z])
 'starter-is-k':ex(W=r'[J (\ key V _ [@OM (\ z k l (case l [J (\ a (case @EQ (\ _ [z z k]) (case V [k z])))] @END))])]',
     KIN=r'[J (\ n _ _ r _ @B)]'.replace(r'[J (\ n',r'(\ _ [J (\ n').replace('@B)]','@B)])'),B='(case @DIFF error unit)',D=r'[(case r W) (\ z _ _ [z z]) @OUTS]'),
 # the search skips two arguments, a case on any list supplies them: S is its own first k
 'skips-by-case':ex(W=r'[J (\ key V _ _ _ k @LOOP)]',START=r'[(case q (case [#tailList q] W)) @KIN @INS]',D='[(case r S) S @OUTS]'),
 # the answer isn't unit: the rest of the inputs is the pick's second argument
 'inputs-rest-is-refusal':ex(END=r'(case k (\ w (case [#equalsData w [#headList V]] error #headList)))',KIN=r'[J (\ n _ _ r @B)]',B=r'[(\ S (case @DIFF error [@PICK unit])) (case r W)]'),
 # after the hit the third walk starts from what the hit left lying: address, fields, rest. F takes k first
 'found-is-key':ex(START=r'[J [W @KIN] (case q (\ _ #headList)) @INS]',W=r'(\ k key V [@OM (\ z l (case l [J (\ a (case @EQ (\ _ [z z]) [(case V k) a]))] @END))])',
     END=r'(case [#equalsData k (case V @PICK)] error (case V (\ _ #headList)))',KIN=r'[J (\ n _ _ _ r _ @B)]',B='(case @DIFF error unit)',D=r'[J [W (\ v _ [W v])] [#headList r] @OUTS]'),
 # the search is its own k: a hit hands key and fields back to it
 'search-is-k':ex(START=r'[J W (case q (\ _ #headList)) @KIN @INS]',W=r'(\ key V k [@OM (\ z l (case l [J (\ a (case @EQ (\ _ [z z]) [k key V]))] @END))])',
     KIN=r'(\ _ V (case V [J (\ n _ _ r _ @B)]))',B='(case @DIFF error unit)',D=r'[J W [#headList r] W @OUTS]'),
}
for n,s in P.items():
    assert s.count('(')==s.count(')') and s.count('[')==s.count(']'),n
    (Path(__file__).parent/f'{n}.src').write_text(s+'\n')
