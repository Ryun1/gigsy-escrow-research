"""gen2's shape with #headList bound once (one evaluation a use instead of two), over binding order, argument order and where the winner check sits"""
import itertools, sys; from pathlib import Path
R=Path(__file__).resolve().parents[3]; sys.path[:0]=[str(R/"lab/r2"),str(R/"lab"),str(Path(__file__).parent)]; sys.setrecursionlimit(100000)
import engine, gen, price, uplc
def close(x):
    st=[]
    for c in x:
        if c in "([": st.append(c)
        elif c in ")]": assert "(["[")]".index(c)]==st.pop(), "unbalanced"
    return x+"".join(")" if c=="(" else "]" for c in reversed(st))
OPEN=['(\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))','(\\ k x (case (case [#unConstrData x] (\\ _ fs fs)) k))']
SEARCH='(\\ test raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [test h] (case t [s s]) H))]))'
def prog(c):
    order,bind,op,neq,wrap,kt,ref,sec=c
    D=dict(H='#headList',open=OPEN[op],search=SEARCH)
    V='[open (\\ _ H) [search [open (\\ r res (case [#equalsData %s] false (constr 1 res)))] ins]]'%('r own' if ref==0 else 'own r')
    pay=lambda k:'[search [#equalsData [#constrData %s [#mkCons w [#mkCons %s [#unListData (data 82d87980d87a80)]]]]] (case txr (\\ _ H))]'%(k,V)
    C='(case [#unConstrData w] (\\ _ H))'
    key='[%s (case [#unConstrData %s] #dropList)]'%(pay('tag'),C) if kt==0 else '(case [#unConstrData %s] (\\ kt %s))'%(C,pay('kt'))
    eq='[#equalsData poster %s]'%key if neq==0 else '[#equalsData %s poster]'%key
    aw='(\\ w (case %s #chooseList))'%eq
    if wrap: aw='(\\ w [(case %s #chooseList)])'%eq if False else aw
    rt='tag' if kt==0 else 'fields'
    ch='[open [open [open (\\ s _ _ _ (case [#lessThanEqualsInteger [#unIData s] [#unIData [H dl]]] %s))]]]'%rt
    rf='(\\ _ %s)'%ch
    split='(case fields %s %s)'%(aw,rf) if kt==0 else '(case tag (case fields %s) %s)'%(aw,rf)
    body='(case [#unConstrData red] (\\ tag fields %s))'%split
    M='[#unMapData (case g [search [#equalsData poster]])]'
    X='[(case %s (\\ _ %s)) range]'%(M,body)
    main='[open [open (\\ ins txr cr (case cr (\\ red more (case more [open (\\ own opt _ (case opt [open [open (\\ poster dl _ _ (case [#dropList 6 txr] (\\ range g '
    if sec==0: main+='(case %s error unit'%X
    main=close(main)
    if bind==0:                                   # nested lets, in order
        return '(let (%s) %s)'%(' '.join('%s %s'%(n,D[n]) for n in order),main)
    if bind==1:                                   # H innermost argument group: [(\ H open ..) H OPEN]
        a,b,c3=order; 
        return '[(\\ %s %s [(\\ %s %s) %s]) %s %s]'%(a,b,c3,main,D[c3],D[a],D[b])
    a,b,c3=order; return '[(\\ %s %s %s %s) %s %s %s]'%(a,b,c3,main,D[a],D[b],D[c3])
def run(cs,d,cfg=gen.load_config("round2")):
    aw,rf=price.contexts(cfg); out=[]; d=Path(__file__).parent/d; d.mkdir(exist_ok=True)
    for i,c in enumerate(cs):
        try: src=prog(c); uplc.parse(src)
        except NameError: continue                # H not in scope where it's needed
        f=d/f"k{i}.src"; f.write_text(src+"\n"); p=engine.Program(str(f)); s=engine.score(p,aw); q=engine.score(p,rf)
        out.append((s and s["award"],s and s["bits"],s and round(s["steps"],1),q and q["award"],f.name,c))
    for o in sorted(out,key=lambda o:(o[0] or 1e9,o[1] or 0))[:10]: print(o)
    print(len(out),"priced")
if __name__=="__main__":
    run([c for c in itertools.product([o for o in itertools.permutations(("H","open","search")) if o.index("H")<o.index("search")],(0,1),(0,1),(0,1),(0,),(0,1),(0,1),(0,))],"k")
