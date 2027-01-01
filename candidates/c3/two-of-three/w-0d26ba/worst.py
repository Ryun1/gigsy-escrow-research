"""worst.py FILE.hex..: like slope.py, but with the other signers in every place: before the first key that signs (A), between the two (B), after them (C).
Costs are measured with the engine at 0 and 100 extra signers in each place, for all 6 orders of the datum and all 3 missing keys, then every batch that the ledger's size allows is tried."""
import sys, json, tempfile, itertools; from pathlib import Path
R=Path(__file__).resolve().parents[4]; sys.path[:0]=[str(R/"lab/r2"),str(R/"lab")]
import engine; from engine import D, uncbor, C_, MEM
d=json.loads((R/"lab/c3/work/two-of-three.json").read_text()); ref=Path(tempfile.mkdtemp())/"r.hex"; ref.write_text(d["ours"])
c=uncbor(bytes.fromhex(next(r for r in d["rows"] if r["scored"])["runs"][0]))
K=[bytes([v])*28 for v in (0x40,0x80,0xc0)]
def ctx(order,miss,n):
    tx,red,info=c.v[1]; two=[k for k in K if k!=miss]; pads=[[],[],[]]
    for z,lo in enumerate((two[0][0]-0x20,two[0][0]+0x20,two[1][0]+0x20)): pads[z]=[bytes([lo])+i.to_bytes(27,"big") for i in range(n[z])]
    s=sorted(two+sum(pads,[])); g=list(tx.v[1]); g[8]=D("L",[D("B",x) for x in s])
    dat=D("C",(0,[D("L",[D("B",x) for x in order])])); return D("C",(0,[D("C",(0,g)),red,D("C",(1,[info.v[1][0],dat]))]))
def cost(p,*a):
    C_[0]=0; r=engine.run(p.f,ctx(*a)); assert r is not None; return divmod(C_[0],MEM)
N=100
def table(f):
    p=engine.Program(Path(f)); t={}
    for o in itertools.permutations(K):
        for m in K:
            b=cost(p,o,m,(0,0,0)); s=[]
            for z in range(3):
                n=[0,0,0]; n[z]=N; e=cost(p,o,m,tuple(n)); s.append(((e[0]-b[0])/N,(e[1]-b[1])/N))
            t[o,m]=(b,s)
    return t
MEMB,CPUB=16_500_000,10_000_000_000
T=table(ref)
def show(n,t):
    print(n); 
    for z in range(3): print("   place","ABC"[z],"mem %.0f..%.0f cpu %.0f..%.0f"%(min(v[1][z][0] for v in t.values()),max(v[1][z][0] for v in t.values()),min(v[1][z][1] for v in t.values()),max(v[1][z][1] for v in t.values())))
show("theirs",T)
for f in sys.argv[1:]:
    O=table(f); show(Path(f).name,O); bad=0; worst=None; top=0
    for key in T:
        (tb,ts),(ob,os_)=T[key],O[key]
        for L in range(1,300):
            for a in range(0,125):
                b=(16384-200-53*L)//131-2-a      # the most in place B that the size and their budget allow; ours only grows with b
                b=min(b,int((MEMB/L-tb[0]-ts[0][0]*a)//ts[1][0]),int((CPUB/L-tb[1]-ts[0][1]*a)//ts[1][1]))
                if b<0: break
                tm=L*(tb[0]+ts[0][0]*a+ts[1][0]*b); tc=L*(tb[1]+ts[0][1]*a+ts[1][1]*b)
                om=L*(ob[0]+os_[0][0]*a+os_[1][0]*b); oc=L*(ob[1]+os_[0][1]*a+os_[1][1]*b); x=max(om/MEMB,oc/CPUB); top=max(top,x)
                if x>1:
                    bad+=1
                    if worst is None or x>worst[0]: worst=(x,L,a,b,round(tm),round(tc),round(om),round(oc))
    print("   (locks, A) pairs whose fullest batch fits theirs and not ours:",bad,"| fullest of ours: %.3f of the budget"%top,worst or "")
