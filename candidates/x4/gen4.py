"""Cross product of orders on the H shape: prices everything, prints the best."""
import itertools, sys, os
sys.path.insert(0,'../../lab/r2'); sys.path.insert(0,'.')
from gen3 import *
import engine, gen, price
cfg=gen.load_config('round2'); aw,rf=price.contexts(cfg)
def build(disp,cred,rest,extra,flip,val,rng,own):
    v=VAL if val=='seq' else VAL
    pc='kt' if disp=='tag' else 'tag'; outs=OUTS; T='[search [#equalsData '+PAY(pc,v)+'] '+outs
    if disp=='tag':
        if cred!='kt': return None
        k='(case '+CRED+' (\\ kt '+T+']))'
    else: k={'drop':T+' (case '+CRED+' #dropList)]','case':'(case '+CRED+' (\\ kt (case kt '+T+'])))'}.get(cred)
    if k is None: return None
    eq='[#equalsData poster '+k+']' if not flip else '[#equalsData '+k+' poster]'
    if extra=='var': a='(\\ w extra (case '+eq+' (case rest error extra)))'
    elif extra=='null': a='(\\ w (case '+eq+' (case rest error #nullList)))'
    else: a='(\\ w extra (case '+eq+' (case extra error rest)))'
    st={'first':F3,'refetch':'[first [first [first [#headList [#dropList 6 txr]]]]]'}[rng]
    d='(case fields '+a+' (case '+LE%st+' tag))' if disp=='fields' else '(case tag (case fields '+a+') (case '+LE%st+' fields))'
    red='(case [#unConstrData red] (\\ tag fields '+d+'))'
    if rest=='named':
        g='(case [#dropList 6 txr] (\\ range g (case [#unMapData (case g '+S+')] (\\ _ rest (case '+red+' error unit)))))' if rng=='first' else '(case [#unMapData (case [#dropList 7 txr] '+S+')] (\\ _ rest (case '+red+' error unit)))'
    else:   # ending outermost
        g='(case (case [#dropList 6 txr] (\\ range g (case [#unMapData (case g '+S+')] (\\ _ rest '+red+')))) error unit)' if rng=='first' else '(case (case [#unMapData (case [#dropList 7 txr] '+S+')] (\\ _ rest '+red+')) error unit)'
    if own=='late': return None
    return let(P(g))
R=[]
for o in itertools.product(['tag','fields'],['kt','drop','case'],['named','outer'],['var','null','swap'],[0,1],['seq'],['first','refetch'],['early']):
    p=build(*o)
    if not p: continue
    f='tmp.src'; open(f,'w').write(p)
    q=engine.Program(f); s=engine.score(q,aw); r=engine.score(q,rf)
    R.append((s['award'] if s else 99999,s and s['bits'],s and round(s['steps'],1),bool(r),o,p))
R.sort(key=lambda x:x[0])
for x in R[:14]: print(x[:5])
print(len(R),'orders'); open('UNSAFE-H3.src','w').write(R[0][5] if R[0][4][0]=='fields' else [x for x in R if x[4][0]=='fields'][0][5])
