"""solve.py: trades (something given, something taken) of the counts that would win: at most 5 parts, none of which has room for one more cost.
part: bits, lovelace to run if it runs once on the scored transactions (step 6.924)"""
import itertools
s=6.924
P=dict(V=(16,2*s),L=(4,s),C1=(2,0),C2=(-1,-s),H=(19,3*s+7.84),T=(19,3*s+7.73),D=(19,3*s+8.65),E=(7,0))
N=list(P); COST=[(1,)*8 if 0 else tuple((-1 if n=='C2' else 1) if n==m else 0 for n in N) for m in N if m!='E']
T={'time-lock 4,996':(4,-0.65),'time-lock tl-fA (693)':(2,-8.75),'time-lock-704':(-1,0.9),'swap 6,230':(0,-0.19),'swap 6,230, a whole byte':(-8,43.8),'shop, real bits, no byte':(3,-0.69),'shop, real bits, a byte (best filling)':(-2,43.3)}
def vecs(m):
    def go(i,left):
        if i==len(N): yield (); return
        for x in range(-min(2,left),min(2,left)+1):
            for r in go(i+1,left-abs(x)): yield (x,*r)
    return list(go(0,m))
A=[(v,sum(x*P[n][0] for x,n in zip(v,N)),sum(x*P[n][1] for x,n in zip(v,N))) for v in vecs(5)]
for t,(b,r) in T.items():
    win=lambda db,dr: db<=b and dr<=r
    out=[]
    for v,db,dr in A:
        if not win(db,dr) or v[-1]>0: continue
        if any(win(db+sum(x*P[n][0] for x,n in zip(c,N)),dr+sum(x*P[n][1] for x,n in zip(c,N))) for c in COST): continue
        out.append((sum(map(abs,v)),-dr,v,db,dr))
    out.sort()
    print(f'\n## {t}: bits at most {b:+d}, run at most {r:+.2f}: {len(out)} tight trades')
    for k,_,v,db,dr in out[:22]: print(f"{db:+4d} bits {dr:+7.2f}  ",', '.join(f"{x:+d} {n}" for x,n in zip(v,N) if x))
