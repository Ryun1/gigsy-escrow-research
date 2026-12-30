"""enc.py F.src..: write F.hex with our own flat encoder, which keeps a (data HEX) constant's CBOR exactly as written
(Aiken re-spells short lists as 9f..ff, one byte longer; the node's decoder and the judge's take both)."""
import sys; from pathlib import Path
R=Path(__file__).resolve().parents[2]; sys.path[:0]=[str(R/"lab/r2"),str(R/"lab")]
import engine, uplc
TAG={v:k for k,v in engine.TAGS.items()}
def enc(t):
    o=[]
    def w(n,b): o.extend((n>>i)&1 for i in range(b-1,-1,-1))
    def nat(n):
        while n>127: w(128|n&127,8); n>>=7
        w(n,8)
    def pad():
        while len(o)%8!=7: o.append(0)
        o.append(1)
    def by(b):
        pad()
        for i in range(0,len(b),255):
            c=b[i:i+255]; w(len(c),8)
            for x in c: w(x,8)
        w(0,8)
    def go(t):
        k=t[0]
        if k=="var": w(0,4); nat(t[1]+1)
        elif k in("lam","force","delay"): w({"lam":2,"force":5,"delay":1}[k],4); go(t[1])
        elif k=="app": w(3,4); go(t[1]); go(t[2])
        elif k=="builtin": w(7,4); w(TAG[t[1]],7)
        elif k=="error": w(6,4)
        elif k in("case","constr"):
            w({"constr":8,"case":9}[k],4)
            if k=="case": go(t[1])
            else: nat(t[1])
            for b in t[2]: o.append(1); go(b)
            o.append(0)
        else:
            w(4,4); ty,v=t[1],t[2]; w({"int":0b100000,"bytes":0b100010,"unit":0b100110,"bool":0b101000,"data":0b110000}[ty],6)
            if ty=="int": nat(2*v if v>=0 else -2*v-1)
            elif ty=="bool": w(int(v),1)
            elif ty=="bytes": by(v)
            elif ty=="data": by(bytes.fromhex(v))
    w(0x010100,24); go(t); pad()
    b=bytes(int("".join(map(str,o[i:i+8])),2) for i in range(0,len(o),8)); n=len(b)
    return ((bytes([0x58,n]) if n<256 else bytes([0x59,n>>8,n&255]))+b).hex()
if __name__=="__main__":
    for f in sys.argv[1:]:
        h=enc(uplc.parse(Path(f).read_text())); Path(f).with_suffix(".hex").write_text(h+"\n"); print(f,len(h)//2,"bytes")
