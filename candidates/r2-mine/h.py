import sys; sys.path.insert(0,'lab')
import uplc,cost
F0="f0 (\\ x (case [#unConstrData x] (\\ _ #headList)))"
F1="f1 (\\ x [#headList (case [#unConstrData x] (\\ _ #tailList))])"
ADA="ada [#lookupCoin $ $]"
C="c (\\ i [f0 [f0 [f1 i]]])"
PF="find (let (s (\\ s p l (case l (\\ h (case [p h] [s s p] (\\ _ l))) unit))) [s s])"
def fix(s):
    b=0; 
    d=sum((ch in'(')-(ch in')') for ch in s); return s+')'*d if d>=0 else s
def go(name,src):
    s=fix(src); open(name+'.src','w').write(s+'\n')
    try: t=uplc.parse(s)
    except Exception as e: print(name,'PARSE',repr(e)); return
    try: r=cost.score(t); print(f"{name}: {r['award']} {r['bits']}b {r['steps']:.0f}s {r['bytes']}B {8*(r['bytes']-2)-r['bits']} spare")
    except uplc.Fail: print(name,'FAILS', uplc.bits(t))
    except Exception as e: print(name,'ERR',repr(e), uplc.bits(t))
