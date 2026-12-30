"""Z3's nested search (payment inside the lock's test) with c10's ending: hit is the identity, the inner hit returns nil (always []), which counts as found; the outer hit returns the tag"""
import itertools, sys; from pathlib import Path
R=Path(__file__).resolve().parents[3]; sys.path[:0]=[str(R/"lab/r2"),str(R/"lab"),str(Path(__file__).parent)]; sys.setrecursionlimit(100000)
import engine, gen, price, uplc
def close(x):
    st=[]
    for c in x:
        if c in "([": st.append(c)
        elif c in ")]": assert "(["[")]".index(c)]==st.pop(), "unbalanced"
    return x+"".join(")" if c=="(" else "]" for c in reversed(st))
K='[#unListData (data 82d87980d87a80)]'
def prog(hit,win,sink):
    H='#headList' if hit else '(\\ r r)'
    search='(\\ test raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [test h] (case t [s s]) %s))]))'%H
    outs='(case txr (\\ _ #headList))'
    pay='[search [#equalsData [#constrData tag [#mkCons %s [#mkCons [open (\\ _ #headList) [#headList res]] %s]]]] %s]'%('w',K,outs)
    inner='[%s nil]'%pay if not hit else '(case %s (\\ _ nil))'%('[%s [#unListData red]]'%pay)
    T='[open (\\ r res (case [#equalsData r own] false %s))]'%inner
    lock='[search %s ins]'%T
    cred='(case [#unConstrData (case [#unConstrData w] (\\ _ #headList))] #dropList)'
    eq='[#equalsData [#headList %s] poster]'%cred
    if sink==0: aw='(\\ w (case %s (case [%s tag] #chooseList)))'%(eq,lock)
    else: aw='(\\ w (case %s [%s #chooseList]))'%(eq,lock)          # identity hands on the bare builtin
    rf='(\\ _ [open [open [open (\\ s _ _ _ (case [#lessThanEqualsInteger [#unIData s] [#unIData [#headList dl]]] tag))]]])'
    body='(case [#unConstrData red] (\\ tag fields (case fields %s %s)))'%(aw,rf)
    M='(case (case g [search [#equalsData poster]]) (\\ reds _ (case [#unMapData reds] (\\ _ %s))))'%body if win==0 else '(case [#unMapData [#headList (case g [search [#equalsData poster]])]] (\\ _ %s))'%body
    main='[open [open (\\ ins txr cr (case cr (\\ red more (case more [open (\\ own opt _ (case opt [open [open (\\ poster dl nil _ (case [#dropList 6 txr] (\\ range g (case [%s range] error unit'%M
    return '(let (open (\\ k x (case [#unConstrData x] (\\ _ fs (case fs k)))) search %s) %s)'%(search,close(main))
cfg=gen.load_config("round2"); aw,rf=price.contexts(cfg); d=Path(__file__).parent/"n"; d.mkdir(exist_ok=True)
for win,sink in itertools.product((0,1),(0,1)):
    f=d/f"n{win}{sink}.src"; f.write_text(prog(0,win,sink)+"\n"); p=engine.Program(str(f)); s=engine.score(p,aw); q=engine.score(p,rf)
    print(f.name, s and {k:s[k] for k in ("award","bits","steps")}, q and q["award"])
