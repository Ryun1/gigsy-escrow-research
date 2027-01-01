import sys
R='/Users/xxxx/auto-research/gigsy-escrow-research/'
sys.path[:0]=[R+'lab/r2',R+'lab/c3',R+'lab']
import engine
from engine import D
L=open(R+'lab/c3/work/escrow.cases').read().split('\n')
no,ng,n=map(int,L[0].split());O=[]
for l in L[1:1+no]:
    p=l.split()
    k=p[0]
    if k=='B': O.append(D('B',bytes.fromhex(p[1]) if len(p)>1 else b''))
    elif k=='I': O.append(D('I',int(p[1])))
    elif k=='C': O.append(D('C',(int(p[1]),[O[int(x)] for x in p[2:]])))
    elif k=='L': O.append(D('L',[O[int(x)] for x in p[1:]]))
    else: a=[O[int(x)] for x in p[1:]]; O.append(D('M',list(zip(a[::2],a[1::2]))))
prog=engine.Program(sys.argv[1]);w=0
for l in L[1+no:1+no+ng]:
    p=list(map(int,l.split()))
    g=True
    for c in p[1:]:
        try: g=g and engine.run(prog.f,O[c]) is not None
        except Exception as e: g=False
    if g!=bool(p[0]):
        w+=1
        if w<3:
          for c in p[1:]:
            tx,red,info=O[c].v[1];print(p[0],g,"time",engine.cbor(tx.v[1][7]).hex(),"outs",engine.cbor(tx.v[1][2]).hex(),"reds",engine.cbor(tx.v[1][9]).hex(),"sigs",engine.cbor(tx.v[1][8]).hex(),"\n",engine.cbor(red).hex()[:200],engine.cbor(info).hex())
print(w,'wrong of',ng)
