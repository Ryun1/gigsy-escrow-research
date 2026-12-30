"""constant kept; the validity range waits as the last argument: the refund's openers eat it, and the award's chooseList uses it as the value nothing accepts"""
import itertools, sys; from pathlib import Path
R=Path(__file__).resolve().parents[3]; sys.path[:0]=[str(R/"lab/r2"),str(R/"lab")]; sys.setrecursionlimit(100000)
sys.argv=sys.argv[:1]
import engine, gen, price
src=(Path(__file__).parent/"gen.py").read_text().replace("\nmain()\n","\n"); exec(src)
def prog2(h,own,neq,neqpos,kt,rot):
    ref='[#equalsData r own]' if own==0 else '[#equalsData own r]'
    V='[open (\\ _ #headList) [search [open (\\ r res (case %s false (constr 1 res)))] ins]]'%ref
    pay=lambda c:'[search [#equalsData [#constrData %s [#mkCons w [#mkCons %s %s]]]] (case txr (\\ _ #headList))]'%(c,V,K)
    C=FW[0]
    key='[%s (case [#unConstrData %s] #dropList)]'%(pay('tag'),C) if kt==0 else '(case [#unConstrData %s] (\\ kt %s))'%(C,pay('kt'))
    eq='[#equalsData poster %s]'%key if neq==0 else '[#equalsData %s poster]'%key
    aw='(\\ w (case %s #chooseList))'%eq
    ch='[open [open [open (\\ s _ _ _ %s%s))]]]'%(CMP,'tag' if kt==0 else 'fields')
    rf='(\\ _ %s)'%ch
    body='(case [#unConstrData red] (\\ tag fields (case fields %s %s)))'%(aw,rf) if kt==0 else '(case [#unConstrData red] (\\ tag fields (case tag (case fields %s) %s)))'%(aw,rf)
    inner='(case [(case %s (\\ _ %s)) range] error unit'%(M(0),body)
    return close(h+A[:-len('(case ')]+inner)
cfg=gen.load_config("round2"); aw,rf=price.contexts(cfg); out=[]; d=Path(__file__).parent/"h"; d.mkdir(exist_ok=True)
for i,c in enumerate(itertools.product((H,H2),(0,1),(0,1),(0,),(0,1),(0,))):
    f=d/f"c{i}.src"; f.write_text(prog2(*c)+"\n"); p=engine.Program(str(f)); s=engine.score(p,aw); q=engine.score(p,rf)
    out.append((s and s["award"],s and s["bits"],s and round(s["steps"],1),q and q["award"],f.name,(c[0] is H2,)+c[1:]))
for o in sorted(out,key=lambda o:(o[0] or 1e9,o[1] or 0)): print(o)
