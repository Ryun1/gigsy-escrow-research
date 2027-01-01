"""prof.py FILE.src  bits and lovelace (run) per subtree, averaged over the two scored transactions"""
import sys
from pathlib import Path
R=Path(__file__).resolve().parents[4]; sys.path[:0]=[str(R/'lab')]
import uplc
def cases(f=R/'lab/c3/work/counter.cases'):
    L=f.read_text().split('\n'); n,g,s=map(int,L[0].split()); O=[]
    for l in L[1:n+1]:
        a=l.split(); k=a[0]
        if k=='I': O.append(('I',int(a[1])))
        elif k=='B': O.append(('B',bytes.fromhex(a[1]) if len(a)>1 else b''))
        elif k=='C': O.append(('C',(int(a[1]),[O[int(i)] for i in a[2:]])))
        elif k=='L': O.append(('L',[O[int(i)] for i in a[1:]]))
        else: v=[O[int(i)] for i in a[1:]]; O.append(('M',list(zip(v[::2],v[1::2]))))
    return s,[(int(l.split()[0]),[O[int(i)] for i in l.split()[1:]]) for l in L[n+1:n+1+g]]
if __name__=='__main__':
    s,G=cases(); src='\n'.join(l for l in Path(sys.argv[1]).read_text().split('\n') if not l.startswith('#')); t=uplc.parse(src)
    # count executions per node by id
    cnt={}; blt={}
    orig=uplc.evaluate
    import types
    # own small evaluator using run_builtin
    def run(arg):
        steps=0; 
        def ap(f,x):
            if f[0]=='clo': return ev(f[1],(x,f[2]))
            if f[0]=='bi':
                a=[*f[3],x]
                if len(a)<uplc.ARITY[f[1]]: return ('bi',f[1],0,a,f[4])
                r,c,m=uplc.run_builtin(f[1],a); blt[f[4]]=blt.get(f[4],0)+m*.0577+c*.0000721; return r
            raise uplc.Fail
        def ev(t,env):
            k=t[0]
            if k=='error': raise uplc.Fail
            cnt[id(t)]=cnt.get(id(t),0)+1
            if k=='var':
                e=env
                for _ in range(t[1]): e=e[1]
                return e[0]
            if k=='lam': return ('clo',t[1],env)
            if k=='con': return (t[1],t[2])
            if k=='builtin': return ('bi',t[1],0,[],id(t))
            if k=='force': return ev(t[1],env)
            if k=='app': f=ev(t[1],env); return ap(f,ev(t[2],env))
            s=ev(t[1],env); bs=t[2]
            if s[0]=='bool': i,a=int(s[1]),[]
            elif s[0]=='int': i,a=s[1],[]
            elif s[0]=='unit': i,a=0,[]
            elif s[0]=='pair': i,a=0,[s[1],s[2]]
            elif s[0]=='list': i,a=(0,[s[1][0],('list',s[1][1:])]) if s[1] else (1,[])
            if not 0<=i<len(bs): raise uplc.Fail
            v=ev(bs[i],env)
            for x in a: v=ap(v,x)
            return v
        return ap(ev(t,None),('data',arg))
    for w,g in G[:s]:
        r=run(g[0])
    def tot(t):
        st=cnt.get(id(t),0)/s; b=blt.get(id(t),0)/s
        for c in kids(t): x=tot(c); st+=x[0]; b+=x[1]
        return st,b
    def kids(t):
        k=t[0]
        if k in('lam','force'): return [t[1]]
        if k=='app': return [t[1],t[2]]
        if k=='case': return [t[1],*t[2]]
        return []
    def show(t,env,d):
        st,b=tot(t); bits=uplc.bits(t,0)
        if d>(int(sys.argv[2]) if len(sys.argv)>2 else 99): return
        name=uplc.text(t,env)[:90]
        print(f"{bits:5} {st:6.1f} {b:7.1f} {bits*5.5+st*6.924+b:8.0f}  {'  '*d}{cnt.get(id(t),0)/s:g}x {t[0]} {name if bits<130 else ''}")
        for c in kids(t): show(c,env+(f'v{len(env)}',) if t[0]=='lam' else env,d+1)
    show(t,(),0); print(uplc.bits(t),tot(t), 'last',r)
