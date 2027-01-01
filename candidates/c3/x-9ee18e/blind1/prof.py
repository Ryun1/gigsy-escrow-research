import sys
sys.path.insert(0,'/Users/xxxx/auto-research/gigsy-escrow-research/lab')
import uplc
f=open('/Users/xxxx/auto-research/gigsy-escrow-research/lab/c3/work/two-of-three.cases')
n,g,s=map(int,f.readline().split()); O=[]
for _ in range(n):
    p=f.readline().split()
    k=p[0]
    if k=='B': O.append(('B',bytes.fromhex(p[1]) if len(p)>1 else b''))
    elif k=='I': O.append(('I',int(p[1])))
    elif k=='C': O.append(('C',(int(p[1]),[O[int(i)] for i in p[2:]])))
    elif k=='L': O.append(('L',[O[int(i)] for i in p[1:]]))
    else: q=[O[int(i)] for i in p[1:]]; O.append(('M',list(zip(q[::2],q[1::2]))))
G=[]
for _ in range(s):
    p=f.readline().split(); G.append(O[int(p[1])])
for c in G:
    tx=c[1][1][0]; info=c[1][1][2]; K=info[1][1][1][1][1][0][1]
    S=tx[1][1][8][1]
    if len(sys.argv)<2: print([K.index(x) for x in S],[k[1].hex()[:4] for k in K])
for a in sys.argv[1:]:
    t=uplc.parse(open(a+'.src').read()); tot={}; T=0;st=0
    for c in G:
        p={}; r=uplc.evaluate(t,c,p); st+=r[3]; T+=r[1]*.0577+r[2]*.0000721
        for k,v in p.items(): tot[k]=tot.get(k,0)+v
    b=uplc.bits(t); print(a,b,'run %.1f steps %.1f price %.1f'%(T/3,st/3,T/3+b*5.5), {k:round(v/3/(6.9236 if k in('var','lam','app','case','force','builtin','con') else 1),2) for k,v in tot.items()})
