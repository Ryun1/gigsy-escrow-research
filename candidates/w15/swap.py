"""swap.py FILE.src [pairs]: every subterm of FILE replaced by every variable in scope or by a builtin/constant; keeps programs that still pass the priced award and refund and cost under 11,038, then judges them on the fast sets.
The control: the unswapped program must be among those that pass the honest runs."""
import sys, re, time, subprocess, tempfile, os
from pathlib import Path
R=Path(__file__).resolve().parents[2]; sys.path[:0]=[str(R/"lab"),str(R/"lab/r2"),str(R/"candidates/x0/fast")]; sys.setrecursionlimit(100000)
import uplc, engine, gen, price, tok
cfg=gen.load_config("round2"); aw,rf=price.contexts(cfg)
src=Path(sys.argv[1]).read_text(); T=re.findall(r"[()\[\]\\]|[^\s()\[\]\\]+",src)
# rename every `_` binder so that it can be used
n=0
for i,t in enumerate(T):
    if t=="_": T[i]=f"z{n}"; n+=1
end={}; st=[]
for i,t in enumerate(T):
    if t in "([": st.append(i)
    elif t in ")]": end[st.pop()]=i
binder=set(); vs=[]
for i,t in enumerate(T):
    if t=="\\":
        j=i+1
        while T[j] not in "([" and not T[j].startswith("#") and T[j] not in ")]": 
            if T[j+1]==")": break
            binder.add(j); vs.append(T[j]); j+=1
skip={"case","let","constr","data","\\",")","]"}
pos=[]
for i,t in enumerate(T):
    if i in binder or t in skip: continue
    if t in "([":
        if T[i+1]=="data" or i==0: continue
        k=i+1
        pos.append((i,end[i]+1))
    elif T[i-1] in ("constr","data","let"): continue
    else: pos.append((i,i+1))
subs=sorted(set(vs))+["search","open","#headList","#tailList","#chooseList","#nullList","#dropList","#constrData","false","true","error"]
D=tempfile.mkdtemp(); 
LIM=11038; PAIRMAX=int(sys.argv[2]) if len(sys.argv)>2 else 0
def honest(text):
    f=D+"/p.src"; open(f,"w").write(text)
    try:
        p=engine.Program(f); s=engine.score(p,aw)
        if not s or s["award"]>=LIM: return None
        q=engine.score(p,rf); return (s["award"],s["bits"]) if q else None
    except Exception: return None
def judge(L):
    t=[" ".join(tok.tok(uplc.parse(x))) for x in L]; h=D+"/c.tok"; open(h,"w").write("\n".join(t)+"\n"); o=[]
    for c in ("cases2.txt","cases.txt"):
        r=subprocess.run([str(R/"candidates/x0/fast/refill"),str(R/"candidates/x0/fast"/c),h,"--check"],capture_output=True,text=True).stdout
        o.append([int(m) for m in re.findall(r"\| (\d+) of",r)])
    return list(zip(*o))
def put(reps):
    U=T[:]
    for (a,b),v in sorted(reps,reverse=True): U[a:b]=[v]
    return " ".join(U)
t0=time.time(); LIM=10**6; base=honest(put([])); LIM=max(11038,base[0]); print("control",base,"positions",len(pos),"substitutes",len(subs)); assert base
ok=[]; n=0; seen={uplc.text(uplc.parse(put([])))}
for p in pos:
    inner=[" ".join(T[a:b]) for a,b in pos if p[0]<a and b<p[1]]      # also every subterm put in place of a term around it
    for v in subs+inner:
        if p[1]-p[0]==1 and T[p[0]]==v: continue
        x=put([(p,v)]); n+=1
        try: c=uplc.text(uplc.parse(x))
        except Exception: continue
        if c in seen: continue
        seen.add(c); h=honest(x)
        if h: ok.append((p,v,x,h))
print(f"{n} swaps, {len(ok)} pass honest runs under {LIM}, {time.time()-t0:.0f} s")
b=judge([put([])]); print("base wrong (aimed, all):",b)
def show(L):
    r=judge([x for *_,x,_ in L]) if L else []; assert len(r)==len(L),(len(r),len(L)); out=sorted(zip(r,L),key=lambda z:(z[0][0]+z[0][1],z[1][3])); return out
out=show(ok)
for w,(p,v,x,h) in out[:9]: print(w,h," ".join(T[max(0,p[0]-4):p[0]]),"<<"," ".join(T[p[0]:p[1]])[:60],">> ->",v)
if len(sys.argv)>2:
    good=[(p,v,h) for w,(p,v,x,h) in out if w[0]+w[1]<=PAIRMAX]; pr=[]; t1=time.time(); m=0
    for i,(p,v,h) in enumerate(good):
        for q,u,g in good[i+1:]:
            if p[0]<q[1] and q[0]<p[1]: continue
            if time.time()-t1>120: break
            m+=1; x=put([(p,v),(q,u)]); k=honest(x)
            if k: pr.append(((p,v),(q,u),x,k))
    o2=show(pr); print(f"pairs from {len(good)} singles: {m} tried, {len(pr)} honest, {time.time()-t1:.0f} s")
    for w,(a,c,x,h) in o2[:12]: print(w,h," ; ".join(" ".join(T[p[0]:p[1]])[:40]+" @"+str(p[0])+" -> "+v for p,v in (a,c)))
