r"""W pieces x our layouts: loop (shared test loop | keyed loop + inputs in place | inputs in place), opener (any tag | drops tag-many), two = \k [open [open k]],
tail (constant | nil and the bound's closure), key (credential dropped by its tag | kt as constructor), \_ headList named or not"""
import itertools, sys; from pathlib import Path
R=Path(__file__).resolve().parents[3]; sys.path[:0]=[str(R/"lab/r2"),str(R/"lab")]; sys.setrecursionlimit(100000)
import engine, gen, price
def close(x):
    st=[]
    for c in x:
        if c in "([": st.append(c)
        elif c in ")]": assert "(["[")]".index(c)]==st.pop(), "unbalanced"
    return x+"".join(")" if c=="(" else "]" for c in reversed(st))
def prog(loop,drop,two,tail,key,neq):
    T=(lambda k:"[two %s]"%k) if two else (lambda k:"[open [open %s]]"%k)
    lets=['open (\\ k x (case (case [#unConstrData x] #dropList) k))' if drop else 'open (\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))']
    if two: lets.append('two (\\ k [open [open k]])')
    miss='(case t [s s])'
    if loop==1: lets.append('search (\\ key raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [#equalsData key h] %s #headList))]))'%miss)
    else: lets.append('search (\\ test raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [test h] %s #headList))]))'%miss)
    S=(lambda x:"[search %s]"%x) if loop==1 else (lambda x:"[search [#equalsData %s]]"%x)
    if loop==0: val='[open (\\ _ #headList) [search [open (\\ r res (case [#equalsData r own] false (constr 1 res)))] ins]]'
    else: val='(case [#unListData ins] [(\\ p [p p]) (\\ s h t [open (\\ r res (case [#equalsData r own] %s [open (\\ _ #headList) [#headList res]])) h])])'%miss
    K='[#unListData (data 82d87980d87a80)]' if tail==0 else '[#mkCons [#constrData tag nil] closed]'
    C='(case [#unConstrData w] (\\ _ #headList))'
    pay=lambda c:'[%s (case txr (\\ _ #headList))]'%S('[#constrData %s [#mkCons w [#mkCons %s %s]]]'%(c,val,K))
    k='[%s (case [#unConstrData %s] #dropList)]'%(pay('tag'),C) if key==0 else '(case [#unConstrData %s] (\\ kt %s))'%(C,pay('kt'))
    eq='[#equalsData %s poster]'%k if neq else '[#equalsData poster %s]'%k
    aw='(\\ w (case %s #chooseList))'%eq
    # with kt as constructor and the constant, the redeemer's tag needs its own proof: case tag
    split=key==1 and tail==0; rt='fields' if split else 'tag'
    dlv='[#unIData [#headList dl]]'; le=lambda s:'(case [#lessThanEqualsInteger [#unIData %s] %s] %s)'%(s,dlv,rt)
    if tail==0:
        if drop: rf='(\\ _ %s)'%T('(\\ bnd _ _ %s)'%le('(case [#unConstrData bnd] (\\ _ #headList))'))
        else: rf='(\\ _ %s)'%T('[open (\\ s _ _ _ %s)]'%le('s')) if two else '(\\ _ [open [open [open (\\ s _ _ _ %s)]]])'%le('s')
    else: rf='(\\ _ [open (\\ s _ %s)])'%le('s') if not drop else '(\\ _ bnd %s)'%le('(case [#unConstrData bnd] (\\ _ #headList))')
    disp='(case tag (case fields %s) %s)'%(aw,rf) if split else '(case fields %s %s)'%(aw,rf)
    wait='range' if tail==0 else 'bnd'
    B='[(case [#unMapData (case g %s)] (\\ _ (case [#unConstrData red] (\\ tag fields %s)))) %s]'%(S('poster'),disp,wait)
    if tail==0: body='(case [#dropList 6 txr] (\\ range g (case %s error unit)))'%B
    else: body='(case [#dropList 6 txr] %s)'%T('(\\ bnd closed _ g (case %s error unit))'%B)
    if drop: main=T('(\\ ins txr cr (case cr (\\ red more (case [#unConstrData [#headList more]] (\\ _ pf (case pf (\\ own opt (case opt [open (\\ d nil _ (case [#unConstrData d] (\\ _ df (case df (\\ poster dl %s))))])))))))))'%body)
    else: main=T('(\\ ins txr cr (case cr (\\ red more (case more [open (\\ own opt _ (case opt %s))]))))'%T('(\\ poster dl nil _ %s)'%body))
    return '(let (%s) %s)'%(' '.join(lets),main)
if __name__=="__main__":
    cfg=gen.load_config("round2"); aw,rf=price.contexts(cfg); d=Path(__file__).parent/"w"; d.mkdir(exist_ok=True); out=[]; bad=0
    for c in itertools.product((0,1,2),(0,1),(0,1),(0,1),(0,1),(0,1)):
        f=d/("w"+"".join(map(str,c))+".src")
        try: f.write_text(prog(*c)+"\n"); p=engine.Program(str(f)); s=engine.score(p,aw); q=engine.score(p,rf)
        except Exception as e: bad+=1; bad<4 and print(f.name,type(e).__name__,str(e)[:100]); continue
        if not s or not q: bad+=1; continue
        rt=s["award"]-44*((s["bits"]+7)//8); out.append((s["award"],s["bits"],round(s["steps"],1),q["award"],round(rt),f.name))
    out.sort(); print(len(out),"priced",bad,"failed; name = loop drop two tail key order"); [print(o) for o in out[:16]]; print("fewest steps",min(out,key=lambda o:o[4])); print("fewest bits",min(out,key=lambda o:o[1]))
