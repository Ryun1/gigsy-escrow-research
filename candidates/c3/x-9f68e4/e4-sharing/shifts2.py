"""shifts2.py: the moves of 4 (leftover empty lists dropped by the last branch, b87ff1's find) built, the opener written out at the shared start, and all combinations again."""
import subprocess, re, itertools
from shifts import *
b0,a0,p0,n0=split(P3)
def lam(s,k):
    # k of the three leftovers wait for the last branch
    if k>=1: s=s.replace(r"(\ cre dl nil _ ",r"(\ cre dl nil ",1)
    if k>=2: s=s.replace(r"(\ cre dl nil ",r"(\ cre dl ",1)
    if k>=3: s=s.replace(r"(\ own opt _ ",r"(\ own opt ",1)
    return s.replace("error unit)","error (\\ "+"_ "*k+"unit))",1)
X={f'lam{k}':lam(P3,k) for k in (1,2,3)}
S=r"[O (\ w "; CTT="(case tag red rg)"
i=P3.index(S+"(case [(case tag"); j=P3.index(" "+CTT+"]",i)
X['start-by-drop']=P3[:i]+f"(case (case [#unConstrData {CTT}] #dropList) (\\ w "+P3[i+len(S):j]+")"+P3[j+len(CTT)+2:]
res={}
base=2000.28
for n,s in X.items():
    f=D/'shifts'/f'{n}.src'; f.write_text(s+'\n'); b,a,p,t=split(s)
    r=subprocess.run(['lab/c3/moves.sh','escrow',str(f),'--check'],cwd=D.parents[3],capture_output=True,text=True).stdout
    m=re.search(r'approx ([\d.]+) (\d+) bits \| (\d+) of',r); run=float(m[1])-44*(int(m[2])//8+3)-base
    res[n]=(b-b0,a-a0,run); print(f"{n:14s} before {b-b0:+4d} after {a-a0:+4d} real {b-b0+a-a0:+3d} padding {p} total {t} run {run:+7.2f} wrong {m[3]}")
T={'c-by-O':(-12,12,61.4),'dl-case':(7,0,-.46),'s8-form':(-107,108,-3.46),'s8-eq-swap':(-12,12,0),'opt-by-head':(-17,30,21.7),'name-E':(-22,27,13.85),'O-sndPair':(0,-3,84.6),'outs-tail':(0,13,10.8),**res}
def names(pre,uses_b,uses_a,db,da,save,run): return {f'{pre}{i}{j}':(db-save*i,da-save*j,run) for i in range(uses_b+1) for j in range(uses_a+1) if i+j}
H=names('H',3,3,8,15,3,-6.9); N=names('N',2,1,8,19,7,20.8)
out=[]
for r in range(0,5):
    for c in itertools.combinations(T,r):
        if sum(x.startswith('lam') for x in c)>1 or ('s8-eq-swap' in c and 's8-form' not in c): continue
        for h in [None,*H]:
            for nn in [None,*N]:
                if h and nn: continue
                v=[T[x] for x in c]+([H[h]] if h else [])+([N[nn]] if nn else [])
                db=sum(x[0] for x in v); da=sum(x[1] for x in v); ru=sum(x[2] for x in v)
                out.append((n0-p0+db+da+(p0-db)%8,round(ru,1),(*c,h,nn)))
out.sort(key=lambda x:(x[0],x[1]))
print(len(out),'combinations')
print('least size, any run:'); [print(' ',*x) for x in out[:4]]
print('least size within +16.2:'); [print(' ',*x) for x in [y for y in out if y[1]<=16.2][:6]]
lim={1479:60.2,1487:16.2,1495:-27.8,1503:-71.8}
print('wins:',[x for x in out if any(x[0]<=k and x[1]<=v for k,v in lim.items())][:5])
print('cheapest by adding up:'); [print(' ',round(q,2),x) for q,x in sorted(((44*(x[0]//8+3)+base+x[1],x) for x in out),key=lambda q:q[0])[:8]]
