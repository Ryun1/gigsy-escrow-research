"""outs.py FILE..: 0 to 3 outputs at our address among 0 to 3 others, in every order, right and wrong ones, against the rule worked out here"""
import sys, itertools
from pathlib import Path
R=Path(__file__).resolve().parents[4]; sys.path[:0]=[str(R/'lab'),str(R/'candidates/c3/x-9ee18e/count')]
import uplc; from prof import cases
s,G=cases(); ctx=G[0][1][0]
C=lambda t,*f:('C',(t,list(f)))
tx,red,info=ctx[1][1]; f=tx[1][1]; outs=f[2][1]; ours,other=outs[0],outs[1]
n=info[1][1][1][1][1][0][1]
a,v,d,sc=ours[1][1]
dat=lambda k:C(2,('I',k))
good=ours; w1=C(0,a,v,dat(n),sc); w2=C(0,a,other[1][1][1],d,sc); w3=C(0,a,v,C(0),sc); w4=C(0,a,v,C(1,('B',b'h'*32)),sc)
assert d==dat(n+1) and v!=other[1][1][1] and a!=other[1][1][0]
kinds={'G':good,'o':other,'n':w1,'v':w2,'0':w3,'h':w4}
mine=set('Gnv0h')
def seqs():
    for L in range(0,6):
        for q in itertools.product('Go',repeat=L): yield q
    for L in range(1,4):
        for q in itertools.product('Gonv0h',repeat=L): yield q
for p in sys.argv[1:]:
    t=uplc.parse(Path(p).read_text()); bad=[]; N=0; per={}
    for q in sorted(set(seqs())):
        g=list(f); g[2]=('L',[kinds[c] for c in q]); c=('C',(0,[('C',(0,g)),red,info]))
        want=[x for x in q if x in mine]==['G']
        try: got=uplc.evaluate(t,c)[0]==('unit',())
        except uplc.Fail: got=False
        N+=1; m=sum(x in mine for x in q); per[m]=per.get(m,0)+1
        if got!=want: bad.append(''.join(q))
    print(Path(p).name,'wrong',len(bad),'of',N,'by number at our address',per,bad[:5])
