"""purposes.py FILE.hex: does it open for a purpose other than a spend? Every certificate, vote, proposal, mint and withdrawal shape of Plutus V3, with every bytes field set to a signer's key."""
import json,sys; sys.path[:0]=['lab/r2','lab']
import engine; from engine import D,uncbor
C=lambda t,*f:D("C",(t,list(f)));I=lambda n:D("I",n)
d=json.load(open('lab/c3/work/owner.json')); p=engine.Program(sys.argv[1])
c=uncbor(bytes.fromhex([r for r in d['rows'] if r['scored']][0]['runs'][0])); tx,red,info=c.v[1]
k=tx.v[1][8].v[0]; cr=[C(0,k),C(1,k)]; dr=[C(0,x) for x in cr]+[C(1),C(2)]; de=[C(0,k),C(1,dr[0]),C(2,k,dr[1])]; dep=C(0,I(5)); none=C(1)
certs={'any credential':[y for x in cr for y in ([C(0,x,dep),C(0,x,none),C(1,x,dep),C(1,x,none)]+[C(2,x,e) for e in de]+[C(3,x,e,I(5)) for e in de]+[C(4,x,I(5)),C(5,x),C(6,x,I(5)),C(9,x,cr[0]),C(9,x,cr[1]),C(10,x)])],
 'pool (no script can witness it)':[C(7,k,k),C(8,k,I(5))]}
sh={'mint':[C(0,k)],'withdraw':[C(2,x) for x in cr],'vote':[C(4,v) for v in [C(0,x) for x in cr]+[C(1,x) for x in cr]+[C(2,k)]],
 'propose':[C(5,I(i),C(0,I(x),a,C(6))) for i in (0,1) for x in (0,5) for a in cr]}
for n,l in certs.items(): sh['certificate, '+n]=[C(3,I(i),y) for i in (0,1,5) for y in l]
for n,l in sh.items(): print(f'{n:45}{len(l):4} shapes, opens for', sum(engine.run(p.f,C(0,tx,r,i)) is not None for i in l for r in (red,k,C(0,k),i)))
print('the real spend opens:',engine.run(p.f,c) is not None)
