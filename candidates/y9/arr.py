import sys, itertools; sys.path.insert(0,'lab'); sys.path.insert(0,'lab/r2')
import uplc, engine, gen, math
cfg=gen.load_config('round2'); aw=[t.runs() for t in gen.priced_all(cfg,cfg.PRICED)]
RT='(case rt error %s)'; RD='(case [#tailList [#unMapData [#headList r2]]] error %s)'
def build(line,rt,rd,seq,sf,swap):
    g_=' _' if line=='c' else ''
    D='[#headList [#tailList t]]'
    for x,p in ((RT,rt),(RD,rd)):
        if p==0: D=x%D
    tag='tg' if line=='c' else 'zt'
    outs='[g [#equalsData [#constrData %s [#mkCons w [#mkCons [#headList v] [#unListData (data 82d87980d87a80)]]]]] %s]'%(tag,D)
    for x,p in ((RT,rt),(RD,rd)):
        if p==2: outs=x%outs
    pin='[H (\\ rf o%s (case [#equalsData rf ref] false (case o [H (\\ _ v _%s %s)])))]'%(g_,g_,outs)
    I='ins'
    for x,p in ((RT,rt),(RD,rd)):
        if p==3: I=x%I
    ins='[g %s %s]'%(pin,I)
    neq='[#equalsData creator h]' if not swap else '[#equalsData h creator]'
    if seq: A='[(\\ _ %s) %s]'%(neq,ins)
    else: A='(case %s %s)'%(neq,ins)
    for x,p in ((RT,rt),(RD,rd)):
        if p==1: A=x%A
    dl='[#unIData [#headList d2]]'; h='[#unIData h]'
    R='[#lessThanEqualsInteger %s %s]'%(h,dl) if seq else '[#lessThanInteger %s %s]'%(dl,h)
    disp='(case f (\\ w _ %s) %s)'%(A,R)
    sel='(case tg red val)'
    if line=='b': J='[H [H (\\ z _ rt (case [#unConstrData z] (\\ zt k (case k (\\ h _ %s)))))] %s]'%(disp,sel)
    else: J='[H [H [H (\\ h _ g _ _ rt _ %s)]] %s]'%(disp,sel)
    M='(case [#unConstrData red] (\\ tg f %s))'%J
    S='[g [#equalsData creator] sigs]'; e='' if seq else 'error '
    B={0:'(case %s %s[(\\ _ unit) %s])'%(M,e,S),1:'[(\\ _ (case %s %sunit)) %s]'%(M,e,S),2:'[(\\ _ unit) [g [#equalsData creator] (case %s %ssigs)]]'%(M,e),3:'[(\\ _ unit) [g (case %s %s[#equalsData creator]) sigs]]'%(M,e)}[sf]
    G='(case [#unListData d] [(\\ s [s s]) (\\ s x xs (case [p x] (case xs [s s]) true))])'
    if line=='b':
        return '''[(\\ H [(\\ g [H [H (\\ ins t c2 (case c2 (\\ red c3 (case c3 [H (\\ ref i2 (case i2 [H [H (\\ creator d2 _ _ _ (case [#dropList 6 t] (\\ val r (case r (\\ sigs r2 %s)))))]]))]))))]]) (\\ p d %s)]) (\\ k d (case [#unConstrData d] (\\ t f (case f k))))]'''%(B,G)
    return '''[(\\ H [H [H (\\ ins t g c2 _ (case c2 (\\ red c3 (case c3 [H (\\ ref i2 _ (case i2 [H [H (\\ creator d2 _ _ _ _ _ (case [#dropList 6 t] (\\ val r (case r (\\ sigs r2 %s)))))]]))]))))]]) (\\ k d (case [#unConstrData d] (\\ t f [(case f k) (\\ p d (case t %s))])))]'''%(B,G)
if __name__=='__main__':
    for line in 'bc':
        res=[]
        for a in itertools.product((0,1,2,3),(0,1,2,3),(0,1),(0,1,2,3),(0,)):
            s=build(line,*a); open('candidates/y9/tmp.src','w').write(s); p=engine.Program('candidates/y9/tmp.src'); r=engine.score(p,aw)
            res.append((r['award'] if r else 99999,p.bits,a))
        res.sort(); print(line,res[:6], min(x[1] for x in res)); open('candidates/y9/%sbest.src'%line,'w').write(build(line,*res[0][2]))
