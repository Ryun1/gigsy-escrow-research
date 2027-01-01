"""batch.py NAME FILE.hex..: (owner/w-0d26ba/batch.py made to work for any contract that searches the signers) slope.py's question with the smallest sizes the ledger allows, and locks with different owners.
For each number of locks and signers that fits 16,384 bytes, the owners' places add up to S (anything up to locks x others). Costs grow with S, so only the largest S the organiser's
contract can pay for matters. Also: whether ours ever costs more than theirs in mem or in cpu for one lock (then other scripts in the same transaction could use up the rest)."""
import sys,json,tempfile; from pathlib import Path
R=Path(__file__).resolve().parents[4]; sys.path[:0]=[str(R/'lab/r2'),str(R/'lab')]
import engine; from engine import D,uncbor,C_,MEM
d=json.loads((R/f'lab/c3/work/{sys.argv[1]}.json').read_text()); ref=Path(tempfile.mkdtemp())/'r.hex'; ref.write_text(d['ours'])
c=uncbor(bytes.fromhex(next(r for r in d['rows'] if r['scored'])['runs'][0])); M,U=16_500_000,10_000_000_000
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
PLACE=len(c.v[1][0].v[1][8].v); print(sys.argv[1],'others after all:','theirs',line(ref),'ours',line(sys.argv[2]))
