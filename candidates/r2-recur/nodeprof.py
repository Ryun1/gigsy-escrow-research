"""Per-node execution cost (steps + builtin cost) of a candidate, printed as a tree with bits."""
import sys; sys.path.insert(0,'lab')
import uplc, cost, ctx
def run(path):
    t=cost.load(path); N=len(ctx.AWARDS); cnt={}
    old=uplc.evaluate.__code__
    # tag nodes by id through a wrapped evaluator
    src=open('lab/uplc.py').read()
    src=src.replace("            tick(k)\n            if k == \"var\"","            tick(k); CNT[id(t)] = CNT.get(id(t),0)+1\n            if k == \"var\"")
    ns={'__file__':uplc.__file__,'__name__':'u2','CNT':cnt}; exec(compile(src,'u2','exec'),ns)
    for c in ctx.AWARDS: ns['evaluate'](t,c)
    def total(t):
        s=cnt.get(id(t),0)/N
        for x in t[1:]:
            if isinstance(x,tuple) and x and isinstance(x[0],str) and t[0]!='con': s+=total(x)
            if isinstance(x,list): s+=sum(total(y) for y in x)
        return s
    def show(t,d,env):
        b=uplc.bits(t,0) if t[0]!='con' else 0
        k=t[0]; lab={'var':lambda:env[t[1]] if t[1]<len(env) else '?','builtin':lambda:t[1],'con':lambda:repr(t[2]),'lam':lambda:t[2]}.get(k,lambda:'')()
        print(f"{'  '*d}{k} {lab}  bits {b} steps {total(t):.1f}")
        if d>MAXD: return
        if k=='lam': show(t[1],d+1,[t[2]]+env)
        elif k in('app',): show(t[1],d+1,env); show(t[2],d+1,env)
        elif k in('force','delay'): pass
        elif k=='case':
            show(t[1],d+1,env)
            for x in t[2]: show(x,d+1,env)
    show(t,0,[])
MAXD=int(sys.argv[2]) if len(sys.argv)>2 else 60
run(sys.argv[1])
