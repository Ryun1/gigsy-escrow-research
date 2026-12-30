"""classify.py: read r2-super's case files (read only), name the reason each transaction is allowed or refused, keep a spread per class."""
import random,sys
from collections import defaultdict,Counter
from pathlib import Path
SRC=Path(__file__).resolve().parents[1]/"r2-super/cases"; PER=int(sys.argv[1]) if len(sys.argv)>1 else 60
R=random.Random(7); T={}; O=[]; CL=defaultdict(lambda:defaultdict(list))
def add(k):
    i=T.get(k)
    if i is None: i=T[k]=len(O); O.append(k)
    return i
def K(i): return O[i]
def isaddr(i):
    k=K(i)
    if k[0]!="C" or k[1]!=0 or len(k)!=4: return False
    c,s=K(k[2]),K(k[3])
    if c[0]!="C" or c[1] not in(0,1) or len(c)!=3 or K(c[2])[0]!="B" : return False
    return s[0]=="C" and (s==("C",1) or (s[1]==0 and len(s)==3))
def lov(v):
    k=K(v)
    if k[0]!="M": return 0
    for a,b in zip(k[1::2],k[2::2]):
        if K(a)==("B",""):
            q=K(b)
            if len(q)>2: return K(q[2])[1]
    return 0
def ntok(v):
    k=K(v); return k[0]=="M" and len(k)>3
def reasons(ctx):
    r=set(); f=set(); c=K(ctx)
    try:
        tx,red,pur=c[2:5]; t=K(tx)[2:]; p=K(pur)
        if p[1]!=1: return {"purpose"},f
        own=p[2]; do=K(p[3])
        if do[1]!=0: return {"no-datum"},f
        d=K(do[2])
        if d[0]!="C" or d[1]!=0 or len(d)!=4 or K(d[2])[0]!="B" or K(d[3])[0]!="I": return {"bad-datum"},f
        poster,dl=d[2],K(d[3])[1]; ins=[K(x)[2:4] for x in K(t[0])[1:]]
        me=[o for q,o in ins if q==own]
        if not me: return {"own-missing"},f
        ow=K(me[0])[2:]; oc=K(ow[0])[2]; n=[o for q,o in ins if K(K(o)[2])[2]==oc]
        if len(n)!=1: r.add("twolocks" if all(K(o)[2]==ow[0] for o in n) else "twolocks-staked")
        if any(K(K(K(o)[2])[2])[1]==1 and K(K(o)[2])[2]!=oc for q,o in ins): f.add("otherscript")
        if any(K(K(o)[2])[2]!=oc and K(K(K(o)[2])[2])[2:]==K(oc)[2:] for q,o in ins): f.add("samehash-in")
        if K(oc)[1]==0: f.add("lock-is-key")
        if ntok(ow[1]): f.add("tokenlock")
        sg=K(t[8])[1:]
        if poster not in sg: r.add("unsigned" if len(sg) else "nosigners")
        rd=K(red)
        if rd[0]!="C": r.add("red-nonconstr"); return r,f
        if rd[1]==0 and len(rd)==3:
            f.add("A"); w=rd[2]
            if not isaddr(w):
                r.add("winner-datum" if w==do[2] else "winner-malformed"); return r,f
            wc=K(K(w)[2])
            if wc==("C",0,poster): r.add("self")
            elif wc[2]==poster: f.add("scriptwinner-samehash")
            elif wc[1]==1: f.add("scriptwinner")
            if K(K(w)[3])!=("C",1): f.add("stakedwinner")
            outs=[K(x)[2:] for x in K(t[2])[1:]]; to=[o for o in outs if o[0]==w]; L=lov(ow[1])
            if any(lov(o[1])>=L for o in to):
                if any(ntok(o[1]) for o in to): f.add("tokenpay")
                if to[0] is not outs[0]: f.add("later-output")
                if lov(to[0][1])<L: f.add("second-payment")
            elif to: r.add("underpaid-tok" if any(ntok(o[1]) for o in to) else "split" if len(to)>1 else "underpaid")
            elif any(K(o[0])[2]==K(w)[2] for o in outs): r.add("paid-otherstake")
            else: r.add("unpaid" if outs else "no-outputs")
        elif rd[1]==1 and len(rd)==2:
            f.add("R"); lb=K(K(K(t[7])[2])[2])
            if lb[1]!=1 or lb[0]!="C": r.add("refund-nofinite")
            else:
                s=K(lb[2])[1]
                if s==dl: r.add("early-eq")
                elif s<dl: r.add("early")
        elif rd[1]==0: r.add("award-nofield" if len(rd)==2 else "award-extrafield")
        elif rd[1]==1: r.add("refund-extrafield")
        else: r.add("red-tag")
    except Exception as e: r.add("weird")
    return r,f
def name(runs):
    q=[reasons(c) for c in runs]; r=set().union(*[a for a,_ in q]); f=set().union(*[b for _,b in q])
    kind="A" if "A" in f and "R" not in f else "R" if "R" in f and "A" not in f else "AR" if "A" in f else "-"
    if not r: g=[x for x in ["scriptwinner-samehash","tokenlock","tokenpay","samehash-in","second-payment","stakedwinner","scriptwinner","later-output","otherscript","lock-is-key"] if x in f]; return "ok-"+kind+("-"+"+".join(g[:1]) if g else ""),f
    if len(r)==1:
        x=next(iter(r)); return "no-"+kind+"-"+x+("-samehash" if x in("unpaid",) and "scriptwinner-samehash" in f else ""),f
    if r=={"twolocks","twolocks-staked"}: return "no-"+kind+"-twolocks-staked",f
    if len(r)==2: return "two",f
    return "many",f
aw=[]; fake=[]; tot=0
for s in ["awards","refunds","marker","grid","redeem","targeted","deco","fuzz","samekey","ledger","swap","datumw"]:
    p=SRC/f"{s}.txt"; fh=open(p); a,b=map(int,fh.readline().split()); m=[]
    for _ in range(a):
        l=fh.readline().rstrip("\n"); k=l[0]; v=l[2:]
        if k=="I": key=("I",int(v))
        elif k=="B": key=("B",v.strip())
        else: w=list(map(int,v.split())); key=(("C",w[0],*[m[x] for x in w[1:]]) if k=="C" else (k,*[m[x] for x in w]))
        m.append(add(key))
    for _ in range(b):
        g=tuple(m[int(x)] for x in fh.readline().split()); tot+=1
        if s=="awards": aw.append(g); continue
        if s in("marker","datumw"): fake.append(g)
        n,f=name(g); CL[n][s].append(g)
names=["judge"]+sorted(CL); out=[(0,g) for g in aw]
for i,n in enumerate(names):
    if not i: continue
    by=CL[n]
    for s in by: by[s]=list(dict.fromkeys(by[s])); R.shuffle(by[s])
    c=sum(map(len,by.values())); got=[]; q=[list(v) for v in by.values()]
    while q and len(got)<PER:
        for v in q: 
            if v: got.append(v.pop())
        q=[v for v in q if v]
    out+=[(i,g) for g in got[:PER]]; print(f"{n:40s} {c:7d} {dict((s,len(v)) for s,v in by.items())}")
names.append("zz-fakewinner"); out+=[(len(names)-1,g) for g in dict.fromkeys(fake)]; print("fake winner cases",len(set(fake)))
used={}; lines=[]
def emit(i):
    st=[i]
    while st:
        x=st[-1]
        if x in used: st.pop(); continue
        k=O[x]; ks=k[2:] if k[0]=="C" else k[1:] if k[0] in "LM" else ()
        z=[y for y in ks if y not in used]
        if z: st+=z; continue
        used[x]=len(lines); st.pop()
        lines.append(f"{k[0]} "+(str(k[1]) if k[0] in "IB" else " ".join(map(str,([k[1]] if k[0]=="C" else [])+[used[y] for y in ks]))))
for _,g in out:
    for x in g: emit(x)
with open("cases/all.txt","w") as f:
    f.write(f"{len(lines)} {len(out)}\n"+"".join(l+"\n" for l in lines)+"".join(f"{c} "+" ".join(str(used[x]) for x in g)+"\n" for c,g in out))
Path("cases/names.txt").write_text("\n".join(names)+"\n"); print(tot,"groups in,",len(out),"out,",len(names),"classes")
