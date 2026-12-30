"""fuzz2.py FILE [N] [SEED]: the Round 2 design against its readable Aiken version (ref.hex).  --dump OUT N SEED writes cases for the optimiser."""
import sys, random; sys.path[:0]=['candidates/round2','lab']
from price import *
OWN=ref(5); SCR=lambda b:C(1,h28(b)); KEY=lambda b:C(0,h28(b)); A=lambda cr,st=None:C(0,cr,C(1) if st is None else C(0,C(0,st)))
TOK=[(bytes([0xab])*28,b"tok",5)]
def ok(t,c):
    try: return uplc.evaluate(t,c)[0]==("unit",())
    except uplc.Fail: return False
def gen(R,wild=0.35):
    w=lambda p=wild:R.random()<p*0.4
    pos=R.choice([1,8]); lock=R.choice([2,100,100,7000])*ADA; tok=TOK if R.random()<.25 else None; v=value(lock,tok)
    creator=1 if not w() else R.choice([2,3]); d=C(0,h28(creator),I(DEADLINE))
    if w(): d=R.choice([C(1,h28(1),I(DEADLINE)),C(0,h28(1),I(DEADLINE),I(0)),C(0,h28(1)),C(0,I(0),h28(1)),I(0),C(0),L(h28(1),I(DEADLINE)),C(0,KEY(1),I(DEADLINE)),C(0,h28(1),I(-1)),C(0,h28(1),h28(1))])
    od=C(2,d) if not w() else R.choice([C(0),C(1,B(b"\x07"*32))])
    me=(OWN,C(0,A(SCR(0x5c),KEY(0x33) if w() else None),v,od,C(1))); ins=[me]; rd=[]
    for _ in range(R.choice([0,1,1,1,2,3])): ins.append((ref(R.choice([1,2,3,5,6,7,9]),R.randint(0,2)),C(0,A(R.choice([KEY(1),KEY(1),KEY(2),KEY(3)])),R.choice([v,v,value(77*ADA),value(2*ADA)]),C(0) if R.random()<.8 else od,C(1))))
    scripts=[]
    if w(.9): r_=ref(R.choice([1,4,5,6,9]),R.randint(1,2)); ins.append((r_,C(0,A(SCR(0x5c)),R.choice([v,value(2*ADA),value(7000*ADA)]),C(2,R.choice([d,datum("builder")])),C(1)))); scripts.append(r_)
    if w(.9): r_=ref(R.choice([1,4,6,9]),R.randint(1,2)); ins.append((r_,C(0,A(SCR(0x5d)),R.choice([v,value(2*ADA)]),C(2,d),C(1)))); (scripts.append(r_) if R.random()<.7 else None)
    ins=sorted({repr(a):(a,b) for a,b in ins}.values(),key=lambda p:(p[0][1][1][0][1],p[0][1][1][1][1])); ix=[a for a,_ in ins].index(OWN); n=len(ins)
    if w(.15): ins=[p for p in ins if p[0]!=OWN]
    red=I(ix) if R.random()<.55 else I(R.randrange(n)) if R.random()<.35 else (I(n+R.choice([0,0,1,5])) if R.random()<.8 else R.choice([I(0),I(1),I(-1),I(-7),I(ix+1),C(0,I(ix)),C(1),C(0),L(I(ix)),B(b""),I(2**40),M()]))
    who=R.choice([A(KEY(2),KEY(18)),A(KEY(2)),A(KEY(3))]) if not w() else R.choice([A(KEY(1)),A(KEY(1),KEY(2)),A(SCR(1)),A(SCR(0x5c)),A(SCR(0x5d)),A(KEY(0x5c))])
    pv=v if not w() else R.choice([value(lock-1,tok),value(lock+1,tok),value(lock),value(lock,TOK),value(lock,[(TOK[0][0],b"tok",4)]),value(77*ADA),M()])
    outs=[C(0,who,pv,R.choice([C(0)]*4+[C(2,d),C(1,B(b"\x07"*32)),C(2,OWN)]),C(1) if R.random()<.95 else C(0,h28(7)))]
    for _ in range(R.randint(0,2)): outs.append(C(0,A(R.choice([KEY(1),KEY(3)])),R.choice([v,value(76*ADA)]),C(0),C(1)))
    if w(.5): R.shuffle(outs)
    if w(.1): outs=[]
    sg=sorted({1}) if not w(.6) else sorted(R.sample([1,2,3,0],R.randint(0,3)))
    lo,hi=R.choice([(None,None),(None,None),(DEADLINE-HOUR,DEADLINE),(DEADLINE+1000,None),(DEADLINE+1,None),(DEADLINE+5*HOUR,DEADLINE+9*HOUR),(DEADLINE,None),(DEADLINE-1,None),(None,DEADLINE)])
    rg=rng(lo,hi)
    if w(.1): rg=C(0,C(0,C(2),C(1)),C(0,C(2),C(1)))
    pr=C(1,OWN,C(0,d) if not w(.15) else C(1))
    if w(.1): pr=R.choice([C(0,h28(0x5c)),C(2,SCR(0x5c)),C(3,I(0),C(0,SCR(0x5c),C(1))),C(4,C(1,SCR(0x5c))),C(5,I(0),C(0,I(1),SCR(0x5c),C(6))),C(3,I(0),C(9,h28(1),I(0)))])
    rm=[(C(1,a),(red if a==OWN else R.choice([I(0),I(9),C(0)]))) for a in sorted([OWN]+scripts,key=lambda r:(r[1][1][0][1],r[1][1][1][1]))]
    mint=M()
    if w(.3): mint=M((h28(0x21),M((B(b"t"),I(1))))); rm.append((C(0,h28(0x21)),I(0)))
    if w(.05): rm=[]
    tx=C(0,L(*[C(0,a,b) for a,b in ins]),L(*([C(0,ref(61),me[1])] if w() else [])),L(*outs),I(R.choice([155_381,200_000])),mint,L(),M(),rg,L(*[h28(s) for s in sg]),M(*rm),M(),B(b"\x09"*32),M(),L(),C(1),C(1))
    return C(0,tx,red,pr)
if __name__=="__main__":
    if sys.argv[1]=="--dump":
        s=open('candidates/r2-super/dump.py').read().split('def REC')[0].replace('Path(__file__).resolve().parents[2]','Path("candidates/r2-super/dump.py").resolve().parents[2]'); exec(s)
        import os; out_,n,seed=sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); os.makedirs(out_,exist_ok=True); R=random.Random(seed)
        def wr(name,cs):
            G=[it(c) for c in cs]; O.append if 0 else None
            with open(f"{out_}/{name}.txt","w") as f:
                f.write(f"{len(O)} {len(G)}\n")
                for k in O: f.write(k[0]+" "+(k[1].hex() if k[0]=="B" else " ".join(map(str,k[1:])))+"\n")
                for g in G: f.write(f"{g}\n")
            O.clear(); T.clear()
        wr("awards",awards(lambda w,l:out(w,l*ADA),lambda i:I(i)))
        wr("refunds",[tx([out("poster",100*ADA)],I(9),lo=DEADLINE+1000,first=f) for f in (True,False)])
        wr("fuzz",[gen(R) for _ in range(n)]); wr("grid",[gen(R,.8) for _ in range(n)]); sys.exit()
    real=cost.load('candidates/round2/ref.hex'); t=cost.load(sys.argv[1]); n=int(sys.argv[2]) if len(sys.argv)>2 else 4000; R=random.Random(int(sys.argv[3]) if len(sys.argv)>3 else 1)
    y=b=0
    for i in range(n):
        c=gen(R,R.choice([.2,.35,.8])); w,g=ok(real,c),ok(t,c); y+=w; b+=w!=g
        if w!=g and b<6: print("want",w,"got",g,str(c[1][1][1])[:120],'red',c[1][1][1],'purpose',str(c[1][1][2])[:400],'reds',str(c[1][1][0][1][1][9])[:300],'sig',c[1][1][0][1][1][8])
    print(f"{sys.argv[1].split('/')[-1]}: {n} transactions, {y} allowed, {b} differences")
