"""Dump every lab test transaction (interned data + run groups) for the Rust evaluator. dump.py WHICH OUT N SEED"""
import sys, random, types
from pathlib import Path
R0=Path(__file__).resolve().parents[2]; sys.path[:0]=[str(R0/"lab"),str(R0/"candidates/auto")]
import uplc, cost, fuzz, ctx
from ctx import *
G=[]; T={}; O=[]
def it(d):
    if d is None: d=("C",(9,[]))
    k,v=d
    if k=="I": key=("I",v)
    elif k=="B": key=("B",v)
    elif k=="C": key=("C",v[0],*[it(x) for x in v[1]])
    elif k=="L": key=("L",*[it(x) for x in v])
    else: key=("M",*[y for a,b in v for y in (it(a),it(b))])
    i=T.get(key)
    if i is None:
        i=T[key]=len(O); O.append(key)
    return i
def REC(runs): G.append([it(c) for c in runs])
def patched(name,a,b):
    s=(R0/"lab"/name).read_text(); assert a in s; s=s.replace(a,b)
    m={"__name__":"x","__file__":str(R0/"lab"/name),"REC":REC}; exec(compile(s,name,"exec"),m); return m
def deco(R,runs):
    """vary the parts of the transaction the lab holds fixed (shared by every run of the transaction)"""
    if not runs: return runs
    tx=runs[0][1][1][0]; f=list(tx[1][1])
    who=["poster","builder","thief","contract","other","staked"]
    if R.random()<.4: f[1]=L(*sorted([C(0,ref(R.randint(61,99),R.randint(0,2)),out(R.choice(who),R.choice([5,100,7000])*ADA,datum(R.choice(["poster","builder"])))) for _ in range(R.randint(1,2))],key=lambda p:p[1][1][0][1][1][0][1]))
    if R.random()<.6: f[3]=I(R.choice([155_381,1,ADA,7000*ADA,100*ADA]))
    if R.random()<.2: f[4]=M((B(bytes([R.choice([0x21,0xab])])*28),M((B(b"tok"),I(R.choice([1,-1,5]))))))
    if R.random()<.2: f[5]=L(C(R.randint(0,1),C(R.randint(0,1),h28(R.choice([1,2,0x5c]))),C(1)))
    if R.random()<.2: f[6]=M((C(R.randint(0,1),h28(R.choice([1,2,0x5c]))),I(R.choice([0,100*ADA]))))
    if R.random()<.3: f[11]=B(bytes([R.randrange(256)])*32)
    if R.random()<.1: f[14]=C(0,I(100*ADA))
    if R.random()<.1: f[15]=C(0,I(5*ADA))
    if R.random()<.15: # outputs with datums, reference scripts, base/pointer stake
        f[2]=L(*[C(0,o[1][1][0],o[1][1][1],R.choice([C(0),C(1,B(b"\x07"*32)),C(2,datum())]),R.choice([C(1),C(0,h28(7))])) for o in f[2][1]])
    return [C(0,C(0,*f),*c[1][1][1:]) for c in runs]
which,outp,n,seed=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
P=str(R0/"candidates/gigsy-217.src"); R=random.Random(seed)
if which=="awards":
    for c in ctx.AWARDS: REC([c])
elif which=="refunds":
    for c in ctx.REFUNDS: REC([c])
elif which=="grid": patched("grid.py","w = all(fuzz.ok(real, c) for c in runs); g = all(fuzz.ok(t, c) for c in runs)","REC(runs); w = g = True")["main"](P)
elif which=="redeem": patched("redeem.py","w, g = fuzz.ok(real, c), fuzz.ok(t, c)","REC([c]); w = g = True")["main"](P)
elif which=="marker": patched("marker.py","fuzz.ok(t, mk(w)) != fuzz.ok(real, mk(w))","bool(REC([mk(w)]))")["main"](P,None)
elif which=="fuzz":
    for _ in range(n): REC(fuzz.gen(R))
elif which=="targeted":
    import core
    for _ in range(n): REC(core.targeted(R))
elif which=="deco":
    import core
    for _ in range(n): REC(deco(R,core.targeted(R) if R.random()<.7 else fuzz.gen(R)))
elif which=="samekey":
    s=(R0/"candidates/lead-b/samekey.py").read_text(); a="fuzz.ok(t, c) != fuzz.ok(real, c)"; assert a in s; sys.argv=["x",P]
    exec(compile(s.replace(a,"bool(REC([c]))"),"samekey","exec"),{"__name__":"x","__file__":str(R0/"candidates/lead-b/samekey.py"),"REC":REC})
elif which=="datumw":
    s=(R0/"candidates/lead-b/datumwinner.py").read_text(); a="r, g = fuzz.ok(real, c), fuzz.ok(t, c)"; assert a in s; sys.argv=["x",P]
    exec(compile(s.replace(a,"REC([c]); r = g = True"),"datumw","exec"),{"__name__":"x","__file__":str(R0/"candidates/lead-b/datumwinner.py"),"REC":REC})
elif which=="ledger": patched("ledger.py","w, g = all(fuzz.ok(real, c) for c in runs), all(fuzz.ok(t, c) for c in runs); yes += w","REC(runs); w = g = True")["main"](P,n,seed)
elif which=="swap":  # credentials whose kind and hash are crossed: script with the poster's hash, key with the lock's hash
    import core
    def rep(d,m):
        if d is None: return d
        if repr(d) in m: return m[repr(d)]
        k,v=d
        if k=="C": return (k,(v[0],[rep(x,m) for x in v[1]]))
        if k=="L": return (k,[rep(x,m) for x in v])
        if k=="M": return (k,[(rep(a,m),rep(b,m)) for a,b in v])
        return d
    key,scr=(lambda b:C(0,h28(b))),(lambda b:C(1,h28(b)))
    for _ in range(n):
        q=core.targeted(R) if R.random()<.8 else fuzz.gen(R); m={}
        if R.random()<.6: m[repr(R.choice([key(2),key(2),key(3),scr(0x5d)]))]=scr(1)
        if R.random()<.5: m[repr(R.choice([scr(0x5d),scr(0x5d),key(3),key(2)]))]=R.choice([key(0x5c),key(0x5c),key(2)])
        q=[rep(c,m) for c in q]; REC(deco(R,q) if R.random()<.3 else q)
G=[g for g in G if g]
with open(outp,"w") as f:
    f.write(f"{len(O)} {len(G)}\n")
    for k in O: f.write(k[0]+" "+(k[1].hex() if k[0]=="B" else " ".join(map(str,k[1:])))+"\n")
    for g in G: f.write(" ".join(map(str,g))+"\n")
print(which,len(O),"nodes",len(G),"groups")
