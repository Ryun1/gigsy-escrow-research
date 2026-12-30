"""diff.py N SEED: readable vs compact vs a plain-Python statement of the rules, on contexts I generate and mutate myself (not fuzz2's generator).
Every Kth disagreement-free case is also run through Aiken's own evaluator as a second implementation."""
import sys, os, random, subprocess, tempfile
ROOT='/Users/xxxx/auto-research/gigsy-escrow-research'; os.chdir(ROOT); sys.path.insert(0,'lab')
import uplc, cost
from ctx import *
R_=cost.load('candidates/r2-review/fixed-readable.hex'); K_=cost.load('candidates/r2-review/fixed.hex')
def ok(t,c):
    try: return uplc.evaluate(t,c)[0]==("unit",())
    except uplc.Fail: return False
def cbor(d):
    def hd(m,n):
        if n<24: return bytes([m<<5|n])
        for a,k in ((24,1),(25,2),(26,4),(27,8)):
            if n<1<<(8*k): return bytes([m<<5|a])+n.to_bytes(k,'big')
    k,v=d
    if k=="I":
        if -(1<<64)<=v<1<<64: return hd(0,v) if v>=0 else hd(1,-1-v)
        n=v if v>=0 else -1-v; b=n.to_bytes((n.bit_length()+7)//8,'big'); return bytes([0xc2 if v>=0 else 0xc3])+hd(2,len(b))+b
    if k=="B": return hd(2,len(v)) + v if len(v)<=64 else b'\x5f'+b''.join(hd(2,len(v[i:i+64]))+v[i:i+64] for i in range(0,len(v),64))+b'\xff'
    if k=="L": return hd(4,len(v))+b''.join(map(cbor,v))
    if k=="M": return hd(5,len(v))+b''.join(cbor(a)+cbor(b) for a,b in v)
    t,fs=v; body=hd(4,len(fs))+b''.join(map(cbor,fs))
    return hd(6,121+t)+body if t<7 else hd(6,1280+t-7)+body if t<128 else hd(6,102)+hd(4,2)+hd(0,t)+body
def syn(d):
    k,v=d
    if k=="I": return f"I {v}"
    if k=="B": return "B #"+v.hex()
    if k=="L": return "List ["+", ".join(map(syn,v))+"]"
    if k=="M": return "Map ["+", ".join(f"({syn(a)}, {syn(b)})" for a,b in v)+"]"
    return f"Constr {v[0]} ["+", ".join(map(syn,v[1]))+"]"
FILES={}
def aiken(name,c):
    if name not in FILES:
        f=tempfile.NamedTemporaryFile('w',suffix='.uplc',delete=False); src={'r':'fixed-readable','k':'fixed'}[name]
        d=subprocess.run([uplc.AIKEN,'uplc','decode','--hex','-c',f'candidates/r2-review/{src}.hex'],capture_output=True,text=True); assert d.returncode==0,d.stderr
        f.write(d.stdout); f.close(); FILES[name]=f.name
    r=subprocess.run([uplc.AIKEN,'uplc','eval',FILES[name],f'(con data ({syn(c)}))'],capture_output=True,text=True); return r.returncode==0 and '()' in r.stdout, r
JUNK=lambda R:R.choice([I(0),I(1),I(-1),I(10**30),I(-10**30),B(b""),h28(1),h28(2),L(),L(h28(1)),L(I(0)),M(),M((I(0),I(1))),C(0),C(1),C(2),C(0,h28(1)),C(1,h28(1)),C(0,h28(2)),C(9,h28(2)),C(200,h28(1),I(0)),C(0,h28(1),I(DEADLINE)),C(0,I(DEADLINE),h28(1))])
def mutate(R,d):
    """Replace, drop, duplicate, retag or nudge one random node."""
    k,v=d; kids=v[1] if k=="C" else v if k=="L" else None
    if kids and R.random()<.7:
        i=R.randrange(len(kids)); n=list(kids); a=R.random()
        if a<.75: n[i]=mutate(R,n[i])
        elif a<.85: del n[i]
        elif a<.95: n.insert(i,n[i])
        else: n.append(JUNK(R))
        return (k,(v[0],n)) if k=="C" else (k,n)
    if k=="M" and v and R.random()<.7:
        i=R.randrange(len(v)); n=list(v); a=R.random()
        if a<.6: n[i]=(n[i][0],mutate(R,n[i][1]))
        elif a<.8: n[i]=(mutate(R,n[i][0]),n[i][1])
        elif a<.9: del n[i]
        else: n.append(R.choice(n))
        return (k,n)
    if k=="C" and R.random()<.5: return ("C",(R.choice([0,1,2,3,6,7,200]),v[1]))
    if k=="I" and R.random()<.6: return I(v+R.choice([-1,1,-2,2,1000,-1000]))
    if k=="B" and R.random()<.4: return B(R.choice([v[:-1],v+b"\0",v[1:]+v[:1],b""]))
    return JUNK(R)
def gen(R):
    own=ref(5,R.choice([0,2])); lock=R.choice([2,100])*ADA; ex=[(bytes([0xab])*28,b"t",5)] if R.random()<.3 else None; v=value(lock,ex); d=datum()
    key=lambda h,st=None:C(0,C(0,h28(h)),C(1) if st is None else st)
    ins=[(own,C(0,addr(R.choice(["contract","staked"])),v,R.choice([C(2,d)]*4+[C(1,B(b"\7"*32))]),C(1)))]
    for i in R.sample([1,2,3,6,7,8],R.randint(0,4)): ins.append((ref(i,R.randint(0,1)),out(R.choice(["poster","builder","contract","other"]),R.choice([lock,77*ADA]),d if R.random()<.3 else None)))
    ins.sort(key=lambda p:(p[0][1][1][0][1],p[0][1][1][1][1])); ix=[a for a,_ in ins].index(own); n=len(ins)
    red=I(R.choice([ix]*6+[n]*4+[n+3,-1,0,n-1]))
    outs=[C(0,key(R.choice([2,2,2,3,17,1])),v if R.random()<.85 else value(lock+R.choice([-1,1,0]),None),C(0),C(1))]+[out("poster",76*ADA)]*R.randint(0,2)
    if R.random()<.1: R.shuffle(outs)
    lo=R.choice([None,DEADLINE-1,DEADLINE,DEADLINE+1,DEADLINE+1000]); hi=R.choice([None,DEADLINE+HOUR])
    sg=sorted(R.choice([[1]]*8+[[1,2],[2],[0,1],[]]))
    if R.random()<.25: d=mutate(R,d)
    if R.random()<.15: red=mutate(R,red)
    if R.random()<.25: o=outs[0]; f=list(o[1][1]); j=R.choice([0,0,0,1]); f[j]=mutate(R,f[j]); outs[0]=C(0,*f)
    pr=C(1,own,C(0,d) if R.random()<.95 else C(1)); reds=[(C(1,own),red)]
    a=R.random()
    if a<.08: reds.append((C(1,ref(8)),I(0)))
    elif a<.12: reds.append((C(0,h28(9)),I(0)))
    elif a<.15: reds.append((C(2,C(1,h28(0x5c))),I(0)))
    elif a<.22:
        cr=C(1,h28(R.choice([0x5c,1]))); pr=R.choice([C(0,h28(1)),C(2,cr),C(3,I(0),C(R.randrange(11),cr,C(1))),C(4,C(1,cr)),C(5,I(0),C(0,I(1),cr,C(6)))]); reds=[(pr,red)]
    rg=rng(lo,hi)
    if R.random()<.05: rg=mutate(R,rg)
    tx=C(0,L(*[C(0,a,b) for a,b in ins]),L(),L(*outs),I(200_000),M(),L(),M(),rg,L(*[h28(s) for s in sg]),M(*reds),M(),B(b"\x09"*32),M(),L(),C(1),C(1))
    return C(0,tx,red,pr)
def rules(c):
    """What the brief promises, strictly, spending only. None when the context isn't one the ledger could make for it."""
    f=lambda d,i:d[1][1][i]
    try:
        tx,red,pr=c[1][1]; T=tx[1][1]
        if pr[1][0]!=1: return False
        if f(pr,1)[1][0]!=0: return False
        d=f(f(pr,1),0); 
        if d[0]!="C" or d[1][0]!=0 or len(d[1][1])!=2 or f(d,0)[0]!="B" or f(d,1)[0]!="I" or red[0]!="I": return False
        if not T[8][1] or T[8][1][0]!=f(d,0) or len(T[9][1])!=1: return False
        ins=T[0][1]; p=max(red[1],0)
        if p<len(ins):
            o=T[2][1][0]; cr=f(f(o,0),0)
            return f(ins[p],0)==f(pr,0) and f(o,1)==f(f(ins[p],1),1) and cr[1][0]==0 and f(cr,0)!=f(d,0)
        lo=f(f(T[7],0),0); return lo[1][0]==1 and f(lo,0)[1]>f(d,1)[1]
    except (IndexError,TypeError,KeyError): return False
if __name__=="__main__":
    n,seed=int(sys.argv[1]),int(sys.argv[2]); R=random.Random(seed); yes=0; dif={}; loose={}; tight={}; ak=bad=0
    for i in range(n):
        c=gen(R); a,b,s=ok(R_,c),ok(K_,c),rules(c); yes+=s
        if a!=b: dif.setdefault((a,b),[]).append(c)
        if (a or b) and not s: loose.setdefault((a,b),[]).append(c)
        if s and not (a and b): tight.setdefault((a,b),[]).append(c)
        if i%200==0:
            for nm,want in (('r',a),('k',b)):
                g,r=aiken(nm,c); ak+=1
                if g!=want: bad+=1; bad<4 and print("aiken disagrees",nm,want,g,(r.stdout+r.stderr)[:300])
    def why(c):
        f=lambda d,i:d[1][1][i]; pr=f(c,2); d=f(f(pr,1),0); T=f(c,0)[1][1]
        if d[0]!="C" or d[1][0]!=0 or len(d[1][1])!=2 or f(d,1)[0]!="I": return "datum malformed"
        a=f(T[2][1][0],0) if T[2][1] else None
        return "other: "+str((f(c,1),a,T[7]))[:400]
    from collections import Counter
    print(f"{n} cases, {yes} allowed by the rules; readable vs compact differ: { {k:len(v) for k,v in dif.items()} }; Aiken evaluator {ak} runs, {bad} disagreements")
    print("looser than the rules:",{k:Counter(map(why,v)).most_common(6) for k,v in loose.items()})
    def possible(c):
        """Could the ledger produce the first output's address? A credential is tag 0 or 1 around 28 bytes."""
        try:
            cr=c[1][1][0][1][1][2][1][0][1][1][0][1][1][0]; return cr[0]=="C" and cr[1][0] in (0,1) and len(cr[1][1])==1 and cr[1][1][0][0]=="B"
        except (IndexError,TypeError,KeyError): return False
    for nm,g in (("differ",dif),("rules allow, a form refuses",tight)):
        for k,v in g.items():
            p=[c for c in v if possible(c)]; print(nm,k,len(v),"of which the ledger could produce:",len(p))
            for c in p[:4]: print("   ",str(c)[:3000])
