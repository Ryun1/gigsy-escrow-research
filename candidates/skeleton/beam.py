import sys,random,time,re
from super import *
import fuzz
real=cost.load(uplc.ROOT/"data/intel/2026-12-27T1358-Ennyw-1193.hex")
R=random.Random(7); G=[]; pos=0
while len(G)<60 or pos<25:
    runs=fuzz.gen(R)
    if len(runs)>2: continue
    w=all(fuzz.ok(real,c) for c in runs)
    if w: pos+=1; G.append((runs,w))
    elif len(G)<400 and R.random()<.12: G.append((runs,w))
def good(d):
    try: return all(all(fuzz.ok(d,c) for c in runs)==w for runs,w in G)
    except RecursionError: return False
def swaps(t):
    for path,s in subs(t):
        if s[0]=='app' and s[1][0]=='app' and s[1][1]==('builtin','equalsData'):
            yield 'swap-eq',put(t,path,('app',('app',s[1][1],s[2]),s[1][2]))
        # let floating: [f [(\x b) e]] -> [(\x [f b]) e]
        if s[0]=='app' and s[2][0]=='app' and s[2][1][0]=='lam':
            l=s[2][1]; yield 'float-arg',put(t,path,('app',('lam',l[1],('app',s[1],l[2])),s[2][2]))
        if s[0]=='app' and s[1][0]=='app' and s[1][1][0]=='lam':
            l=s[1][1]; yield 'float-fn',put(t,path,('app',('lam',l[1],('app',l[2],s[2])),s[1][2]))
        if s[0]=='case' and s[1][0]=='app' and s[1][1][0]=='lam':
            l=s[1][1]; yield 'float-scrut',put(t,path,('app',('lam',l[1],('case',l[2],s[2])),s[1][2]))
        # swap params of a let-bound 2+ary helper
        if s[0]=='app' and s[1][0]=='lam' and s[2][0]=='lam' and s[2][2][0]=='lam':
            n=s[1][1]; f=s[2]; body=s[1][2]; okk=[True]
            def sw(u):
                if u[0]=='app' and u[1][0]=='app' and u[1][1]==('var',n): return ('app',('app',u[1][1],sw(u[2])),sw(u[1][2]))
                if u==('var',n): okk[0]=False; return u
                return rebuild(u,[sw(c) for c in kids(u)]) if kids(u) else u
            nb=sw(body)
            if okk[0]: yield 'swap-params '+n,put(t,path,('app',('lam',n,nb),('lam',f[2][1],('lam',f[1],f[2][2]))))
def nestc(t):
    # turn constr lets into nested so everything composes
    return t
def nodeN(t): return 1+sum(map(nodeN,kids(t)))
def run(start,width=40,depth=5,slack=45,tmax=240):
    t0=time.time(); base=lin(start); seen={}; front=[(base[0],start,())]; best=[(base[0],base,(),start)]
    for d in range(depth):
        nxt=[]
        for l,t,h in front:
            if time.time()-t0>tmax: break
            _,o=step(t,60,slack)
            o=[(x[0],x[1],x[2],x[3],x[4]) for x in o]
            for de,n in swaps(t):
                r=lin(n)
                if r: o.append((r[0],r[1],r[2],de,n))
            for l2,b,rt,de,n in o:
                if l2>base[0]+slack*5.5: continue
                key=uplc.text(deb(n))
                if key in seen: continue
                seen[key]=1
                nxt.append((l2,n,h+(de,)))
        nxt.sort(key=lambda x:x[0]); f=[]
        for x in nxt:
            if len(f)>=width: break
            if good(deb(x[1])): f.append(x)
        front=f
        if not f: break
        print(f"depth {d+1}: {len(nxt)} new, best {f[0][0]-base[0]:+.1f} {f[0][2]}",f"{time.time()-t0:.0f}s",flush=True)
        best+= [(x[0],lin(x[1]),x[2],x[1]) for x in f[:5]]
    best.sort(key=lambda x:x[0]); return base,best
if __name__=='__main__':
    src=Path(sys.argv[1]).read_text()
    t=named(uplc.parse(src)); assert good(deb(t))
    base,b=run(t,*(int(x) for x in sys.argv[2:]))
    for l,s,h,n in b[:4]: print(f"{l-base[0]:+.1f} bits {s[1]} rt {s[2]:.0f} award {s[3]['award']} :: {' | '.join(h)}")
    Path(sys.argv[1]).with_suffix('.beam.uplc').write_text('(program 1.1.0 '+uplc.text(deb(b[0][3]))+')')
