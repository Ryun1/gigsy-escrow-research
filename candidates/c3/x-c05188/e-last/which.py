"""wrong.py FILE.src   the cases of lab/c3/work/escrow.cases a program gets wrong, by redeemer (only cases whose redeemer isn't Constr 0 [x] or Constr 1 [], plus --all)"""
import sys,os,collections,subprocess
R='/Users/xxxx/auto-research/gigsy-escrow-research/'; sys.path[:0]=[R+'lab/r2',R+'lab/c3',R+'lab']; os.chdir(R)
import engine
from engine import D
f=sys.argv[1]; al='--all' in sys.argv
L=open('lab/c3/work/escrow.cases').read().split('\n'); no,ng,_=map(int,L[0].split()); O=[]
for l in L[1:1+no]:
    k,*r=l.split()
    if k=='I': O.append(D('I',int(r[0])))
    elif k=='B': O.append(D('B',bytes.fromhex(r[0]) if r else b''))
    elif k=='C': O.append(D('C',(int(r[0]),[O[int(i)] for i in r[1:]])))
    elif k=='L': O.append(D('L',[O[int(i)] for i in r]))
    else: O.append(D('M',[(O[int(r[i])],O[int(r[i+1])]) for i in range(0,len(r),2)]))
subprocess.run([sys.executable,'lab/r2/tohex.py',f],check=True); p=engine.Program(f[:-4]+'.hex')
def shape(d,n=1):
    if d.k=='C': return f'Constr {d.v[0]} ['+(', '.join(shape(x,n-1) for x in d.v[1]) if n>=0 else ('..' if d.v[1] else ''))+']'
    if d.k=='B': return f'bytes{len(d.v)}'
    return {'I':'int','L':'list','M':'map'}[d.k]
c=collections.Counter(); run=0; eg={}
for i,l in enumerate(L[1+no:1+no+ng]):
    w,*g=map(int,l.split()); cs=[O[j] for j in g]
    def bad(x):
        r=x.v[1][1]; return r.k!='C' or (r.v[0],len(r.v[1])) not in((0,1),(1,0))
    if not al and not any(bad(x) for x in cs): continue
    run+=1
    ok=all(engine.run(p.f,x) is not None for x in cs)
    if ok!=bool(w):
        x=cs[0]; tx,r,inf=x.v[1]; t=tx.v[1]
        key=(('lets out' if ok else 'refuses'),shape(r),"datum "+shape(inf.v[1][1].v[1][0],1) if len(inf.v[1])>1 and inf.v[1][1].v[1] else "",'purpose %d'%inf.v[0],'redeemers %d'%len(t[9].v),'start' if t[7].v[1][0].v[1][0].v[0]==1 else 'no start','outputs '+' '.join(sorted({'Constr %d'%o.v[1][2].v[0] for o in t[2].v})) )
        c[key]+=1; eg.setdefault(key,i)
print(run,'cases run,',sum(c.values()),'wrong')
for k,v in sorted(c.items(),key=lambda x:(x[0][1],-x[1])): print(v,*k,'e.g. case',eg[k],sep=' | ')
