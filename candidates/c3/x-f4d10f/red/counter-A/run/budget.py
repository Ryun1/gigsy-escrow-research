"""budget.py: allowed transactions of growing size, reference and ours; size is an estimate of the transaction's own bytes (inputs 36, outputs as the ledger writes them, datums, redeemer, 160 of overhead with one signature)."""
import sys; from attack import *
REFP=Program(R/"lab/c3/work/counter.ref.hex"); OURS=Program(HERE.parent/"counter-A.hex"); W=open(HERE/"cases.budget.txt","w"); LM,LU=14_000_000,10**10
def ans(p,c):
    x=run(p.f,c); return units(x) if x is not None else None
me=ref(100); Q=2*10**6; d=I(4); A=scr(OWN); AS=scr(OWN,SK("s")); mine=(C(1,me),I(0)); worst=[0,0,0,0]; n=0; bad=0
def vsz(v):
    s=sum(1+(3 if len(m.v)>23 else 1)+(28 if p.v else 0)+sum(1+len(t.v)+(1 if len(t.v)>23 else 0)+len(cbor(q)) for t,q in m.v) for p,m in v.v); return s
def osz(o):
    a,v,dt,rs=o.v[1]; st=a.v[1][1]; z=4+29+(28 if st.v[0]==0 else 0)+vsz(v); 
    if dt.v[0]==1: z+=35
    if dt.v[0]==2: z+=6+len(cbor(dt.v[1][0]))
    return z+(40 if rs.v[0]==0 else 0)
def tx(ins,outs,red=I(0),**kw):
    dd=next(o for q,o in ins if q is me).v[1][2].v[1][0]
    ins=sorted(ins,key=lambda x:(x[0].v[1][0].v,x[0].v[1][1].v)); f=dict(ref=L([]),mint=M([]),certs=L([]),wd=M([]),sig=L([]),dats=M([]),votes=M([]),props=L([])); f.update(kw)
    return C(0,C(0,L([C(0,*i) for i in ins]),f["ref"],L(outs),I(300000),f["mint"],f["certs"],f["wd"],C(0,C(0,C(0),C(1)),C(0,C(2),C(1))),f["sig"],M([(C(1,me),red)]),f["dats"],B(h32("tx")),f["votes"],f["props"],NO,NO),red,C(1,me,some(dd))),160+36*(len(ins)+len(f["ref"].v))+sum(map(osz,outs))+len(cbor(red))+len(cbor(f["mint"]))+len(cbor(f["certs"]))+len(cbor(f["wd"]))+30*len(f["sig"].v)
def show(name,t,quiet=False):
    global n,bad
    c,size=t; a,b=ans(REFP,c),ans(OURS,c); n+=1
    if a is None or b is None: bad+=1; print("REFUSED",name,size,a,b); return
    W.write(f"budget {name.replace(' ','_')} {a[0]} {a[1]} {b[0]} {b[1]} {cbor(c).hex()}\n"); worse=b[0]>a[0] or b[1]>a[1]; bad+=worse
    if size<=16384:
        worst[0]=max(worst[0],a[0]/LM); worst[1]=max(worst[1],a[1]/LU); worst[2]=max(worst[2],b[0]/LM); worst[3]=max(worst[3],b[1]/LU)
    if worse or not quiet: print(f"{name:52}{size:7} bytes  reference {a[0]/LM:6.1%} {a[1]/LU:6.1%}  ours {b[0]/LM:6.1%} {b[1]/LU:6.1%}",("DEARER " if worse else "")+("" if size<=16384 else "too large for the ledger"),flush=True)
w=lambda k,o=None,b=1:[(C(0,B(bytes([b])+i.to_bytes(31,"big")),I(0)),o or out(key("w"),val(Q))) for i in range(k)]
own=lambda v=val(Q),a=A,dd=d,rs=NO:(me,out(a,v,C(2,dd),rs)); G=lambda v=val(Q),a=A,dd=d:out(a,v,C(2,I(dd.v+1)))
nm=lambda i:i.to_bytes(1,"big") if i<256 else (i-256).to_bytes(2,"big"); many=lambda k,p=P0:[(p,nm(i),1) for i in range(k)]; pols=lambda k:[(i.to_bytes(2,"big")*14,b"",1) for i in range(1,k+1)]
E1=val(10**6); far=[("another script",scr(h28("o"))),("a wallet",key("w")),("our script, no staking part",A),("the same length, staked",scr(OWN,SK("t"))),("a key like our hash, staked",C(0,C(0,B(OWN)),SK("s")))]
for t,a in far:
    mineA=AS if t.startswith(("our","the same","a key")) else A
    k=(16384-450)//osz(out(a,E1))
    for q in (0,1,2,5,20,100,k):
        for place in (0,1,2):
            o=[out(a,E1)]*q; o.insert((0,q//2,q)[place],G(a=mineA)); show(f"{q} outputs, {t}, ours {('first','middle','last')[place]}",tx([own(a=mineA)]+w(1,b=200),o),q<k)
for q in (1,2,10,100,430):
    for b,p in ((1,"last"),(200,"first")): show(f"{q} other inputs, ours {p}",tx([own()]+w(q,b=b),[G()]),q<430)
    show(f"{q} other inputs of the same transaction",tx([(ref(100,i+1),out(key('w'),val(Q))) for i in range(q)]+[own()],[G()]),q<430)
    show(f"{q} other inputs of our script's other addresses",tx([own()]+w(q,out(key('w',SK('s')),val(Q,many(100)),C(2,L([I(5)]*50)),some(B(P3)))),[G()]),q<430)
for i,o in ((100,300),(200,200),(300,100)): show(f"{i} inputs and {o} outputs",tx([own()]+w(i),[out(key('w'),E1)]*o+[G()]))
for k in (1,10,100,1000,1240): v=val(Q,many(k)); show(f"our value, {k} names",tx([own(v)]+w(1),[G(v)]))
for k in (1,10,100,145): v=val(Q,pols(k)); show(f"our value, {k} policies",tx([own(v)]+w(1),[G(v)]))
v=val(Q,many(1000)); show("our value of 1000 names, 280 outputs too",tx([own(v)]+w(1),[out(key('w'),E1)]*280+[G(v)])); show("our value of 1000 names, 280 inputs too",tx([own(v)]+w(280),[G(v)]))
v=val(Q,many(600)); show("our value and two others of 600 names",tx([own(v)]+w(2,out(key('w'),v)),[out(key('w'),v)]*2+[G(v)]))
for b in (64,1000,8000,60000,120000): show(f"a count of {b} bits",tx([own(dd=I((1<<b)-1))]+w(1),[G(dd=I((1<<b)-1))])); show(f"minus a count of {b} bits",tx([own(dd=I(-(1<<b)))]+w(1),[G(dd=I(-(1<<b)))]))
show("a count of 40000 bits, 200 outputs, 90 inputs",tx([own(dd=I(1<<40000))]+w(90),[out(key('w'),E1)]*200+[G(dd=I(1<<40000))]))
for t,r in (("bytes",B(b"x"*15000)),("a list",L([I(0)]*15000)),("nested records",(lambda f:f(f,1500))(lambda f,n:C(0,f(f,n-1)) if n else I(0))),("a map",M([(I(i),I(0)) for i in range(4000)]))): show(f"redeemer: {t}",tx([own()]+w(1),[G()],r))
big=C(2,L([C(0,I(i),B(b"x"*40)) for i in range(280)])); show("others hold a large datum",tx([own()]+w(1),[out(key('w'),E1,big),G()])); show("300 coins with a large datum come in",tx([own()]+w(300,out(key('w'),val(Q),big)),[G()]))
show("420 reference inputs",tx([own()]+w(1),[G()],ref=L([C(0,*x) for x in w(420,out(A,val(Q),C(2,d)),b=3)])))
show("mint of 1200 names",tx([own()]+w(1),[G()],mint=M([(B(P0),M([(B(nm(i)),I(-1)) for i in range(1200)]))])))
show("400 withdrawals",tx([own()]+w(1),[G()],wd=M([(C(0,B(i.to_bytes(28,'big'))),I(1)) for i in range(400)]))); show("400 signers",tx([own()]+w(1),[G()],sig=L([B(i.to_bytes(28,'big')) for i in range(400)])))
show("300 certificates",tx([own()]+w(1),[G()],certs=L([C(1,C(0,B(i.to_bytes(28,'big'))),NO) for i in range(300)])))
import random; r=random.Random(7)
for i in range(400):
    a=r.choice(far)[1]; m_=scr(OWN,SS("s")); v=val(Q,r.choice((many(r.randrange(60)),pols(r.randrange(20))))); dd=I(r.choice((-1,1))*r.getrandbits(r.choice((3,64,200,3000)))); o=[out(r.choice(far)[1],val(r.randrange(10**6,10**9),many(r.randrange(5))),r.choice((C(0),C(2,I(1)),C(1,B(h32("a"))))),r.choice((NO,NO,some(B(P3))))) for _ in range(r.randrange(120))]; o.insert(r.randrange(len(o)+1),G(v,m_,dd))
    show("random",tx([own(v,m_,dd)]+w(r.randrange(100),b=r.choice((1,200))),o),True)
print(n,"transactions,",bad,"dearer or refused; most within the ledger's size, of 14M mem and 10G cpu: reference {:.1%} {:.1%}, ours {:.1%} {:.1%}".format(*worst))
