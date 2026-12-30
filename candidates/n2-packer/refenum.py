"""refenum.py FILE CAP SECS: every small term over the scope at the refund test of FILE, by exact bits, merged when equal on several refunds.
Reports the cheapest spellings of the deadline and the start (as Data and as an integer)."""
import sys,time; from pathlib import Path; R=Path(__file__).resolve().parents[2]; sys.path[:0]=[str(R/"candidates/auto"),str(R/"lab")]
import core,cost,ctx,uplc
from ctx import *
src=(R/sys.argv[1]).read_text(); CAP=int(sys.argv[2]); T0=time.time(); SECS=float(sys.argv[3])
i=src.index("(case [#lessThanEqualsInteger [#unIData [first"); d=0
for j in range(i,len(src)):
    d+= (src[j] in "([")-(src[j] in ")]")
    if d==0: break
holed=src[:i]+"HOLE"+src[j+1:]; scope=[]
def find(t,sc):
    global scope
    if t==("v","HOLE"): scope=list(sc); return
    if t[0]=="l": find(t[2],[*sc,t[1]])
    elif t[0]=="a": find(t[1],sc); find(t[2],sc)
    elif t[0]=="c": find(t[1],sc); [find(b,sc) for b in t[2]]
class Got(Exception): pass
def ref_(b): return ref(b)
CT=[]; 
for first,start,dead,ada in ((True,DEADLINE+1000,DEADLINE,100),(False,DEADLINE+7,DEADLINE-50,33),(True,500,77,8)):
    dt=C(0,h28(1),I(dead)); own=ref(5); coin=ref(9 if first else 1)
    ins=sorted([(own,out("contract",ada*ADA,dt)),(coin,out("poster",77*ADA))],key=lambda p:p[0][1][1][0][1])
    CT.append((context(ins,[out("poster",50*ADA),out("thief",3*ADA)],["thief","poster"] if first else ["poster"],REFUND,own,dt,start,start+10**6),start,dead))
import re
t0=uplc.conv(uplc.read(uplc.tokens(holed)),["HOLE"]); E=[]
def nam(t,env):
    k=t[0]
    if k=="var": return ("v",env[len(env)-1-t[1]] if t[1]<len(env) else "HOLE")
    if k=="lam": return ("l",t[2],nam(t[1],[*env,t[2]]))
    if k=="app": return ("a",nam(t[1],env),nam(t[2],env))
    if k=="case": return ("c",nam(t[1],env),tuple(nam(b,env) for b in t[2]))
    if k=="force": return nam(t[1],env)
    if k=="builtin": return ("b",t[1])
    if k=="error": return ("e",)
    return ("k",t[1],t[2])
N=nam(t0,[]); find(N,[]); print("scope",scope,flush=True); cur=[None]; oc=core.comp
def grab(e): cur[0]=e; raise Got
def c2(t,env=()): return grab if t==("v","HOLE") else oc(t,env)
core.comp=c2; f=c2(N,()); core.comp=oc
mk=core.mk
for c,_,_ in CT:
    core.C_[:]=[0.0,0]
    try: f(None)(mk(c)); print("no hole reached")
    except Got: E.append(cur[0])
def look(e,n):
    for x in reversed(scope):
        if x==n: return e[0]
        e=e[1]
def key(v):
    if isinstance(v,core.D): return ("D",v.key)
    if isinstance(v,(bool,int,bytes)): return (type(v).__name__,v)
    if v==(): return "u"
    if isinstance(v,list): return ("L",tuple(key(x) for x in v))
    if isinstance(v,core.P): return ("P",key(v.a),key(v.b))
    return None
lev={b:[] for b in range(CAP+1)}; seen=set(); best={}
want={"deadline Data":tuple(("D",("I",d)) for _,_,d in CT),"deadline int":tuple(("int",d) for _,_,d in CT),"start Data":tuple(("D",("I",s)) for _,s,_ in CT),"start int":tuple(("int",s) for _,s,_ in CT),
 "time test":tuple(("bool",False) for _ in CT)}
def add(b,vs,x):
    if b>CAP: return
    ks=tuple(key(v) for v in vs)
    if None not in ks:
        if ks in seen: return
        seen.add(ks)
        for n,w in want.items():
            if ks==w: print(f"{b} bits {n}: {x}",flush=True)
    lev[b].append((vs,x))
for n in dict.fromkeys(scope): add(12,[look(e,n) for e in E],n)
for n,v in core.BI.items():
    if n in ("ifThenElse","chooseUnit","chooseList","lessThanEqualsByteString","equalsByteString","addInteger"): continue
    add(11+4*uplc.FORCES.get(n,0),[v]*len(E),"#"+n)
for b,x,v in ((20,"(\\ a _ a)",lambda a:lambda _:a),(20,"(\\ _ a a)",lambda _:lambda a:a),(16,"(\\ x x)",lambda x:x),(19,"(\\ _ #headList)",lambda _:core.BI["headList"]),(19,"(\\ _ #tailList)",lambda _:core.BI["tailList"]),
  (35,"(\\ a _ [#unIData a])",lambda a:lambda _:core.BI["unIData"](a)),(28,"(\\ a _ _ _ a)",lambda a:lambda _:lambda _:lambda _:a),(24,"(\\ a _ _ a)",lambda a:lambda _:lambda _:a),(18,"0",0),(18,"1",1),(18,"2",2),(18,"6",6)): add(b,[v]*len(E),x)
class Slow(Exception): pass
def ap(f,x):
    if not callable(f): raise core.Bad
    return f(x)
n=0
for b in range(11,CAP+1):
    # lev[b] is complete once all smaller sums are done
    for bf in range(11,b-14):
        bx=b-4-bf
        if bx<11: continue
        for fs,fx in list(lev[bf]):
            if not callable(fs[0]): continue
            for xs,xx in list(lev[bx]):
                n+=1
                if n%5000==0 and time.time()-T0>SECS: print("time out at",b,"bits after",n); sys.exit()
                core.C_[1]=0
                try: add(b,[ap(f,x) for f,x in zip(fs,xs)],f"[{fx} {xx}]")
                except (core.Bad,Got,KeyError,IndexError,RecursionError,TypeError,AttributeError): pass
    for bs in range(12,b-16):      # case S F: S a list, pair, or unit/false/0
        bf=b-6-bs
        if bf<11: continue
        for ss,sx in list(lev[bs]):
            s0=ss[0]
            if not isinstance(s0,(list,core.P)): continue
            for fs,fx in list(lev[bf]):
                if not callable(fs[0]): continue
                n+=1; core.C_[1]=0
                try:
                    r=[]
                    for s,g in zip(ss,fs):
                        a,c=(s.a,s.b) if isinstance(s,core.P) else (core._head(s),s[1:]); r.append(ap(ap(g,a),c))
                    add(b,r,f"(case {sx} {fx})")
                except (core.Bad,Got,KeyError,IndexError,RecursionError,TypeError,AttributeError): pass
    print(f"level {b}: {len(lev[b])} new, {n} tried, {time.time()-T0:.0f}s",flush=True) if b%4==0 or b>40 else None
