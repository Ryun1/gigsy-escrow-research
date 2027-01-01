"""slope.py NAME FILE.hex: cost for each extra signer that isn't the owner (all sorted before them), ours against the organiser's, and whether a batch that fits theirs could miss the budget with ours."""
import sys, json, tempfile; from pathlib import Path
R=Path(__file__).resolve().parents[3]; sys.path[:0]=[str(R/"lab/r2"),str(R/"lab")]
import engine; from engine import D, uncbor, C_, MEM
name,f=sys.argv[1:]; d=json.loads((R/f"lab/c3/work/{name}.json").read_text()); ref=Path(tempfile.mkdtemp())/"r.hex"; ref.write_text(d["ours"])
c=uncbor(bytes.fromhex(next(r for r in d["rows"] if r["scored"])["runs"][0]))
def ctx(n):
    tx,red,info=c.v[1]; g=list(tx.v[1]); g[8]=D("L",[D("B",i.to_bytes(28,"big")) for i in range(n)]+g[8].v); return D("C",(0,[D("C",(0,g)),red,info]))
def cost(p,n):
    C_[0]=0; r=engine.run(p.f,ctx(n)); assert r is not None; return divmod(C_[0],MEM)
out={}
for who,x in (("theirs",ref),("ours",f)):
    p=engine.Program(Path(x)); a,b=cost(p,0),cost(p,200); s=((b[0]-a[0])/200,(b[1]-a[1])/200); out[who]=(a,s); print(f"{name} {who}: fixed {a[0]} mem {a[1]} cpu; each signer {s[0]:.0f} mem {s[1]:.0f} cpu")
(ta,ts),(oa,os_)=out["theirs"],out["ours"]; bad=[]
# Conway CBOR sizes. A signer: 30 in required_signers + 101 for the key witness. A lock: 36 for the input + 17 for its redeemer. The rest, at the least: 200
# (reference input 36, collateral 40, script data hash 35, one output 65, fee and heads). The largest transaction is 16,384 bytes. One of the signers is the owner.
SIZE=lambda locks,n: 200+131*(n+1)+53*locks
for locks in range(1,300):
    for n in range(0,125):
        if SIZE(locks,n)>16384: break
        t=locks*(ta[0]+ts[0]*n),locks*(ta[1]+ts[1]*n); o=locks*(oa[0]+os_[0]*n),locks*(oa[1]+os_[1]*n)
        if t[0]<=16_500_000 and t[1]<=10_000_000_000 and (o[0]>16_500_000 or o[1]>10_000_000_000): bad.append((locks,n,SIZE(locks,n),round(o[0]),round(o[1])))
print(name,Path(f).name,"any batch that fits theirs, and the ledger, fits ours" if not bad else f"{len(bad)} MISMATCHES. smallest: {min(bad,key=lambda b:b[2])}  worst cpu: {max(bad,key=lambda b:b[4])}  (locks, other signers, bytes, mem, cpu)")
