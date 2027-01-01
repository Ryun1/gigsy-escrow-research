"""ours.hex against b1.hex on shapes the judge doesn't make: every purpose tag, odd datums, no signers, many signers"""
import json,sys,itertools
sys.path[:0]=['lab/r2','lab']
import engine
from engine import D,uncbor
C=lambda t,*f:D("C",(t,list(f)));I=lambda n:D("I",n);B=lambda b:D("B",b);Ls=lambda x:D("L",list(x));M=lambda *x:D("M",list(x))
d=json.load(open('lab/c3/work/owner.json'))
ref=engine.Program('candidates/c3/owner/ours.hex'); new=engine.Program(sys.argv[1])
def ok(p,c):
    try:return engine.run(p.f,c) is not None
    except engine.Over:return 'over'
ctx=uncbor(bytes.fromhex([r for r in d['rows'] if r['scored']][0]['runs'][0])); tx,red,info=ctx.v[1]; own=info.v[1][0]
ks=[B(bytes([i])*28) for i in range(1,8)]
def mk(sig,info,rd=red):
    f=list(tx.v[1]); f[8]=Ls(sig); return C(0,D("C",(0,f)),rd,info)
k=ks[2]; n=bad=yes=0
datums=[C(0,k),C(1),C(0,B(b"")),C(0,I(3)),C(0,C(0,k)),C(0,Ls([k])),C(0,M((k,k))),C(0,B(k.v[:27])),C(0,B(k.v+b"\0"))]
infos=[C(1,own,x) for x in datums]+[C(0,k),C(0,B(b"")),C(2,C(1,k)),C(2,C(0,k)),C(4,C(0,C(1,k))),C(4,C(2,k)),C(4,C(1,C(1,k)))]
infos+=[C(3,I(i),C(t,*f)) for i in (0,1,3) for t in range(11) for f in ([C(1,k),C(1)],[k,k],[k,I(5)],[C(0,k),C(0,k)])]+[C(5,I(i),C(0,x,C(0,k),k)) for i in (0,1) for x in (I(10),I(0))]
sigs=[ks[:j] for j in range(8)]+[ks[3:],[k],ks[2:5]]+[[x for x in ks if x is not k]]
for s,i,rd in itertools.product(sigs,infos,(red,C(1),I(-1),B(k.v),k,Ls([]),M(),C(0,k))):
    c=mk(s,i,rd); a,b=ok(ref,c),ok(new,c); n+=1; yes+=a is True; bad+=a!=b
    if a!=b and bad<5: print('DIFFERS',i,a,b)
print(n,'cases,',yes,'opened by ours.hex,',bad,'differences')
for m in (100,300,600,1200):
    s=[B(j.to_bytes(28,'big')) for j in range(m)]; r=engine.run(new.f,mk(s,C(1,own,C(0,s[-1])))); print(m,'signers, owner last:',r)
