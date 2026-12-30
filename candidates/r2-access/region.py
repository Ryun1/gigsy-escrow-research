"""Exact bits and average exec lovelace per marked region. Mark with (@name expr) in the .src; innermost mark wins."""
import sys
sys.path.insert(0,"lab")
import uplc, ctx
from collections import Counter
src=open("lab/uplc.py").read()
src=src.replace("ROOT = Path(__file__).resolve().parent.parent","ROOT = Path('.').resolve()")
src=src.replace("tick(k)\n            if k == \"var\"","cur[0]=REG.get(id(t)); tick(k)\n            if k == \"var\"")
src=src.replace('st["steps"] += 1; st["cpu"] += 16000','EX[cur[0]]+=16000*.0000721+100*.0577; NS[cur[0]]+=1; st["steps"] += 1; st["cpu"] += 16000')
src=src.replace('                if f[0] == "clo": t, env = f[1], (x, f[2]); continue\n','                cur[0]=REG.get(id(t))\n                if f[0] == "clo": t, env = f[1], (x, f[2]); continue\n')
src=src.replace('r, c, m = run_builtin(f[1], a);','r, c, m = run_builtin(f[1], a); EX[cur[0]]+=m*.0577+c*.0000721;')
m={"__name__":"u","__file__":"lab/uplc.py"}; exec(compile(src,"u","exec"),m)
REG={}; EX=Counter(); NS=Counter(); cur=[None]; m.update(REG=REG,EX=EX,NS=NS,cur=cur)
keep=[]; oc=m["conv"]; stack=["main"]
def conv(x,env):
    if isinstance(x,list) and isinstance(x[0],str) and x[0][0]=="@":
        stack.append(x[0][1:]); r=conv(x[1],env); stack.pop(); return r
    r=oc(x,env); keep.append(r); q=[r]
    while q:                         # conv builds helper nodes (app spines, lets); tag anything untagged
        t=q.pop()
        if id(t) in REG: continue
        REG[id(t)]=stack[-1]; keep.append(t)
        q+= [y for y in t[1:] if isinstance(y,tuple) and t[0]!="con"] + ([b for b in t[2]] if t[0] in("case","constr") else [])
    return r
m["conv"]=conv
def run(p):
    REG.clear(); EX.clear(); NS.clear(); t=m["parse"](open(p).read()); BI=Counter()
    def b(t,at):
        k=t[0]; r=REG[id(t)]
        def add(n): BI[r]+=n; return at+n
        if k=="var": return add(12)
        if k in("lam","force","delay"): return b(t[1],add(4))
        if k=="app": return b(t[2],b(t[1],add(4)))
        if k in("case","constr"):
            BI[r]+=5+len(t[2])+(8 if k=="constr" else 0); at+=4
            at=b(t[1],at) if k=="case" else at+8
            for y in t[2]: at=b(y,at+1)
            return at+1
        n=uplc.bits(t,at)-at; return add(n)
    end=b(t,24); assert end==uplc.bits(t),(end,uplc.bits(t))
    for c in ctx.AWARDS: r=m["evaluate"](t,c)
    n=len(ctx.AWARDS); print(p,"bits",end-24)
    for k,v in sorted(BI.items(),key=lambda kv:-kv[1]): print(f"  {k:12} {v:5} bits = {v*5.5:6.0f}   {NS[k]/n:6.1f} steps, exec {EX[k]/n:6.0f}   total {v*5.5+EX[k]/n:6.0f}")
if __name__=="__main__":
    for p in sys.argv[1:]: run(p)
