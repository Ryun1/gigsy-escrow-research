"""prof.py FILE.src: steps on the first scored transaction, by innermost enclosing named piece (each node's count is listed for the hottest)"""
import sys
from g import *
import uplc
def run(term,ctx):
    from engine import D
    cnt={}
    def step(t): cnt[id(t)]=cnt.get(id(t),0)+1
    U=()
    def bi(n,a):
        d=[]
        if n=='unConstrData': assert a[0].k=='C'; return ('pair',a[0].v[0],list(a[0].v[1]))
        if n=='sndPair': return a[0][2]
        if n in('unListData',): return list(a[0].v)
        if n=='unMapData': return [('pair',x,y) for x,y in a[0].v]
        if n=='unIData': return a[0].v
        if n=='headList': return a[0][0]
        if n=='tailList': assert a[0]; return a[0][1:]
        if n=='dropList': return a[1][a[0]:]
        if n=='equalsData': return a[0]==a[1]
        if n=='subtractInteger': return a[0]-a[1]
        if n=='addInteger': return a[0]+a[1]
        if n=='iData': return D('I',a[0])
        if n=='mkCons': return [a[0]]+a[1]
        if n=='constrData': return D('C',(a[0],a[1]))
        raise Exception(n)
    def app(f,x):
        if f[0]=='clo': return ev(f[1],(x,f[2]))
        n,a=f[1],f[2]+[x]
        return bi(n,a) if len(a)==uplc.ARITY[n] else ('b',n,a)
    def ev(t,e):
        step(t); k=t[0]
        if k=='var':
            for _ in range(t[1]): e=e[1]
            return e[0]
        if k=='lam': return ('clo',t[1],e)
        if k=='app': f=ev(t[1],e); return app(f,ev(t[2],e))
        if k=='force': return ev(t[1],e)
        if k=='builtin': return ('b',t[1],[])
        if k=='con': return t[2] if t[1]!='nil' else []
        if k=='error': raise Exception('error')
        if k=='case':
            s=ev(t[1],e); bs=t[2]
            if isinstance(s,bool): return ev(bs[int(s)],e)
            if isinstance(s,int): return ev(bs[s],e)
            if isinstance(s,list):
                if s: return app(app(ev(bs[0],e),s[0]),s[1:])
                return ev(bs[1],e)
            if isinstance(s,tuple) and s and s[0]=='pair': return app(app(ev(bs[0],e),s[1]),s[2])
            return ev(bs[0],e)
    ev(('app',term,('con','data',ctx)),None)
    return cnt
sys.setrecursionlimit(100000)
t=uplc.parse(open(sys.argv[1]).read()); cnt=run(t,SC[0][0])
def show(t,ind=0,names=()):
    k=t[0]; c=cnt.get(id(t),0)
    def ch(t):
        return [t[1]] if k in('lam','force') else [t[1],t[2]] if k=='app' else [t[1],*t[2]] if k=='case' else []
    def flat(t,env):
        k=t[0]; n=cnt.get(id(t),0)
        if k=='var': return f"{t[2]}:{n}"
        if k=='lam': return f"(\\{t[2]}:{n} {flat(t[1],env)})"
        if k=='app': return f"[{n} {flat(t[1],env)} {flat(t[2],env)}]"
        if k=='force': return flat(t[1],env).replace(':',f'!{n}:',1)
        if k=='builtin': return f"#{t[1]}:{n}"
        if k=='case': return f"\n(case:{n} "+' '.join(flat(x,env) for x in [t[1],*t[2]])+")"
        return f"{t[-1] if k=='con' else k}:{n}"
    return flat(t,())
print(show(t)); print(sum(cnt.values()))
