"""batch.py NAME FILE.hex..: (owner/w-0d26ba/batch.py made to work for any contract that searches the signers) slope.py's question with the smallest sizes the ledger allows, and locks with different owners.
For each number of locks and signers that fits 16,384 bytes, the owners' places add up to S (anything up to locks x others). Costs grow with S, so only the largest S the organiser's
contract can pay for matters. Also: whether ours ever costs more than theirs in mem or in cpu for one lock (then other scripts in the same transaction could use up the rest)."""
import sys,json,tempfile; from pathlib import Path
R=Path(__file__).resolve().parents[4]; sys.path[:0]=[str(R/'lab/r2'),str(R/'lab')]
import engine; from engine import D,uncbor,C_,MEM
ROW=int(sys.argv.pop(1)); d=json.loads((R/f'lab/c3/work/{sys.argv[1]}.json').read_text()); ref=Path(tempfile.mkdtemp())/'r.hex'; ref.write_text(d['ours'])
c=uncbor(bytes.fromhex([r for r in d["rows"] if r["scored"]][ROW]["runs"][0])); M,U=16_500_000,10_000_000_000
PLACE=0
def ctx(n):
    tx,red,info=c.v[1]; g=list(tx.v[1]); g[8]=D("L",[D("B",i.to_bytes(28,"big")) for i in range(n)]); g[8]=D("L",c.v[1][0].v[1][8].v[:PLACE]+g[8].v+c.v[1][0].v[1][8].v[PLACE:]); return D("C",(0,[D("C",(0,g)),red,info]))
def cost(p,n):
    r=engine.run(p.f,ctx(n)); assert r is not None; return divmod(r,MEM)
def line(f):
    p=engine.Program(Path(f)); a,b,e=cost(p,0),cost(p,1),cost(p,120); s=(b[0]-a[0],b[1]-a[1]); assert e==(a[0]+120*s[0],a[1]+120*s[1]); return a,s
h=lambda n:1 if n<24 else 2 if n<256 else 3
def size(L,N,mem):
    """L locks, N signers. No output (everything goes to the fee), the script held by one of the locks, a set without its tag, redeemers as a list, the redeemer a small integer."""
    body=1+(1+h(L)+36*L)+(1+1)+(1+5)+(1+1+36)+(1+h(N)+30*N)+(1+34)
    wits=1+(1+h(N)+101*N)+(1+h(L)+sum(1+1+(1 if i<24 else 2 if i<256 else 3)+1+1+(3 if mem<65536 else 5)+5 for i in range(L)))
    return 1+body+wits+2
for PLACE in range(len(c.v[1][0].v[1][8].v)):
    print(f'-- {sys.argv[1]}, the others sorted after {PLACE} of the signers that count')
    ta,ts=line(ref); print('theirs',ta,ts)
    for f in sys.argv[2:]:
        a,s=line(f); bad=[]; worst=[0,0]
        for L in range(1,340):
            for n in range(124):
                if size(L,n+1,ta[0]+n*ts[0])>16384: break
                S=min(L*n,(M-L*ta[0])//ts[0],(U-L*ta[1])//ts[1])
                if S<0: break
                o=[L*a[i]+S*s[i] for i in (0,1)]; worst=[max(worst[0],o[0]/M),max(worst[1],o[1]/U)]
                if o[0]>M or o[1]>U: bad.append((L,n,S,size(L,n+1,ta[0]+n*ts[0]),*o))
        over=[next((n for n in range(124) if a[i]+n*s[i]>ta[i]+n*ts[i]),None) for i in (0,1)]
        print(Path(f).name,a,s,'| batches:',f'{len(bad)} MISMATCHES, e.g. {min(bad,key=lambda b:b[3])}' if bad else 'none',f'| at most {worst[0]:.2%} of mem, {worst[1]:.2%} of cpu | dearer than theirs from this many others on (mem, cpu): {over}')
