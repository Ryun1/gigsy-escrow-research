"""permute let order (and move equalsData args) of a .src with a leading let; report fine price and total"""
import sys,itertools,re; sys.path.insert(0,'lab'); sys.path.insert(0,'candidates/n2-cleanroom')
import uplc,t as T,squash
f=sys.argv[1]; s=T.load(f); x=uplc.read(uplc.tokens(s))
b=x[1]; items=[(b[i],b[i+1]) for i in range(0,len(b),2)]
def names(e): return {e} if isinstance(e,str) else set().union(*map(names,e)) if e else set()
def un(e):
    if isinstance(e,str): return e
    if e and e[0]=='APP': return '['+' '.join(map(un,e[1:]))+']'
    return '('+' '.join(map(un,e))+')'
run=None; res=[]
for p in itertools.permutations(items):
    seen=set(); ok=True
    for n,e in p:
        if (names(e)&{k for k,_ in items})-seen: ok=False
        seen.add(n)
    if not ok: continue
    y=['let',[q for it in p for q in it],x[2]]; src=un(y); t=uplc.parse(src)
    res.append((uplc.bits(t),uplc.size(t),[n for n,_ in p],src))
res.sort(key=lambda r:r[0]); print([(r[0],r[1],''.join(r[2])) for r in res[:4]]); print(T.price(res[0][3])[2:4],T.price(res[0][3])[4:6])
open(f.replace('.src','.pm.src'),'w').write(res[0][3]+'\n')
