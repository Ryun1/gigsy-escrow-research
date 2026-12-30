"""What serialiseData costs on each piece of the 12 priced awards (lovelace, judge's cost list), next to equalsData on the same piece."""
import sys; sys.path[:0]=["lab/r2","lab"]
import engine, gen, price
W=engine.W; cfg=gen.load_config("round2"); aw,rf=price.contexts(cfg)
D=engine.D
def F(d,*p):
    for i in p: d=d.v[1][i] if d.k=="C" else d.v[i]
    return d
def ser(n): return (W[151]+W[152]*n)*.0000721+(W[153]+W[154]*n)*.0577
def eq(n): return (W[68]+W[69]*n)*.0000721+W[70]*.0577
rows={}
for t in aw:
    for d in t:
        d=d if isinstance(d,D) else engine.uncbor(bytes.fromhex(d)) if isinstance(d,str) else d
        P={"context":(),"transaction":(0,),"range":(0,7),"redeemer":(1,),"winner address":(1,0),"winner credential":(1,0,0),"winner key":(1,0,0,0),"stake":(1,0,1),"purpose":(2,),"own reference":(2,0),"datum option":(2,1),"datum":(2,1,0),"deadline":(2,1,0,1),"first output":(0,2,0),"its value":(0,2,0,1),"signers":(0,8),"inputs":(0,0),"first input":(0,0,0),"redeemers map":(0,9)}
        for k,p in P.items(): x=F(d,*p); rows.setdefault(k,[]).append((x.size,len(engine.cbor(x))))
print(f"{'piece':20}{'words':>8}{'bytes':>8}{'ser':>8}{'bits eq':>9}{'equalsData':>12}")
for k,v in rows.items():
    n=sum(a for a,_ in v)/len(v); b=sum(b for _,b in v)/len(v); print(f"{k:20}{n:8.1f}{b:8.1f}{ser(n):8.0f}{ser(n)/5.5:9.0f}{eq(n):12.0f}   n={len(v)} range {min(v)}..{max(v)}")
