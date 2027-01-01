"""Every order of the same shop: exact bits with the padding, no run. Prints the smallest."""
import sys,itertools,tempfile,os; sys.path[:0]=["lab/r2","lab"]
import engine
Gs={'d8':'(case [#unMapData [#headList [#dropList 8 t]]] (\\ _ #chooseList))'}
opens={'kx':('(\\ k x (case (case [#unConstrData x] #dropList) k))',0)}
def progs():
    for g,where,cmpo,start,last,skip,eqf,ext in itertools.product(['t8','t6'],'vpo',['le','lt'],['let','case','self'],['b'],['tail','case'],['c','n'],['in','out']):
        G=f"(case [#unMapData [#headList [#dropList {8 if g=='t8' else 6} {'t' if g=='t8' else 'u'}]]] (\\ _ #chooseList))"
        val=f'(case val {G})' if where=='v' else '[#headList val]'; pr=f'(case rest {G})' if where=='p' else '[#headList rest]'
        look=f'[#lookupCoin $ $ [#unValueData {val}]]'; p=f'[#unIData {pr}]'; eq='[#equalsData addr seller]'
        ins='[#unListData outs]' if g=='t6' else ('[#unListData (case t (\\ _ #headList))]' if where!='o' else f'[#unListData (case [#tailList t] {G})]')
        if g=='t6' and where=='o': continue
        miss='(case r [s s])' if start!='self' else '[(case r s) s]'
        le= cmpo=='le'; test= f'[#lessThanEqualsInteger {p} {look}]' if le else f'[#lessThanInteger {look} {p}]'
        if eqf=='c': body=f"(case (case {eq} {'false' if le else 'true'} {test}) {miss+' unit' if le else 'unit '+miss})"
        else: body=f"(case {eq} {miss} (case {test} {miss+' unit' if le else 'unit '+miss}))"
        L=f'(\\ s [o (\\ addr val r {body})])' if start!='self' else f'[o (\\ addr val r s {body})]'
        st={'let':f'[(\\ s (case {ins} [s s])) {L}]','case':f'(case {ins} [(\\ s [s s]) {L}])','self':f'[(\\ s [(case {ins} s) s]) {L}]'}[start]
        three=f'[o [o [o (\\ seller rest _ _ _ {st})]]]'
        inner= f'(case [#tailList i] {three})' if skip=='tail' else f'(case i (\\ _ l (case l {three})))'
        if g=='t6':
            if ext=='out': continue
            inner=f'(case [#tailList t] (\\ outs u {inner}))'
        O=opens['kx'][0]
        yield (g,where,cmpo,start,skip,eqf,ext),(f'[(\\ o [o [o (\\ _ t i {inner})]]) {O}]' if ext=='in' else f'(\\ c [(\\ o [o [o (\\ _ t i {inner})] c]) {O}])')
if __name__=='__main__':
    out=[]
    for k,s in progs():
        f=f"candidates/c3/x-f4d10f/shop-new/tmp-{os.getpid()}.src"; open(f,'w').write(s+'\n')
        try: a=engine.Program(f)
        except Exception as e: print('bad',k,type(e).__name__,str(e)[:80]); continue
        open(f,'w').write(s.replace('$ $','nil nil')+'\n'); b=engine.Program(f); out.append((a.bits,a.bits-b.bits+42-24,k,s))
    os.unlink(f); out.sort(key=lambda x:x[0]); print(len(out),'programs')
    for x in out[:12]: print(x[0],'bits, first $ costs',x[1],x[2])
    m=sorted(out,key=lambda x:x[0]-x[1]); print('smallest without padding:'); 
    for x in m[:6]: print(x[0],x[1],x[2])
    for i,x in enumerate(out[:10]): open(f'candidates/c3/x-f4d10f/shop-new/q{i}.src','w').write(x[3]+'\n')
