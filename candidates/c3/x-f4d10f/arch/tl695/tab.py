"""tab.py FILE.src..: exact price before rounding, bits, bytes, run and steps on both scored transactions (own evaluator, lab/uplc.py)."""
import sys,json
from pathlib import Path
R=Path("/Users/xxxx/auto-research/gigsy-escrow-research"); sys.path[:0]=[str(R/"lab/r2"),str(R/"lab")]
import uplc
from engine import uncbor
def tup(d):
    k,v=d.k,d.v
    if k=="C": return ("C",(v[0],[tup(x) for x in v[1]]))
    if k=="L": return ("L",[tup(x) for x in v])
    if k=="M": return ("M",[(tup(a),tup(b)) for a,b in v])
    return (k,v)
d=json.loads((R/"lab/c3/work/time-lock.json").read_text())
SC=[tup(uncbor(bytes.fromhex(r["runs"][0]))) for r in d["rows"] if r["scored"]]
def price(src):
    t=uplc.parse(src); b=uplc.bits(t); by=uplc.size(t); rs=[]
    for c in SC:
        v,m,cpu,st=uplc.evaluate(t,c); assert v==("unit",()),v; rs.append((m,cpu,st))
    m=sum(r[0] for r in rs)/len(rs); c=sum(r[1] for r in rs)/len(rs)
    return 44*by+.0577*m+.0000721*c,b,by,.0577*m+.0000721*c,[r[2] for r in rs]
if __name__=="__main__":
    for c in SC: print("signers",len(c[1][1][0][1][1][8][1]),"range",str(c[1][1][0][1][1][7])[:90])
    for f in sys.argv[1:]:
        try: p=price(open(f).read()); print(f"{'/'.join(Path(f).parts[-2:]):40} {p[0]:9.2f} bits {p[1]} bytes {p[2]} run {p[3]:.2f} steps {p[4]}")
        except Exception as e: print(f,"FAIL",repr(e)[:80])
