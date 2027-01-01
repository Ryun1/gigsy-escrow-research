"""fair.py FILE.src..: every order of the 3 keys x every sorted list of up to 5 signers out of 3 keys and 4 strangers:
wrong answers, and the dearest accepted run against the ledger's budget (16.5M mem, 10G cpu). Refused = fails or passes 0.8M mem in the small cases (stricter than the ledger's budget), so nothing right may be near that.
Then one bigger case: strangers before, between and after the two signers, N in all."""
import sys, itertools; from pathlib import Path
R=Path(__file__).resolve().parents[4]; sys.path[:0]=[str(R/'lab/r2'),str(R/'lab')]
import engine as E, uplc
sys.setrecursionlimit(200000)
B=lambda i:E.D('B',bytes([i])*28); C=lambda t,*f:E.D('C',(t,list(f))); L=lambda *x:E.D('L',list(x)); I=lambda n:E.D('I',n); M=E.D('M',[])
def ctx(keys,sig):
    tx=C(0,L(),L(),L(),I(1),M,L(),M,I(0),L(*map(B,sig)),M,M,B(9),M,L(),I(0),I(0))
    return C(0,tx,I(0),C(1,I(0),C(0,L(*map(B,keys)))))
class Stop(Exception): pass
def go(t,c):
    r=uplc_run(t,c); return r
def uplc_run(f,c):
    try: r=E.run(f,c)
    except E.Over: return None
    if r is None: return None
    m,u=r>>60,r&E.MEM-1
    return (m,u)
if __name__=='__main__':
    for p in sys.argv[1:]:
        f=E.comp(uplc.parse(Path(p).read_text())); E.LIMIT[0]=800_000*E.MEM; bad=[0,0]; top=(0,0); n=0; ex=None
        for ks in itertools.permutations((20,40,60)):
            for k in range(0,6):
                for s in itertools.combinations((10,20,30,40,50,60,70),k):
                    n+=1; w=len(set(s)&{20,40,60})>=2; r=go(f,ctx(ks,s)); g=r is not None and r[0]<=16.5e6 and r[1]<=10e9
                    if g!=w: bad[w]+=1; ex=ex or (ks,s)
                    if g and w: top=max(top,r)
        big=[]; E.LIMIT[0]=17_000_000*E.MEM
        for N in (30,100):
            w=(0,0)
            for ks in itertools.permutations((50,120,190)):
                for two in itertools.combinations((50,120,190),2):
                    st=[i for i in range(1,250) if i not in(50,120,190)]; st=st[::len(st)//N][:N]
                    r=go(f,ctx(ks,sorted(st+list(two)))); w=max(w,r or (99e9,0))
            big.append(f'{N} strangers mem {w[0]/1e6:.2f}M cpu {w[1]/1e9:.2f}G')
        print(f'{Path(p).name:26} {n} cases: lets out {bad[0]}, refuses {bad[1]}; dearest right mem {top[0]/1e6:.3f}M | '+'; '.join(big),ex or '')
