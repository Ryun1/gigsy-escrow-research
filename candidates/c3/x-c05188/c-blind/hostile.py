"""hostile.py FILE.src..  hand-made transactions, our answer against the reference program (lab/c3/work/counter.ref.hex)"""
import sys, itertools
from prof import C, tup
import uplc, engine
ref=engine.Program("/Users/xxxx/auto-research/gigsy-escrow-research/lab/c3/work/counter.ref.hex")
c=lambda t,*f:("C",(t,list(f))); I=lambda n:("I",n); B=lambda b:("B",b); L=lambda *x:("L",list(x)); M=lambda *x:("M",list(x))
g=C[1]; tx=g[1][1][0][1][1]; info=g[1][1][2]; own=info[1][1][0]; i1,i2=tx[0][1]; o1,o2=tx[2][1]
addr,val=i1[1][1][1][1][1][:2]; none=c(1); H=B(b"\x07"*32); ada=lambda n:M((B(b""),M((B(b""),I(n)))))
def ctx(ins,outs,d,red=None,purpose=None,own=own):
    t=list(tx); t[0]=L(*ins); t[2]=L(*outs)
    if red is not None: t[9]=M(*red)
    return c(0,c(0,*t),I(0),purpose or c(1,own,d))
inp=lambda d,a=addr,v=val,r=own:c(0,r,c(0,a,v,d,none)); out=lambda d,a=addr,v=val,s=none:c(0,a,v,d,s)
some=lambda n:c(0,I(n)); inl=lambda n:c(2,I(n)); R=(c(1,own),I(0)); R2=(c(1,c(0,B(b"\x02"*32),I(1))),I(0))
stk=c(0,addr[1][1][0],c(0,c(0,c(0,B(b"\x05"*28)))))
T={}
for n in (0,41,-1,-2,2**64-1,2**64,-2**70,10**30):
    T[f"ok {n}"]=ctx([i1,i2],[out(inl(n+1)),o2],some(n)); T[f"same {n}"]=ctx([i1,i2],[out(inl(n)),o2],some(n)); T[f"two more {n}"]=ctx([i1,i2],[out(inl(n+2)),o2],some(n)); T[f"far {n}"]=ctx([i1,i2],[out(inl(n+1+2**64)),o2],some(n))
T["hash-locked input"]=ctx([inp(c(1,H)),i2],[out(inl(42)),o2],some(41))
T["reference script on next"]=ctx([i1,i2],[out(inl(42),s=c(0,B(b"\1"*28))),o2],some(41))
T["own input last"]=ctx([i2,i2,i1],[o2,o2,out(inl(42))],some(41))
T["no output"]=ctx([i1,i2],[],some(41)); T["no own output"]=ctx([i1,i2],[o2,o2],some(41)); T["no own output, own last"]=ctx([i2,i1],[o2],some(41))
for k,x in dict(same=out(inl(42)),less=out(inl(42),v=ada(5)),nodatum=out(c(0)),hashed=out(c(1,H)),val2=out(inl(43))).items():
    T["second own output after, "+k]=ctx([i1,i2],[out(inl(42)),o2,x],some(41)); T["second own output before, "+k]=ctx([i1,i2],[x,out(inl(42)),o2],some(41)); T["three, "+k]=ctx([i1,i2],[x,out(inl(42)),x],some(41)); T["only "+k]=ctx([i1,i2],[x,o2],some(41))
T["staked output only"]=ctx([i1],[out(inl(42),a=stk)],some(41)); T["staked output beside"]=ctx([i1],[out(inl(42),a=stk),out(inl(42))],some(41))
T["two scripts"]=ctx([i1,i2],[out(inl(42)),o2],some(41),red=[R,R2]); T["two scripts, own second"]=ctx([i1,i2],[out(inl(42)),o2],some(41),red=[R2,R]); T["three scripts"]=ctx([i1,i2],[out(inl(42)),o2],some(41),red=[R,R2,R2])
T["no datum"]=ctx([i1,i2],[out(inl(42)),o2],none); T["datum of bytes on next"]=ctx([i1,i2],[out(c(2,B(b"*"))),o2],some(41)); T["datum of a record on next"]=ctx([i1,i2],[out(c(2,some(42))),o2],some(41))
cred=addr[1][1][0]; cert=[c(0,cred,none),c(1,cred,none),c(2,cred,c(2)),c(4,cred,I(5)),c(6,cred,I(5)),c(7,B(b"\1"*28),B(b"\2"*32)),c(8,B(b"\1"*28),I(9)),c(9,cred,cred),c(10,cred)]
P=[c(0,B(b"\1"*28)),c(2,cred)]+[c(3,I(0),x) for x in cert]+[c(4,c(0,cred)),c(4,c(1,cred)),c(4,c(2,B(b"\1"*28)))]+[c(5,I(0),c(0,I(n),cred,c(6))) for n in (0,41,42)]
for j,p in enumerate(P):
    for k,outs in dict(a=[o1,o2],b=[],c=[out(inl(42)),o2]).items(): T[f"purpose {j}{k}"]=ctx([i1,i2],outs,None,purpose=p,red=[(p,I(0))]); T[f"purpose {j}{k} no inputs"]=ctx([],outs,None,purpose=p,red=[(p,I(0))])
for f in sys.argv[1:]:
    t=uplc.parse(open(f).read()); bad=yes=0
    for k,x in T.items():
        want=engine.run(ref.f,engine.from_tuple(x)) is not None
        try: got=uplc.evaluate(t,x)[0]==("unit",())
        except uplc.Fail: got=False
        yes+=want
        if got!=want: bad+=1; print(f,"DIFFERENT",k,"reference",want,"ours",got)
    print(f"{f}: {len(T)} hand-made, {yes} allowed by the reference, {bad} different")
