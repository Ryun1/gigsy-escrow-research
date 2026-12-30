import sys,inspect,collections; from g import *
sys.path.insert(0,str(R/'lab/r2')); import gen,engine,price as P
cfg=gen.load_config('round2'); X=[r[0] for r in P.contexts(cfg)[0]]
def tup(d):
    k,v=d.k,d.v
    k={'C':'C','L':'L','M':'M','I':'I','B':'B'}.get(k,k)
    if k=='C': return ('C',(v[0],[tup(a) for a in v[1]]))
    if k=='L': return ('L',[tup(a) for a in v])
    if k=='M': return ('M',[(tup(a),tup(b)) for a,b in v])
    return (k,v)
src=inspect.getsource(uplc.evaluate).replace("            tick(k)\n","            tick(k); CNT[id(t)]+=1\n").replace('def evaluate','def ev2')
CNT=collections.Counter(); ns=dict(vars(uplc)); ns['CNT']=CNT; exec(src,ns)
def run(s):
    CNT.clear(); t=uplc.parse(s); st=0; bi={}
    for x in X:
        p={}; v,m,c,n=ns['ev2'](t,tup(x),p); st+=n
        for k,q in p.items():
            if k in uplc.ARITY: bi[k]=bi.get(k,0)+q/len(X)
    N=len(X); print('steps',st/N,'builtins',{k:round(v,1) for k,v in sorted(bi.items(),key=lambda a:-a[1])},round(sum(bi.values())))
    seen=set()
    def tot(t):
        c=CNT[id(t)]/N; b=uplc.bits(t,0)
        for a in t[1:]:
            for z in (a if isinstance(a,list) else [a]):
                if isinstance(z,tuple) and z and z[0] in('var','lam','app','case','force','delay','con','builtin','constr','error'): c+=tot(z)[0]
        return c,b
    def show(t,env,d):
        c,b=tot(t); 
        k=t[0]; kids=[(z,env+([t[2]] if k=='lam' else [])) for a in t[1:] for z in (a if isinstance(a,list) else [a]) if isinstance(z,tuple) and z and z[0] in('var','lam','app','case','force','delay','con','builtin','constr','error')]
        lab={'var':lambda:t[2],'lam':lambda:'\\'+t[2],'builtin':lambda:t[1],'con':lambda:str(t[2])}.get(k,lambda:k)()
        if b>=int(sys.argv[2]) or c>=6: print('  '*d+f'{lab}  bits {b} steps {c:.1f}  = {b*5.5+c*6.92:.0f}')
        for z,e in kids: show(z,e,d+1)
    if len(sys.argv)>2: show(t,[],0)
if __name__=='__main__': run((D/f'{sys.argv[1]}.src').read_text())
