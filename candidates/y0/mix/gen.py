"""variants of n4 (constant kept, no `first`) with the ending that eats the redeemers map; prints the cheapest"""
import itertools, sys; from pathlib import Path
R=Path(__file__).resolve().parents[3]; sys.path[:0]=[str(R/"lab/r2"),str(R/"lab")]; sys.setrecursionlimit(100000)
import engine, gen, price
H='(let (open (\\ k x (case [#unConstrData x] (\\ _ fs (case fs k)))) search (\\ test raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [test h] (case t [s s]) #headList))])))'
H2='(let (search (\\ test raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [test h] (case t [s s]) #headList))])) open (\\ k x (case [#unConstrData x] (\\ _ fs (case fs k)))))'
A=' [open [open (\\ ins txr cr (case cr (\\ red more (case more [open (\\ own opt _ (case opt [open [open (\\ poster dl _ _ (case [#dropList 6 txr] (\\ range g (case '
def close(x):
    st=[]
    for c in x:
        if c in "([": st.append(c)
        elif c in ")]": assert "(["[")]".index(c)]==st.pop(), "unbalanced"
    return x+"".join(")" if c=="(" else "]" for c in reversed(st))
K='[#unListData (data 82d87980d87a80)]'
FW=['(case [#unConstrData w] (\\ _ #headList))']
CMP='(case [#lessThanEqualsInteger [#unIData s] [#unIData [#headList dl]]] '
def M(sw): return '[#unMapData (case g [search %s])]'%'[#equalsData poster]'
def prog(h,own,neq,end,kt,refund,wrap):
    ref='[#equalsData r own]' if own==0 else '[#equalsData own r]'
    V='[open (\\ _ #headList) [search [open (\\ r res (case %s false (constr 1 res)))] ins]]'%ref
    pay=lambda c:'[search [#equalsData [#constrData %s [#mkCons w [#mkCons %s %s]]]] (case txr (\\ _ #headList))]'%(c,V,K)
    C=FW[0]
    if kt==0: key='[%s (case [#unConstrData %s] #dropList)]'%(pay('tag'),C)
    else: key='(case [#unConstrData %s] (\\ kt %s))'%(C,pay('kt'))
    eq='[#equalsData poster %s]'%key if neq==0 else '[#equalsData %s poster]'%key
    aw=['(case %s (case extra error #tailList))'%eq,'(case extra error (case %s #tailList))'%eq,'(case (case extra error %s) #tailList)'%eq][end]
    rt='tag' if kt==0 else 'fields'
    rf=['[[open [open [open (\\ s _ _ _ %s(\\ _ %s)))]]] range]'%(CMP,rt),'(\\ _ [[open [open [open (\\ s _ _ _ %s%s))]]] range])'%(CMP,rt)][refund]
    aw='(\\ w extra %s)'%aw
    if kt==0: body='(case [#unConstrData red] (\\ tag fields (case fields %s %s)))'%(aw,rf)
    else: body='(case [#unConstrData red] (\\ tag fields (case tag (case fields %s) %s)))'%(aw,rf)
    return close(h+A+'[%s %s]'%(body,M(0))+' error unit')
def main():
    cfg=gen.load_config("round2"); aw,rf=price.contexts(cfg); out=[]; d=Path(__file__).parent/"g"; d.mkdir(exist_ok=True)
    for i,c in enumerate(itertools.product((H,H2),(0,1),(0,1),(0,1,2),(0,1),(0,1),(0,))):
        f=d/f"v{i}.src"; f.write_text(prog(*c)+"\n"); p=engine.Program(str(f)); s=engine.score(p,aw); q=engine.score(p,rf)
        out.append((s and s["award"],s and s["bits"],s and round(s["steps"],1),bool(q),f.name,(c[0] is H2,)+c[1:]))
    for o in sorted(out,key=lambda o:(o[0] or 1e9,o[1] or 0))[:12]: print(o)
main()
