"""enc.py FILE.src..: writes FILE.hex with our own flat encoder, so data constants keep the bytes written in the source (Aiken rewrites 82.. as 9f..ff, one byte longer)."""
import sys
R="/Users/xxxx/auto-research/gigsy-escrow-research"; sys.path[:0]=[R+"/lab/r2",R+"/lab"]
import engine,uplc
T={n:i for i,n in engine.TAGS.items()}
def enc(t):
    o=[]
    b=lambda v,n:o.extend((v>>i)&1 for i in range(n-1,-1,-1))
    def nat(n):
        while n>127: b(n&127|128,8); n>>=7
        b(n,8)
    def bs(x):
        o.append(-1); assert len(x)<256      # pad marker, resolved below
        while len(o)%8: o.insert(len(o)-1,0)
        o[-1]=1; b(len(x),8)
        for c in x: b(c,8)
        if x: b(0,8)
    def go(t):
        k=t[0]
        if k=="var": b(0,4); nat(t[1]+1)
        elif k=="delay": b(1,4); go(t[1])
        elif k=="lam": b(2,4); go(t[1])
        elif k=="app": b(3,4); go(t[1]); go(t[2])
        elif k=="force": b(5,4); go(t[1])
        elif k=="error": b(6,4)
        elif k=="builtin": b(7,4); b(T[t[1]],7)
        elif k in("case","constr"):
            b(9 if k=="case" else 8,4); go(t[1]) if k=="case" else nat(t[1])
            for x in t[2]: b(1,1); go(x)
            b(0,1)
        else:
            b(4,4); ty,v=t[1],t[2]; b(1,1); b({"int":0,"bytes":1,"unit":3,"bool":4,"data":8}[ty],4); b(0,1)
            if ty=="int": nat(2*v if v>=0 else -2*v-1)
            elif ty=="bool": b(int(v),1)
            elif ty=="bytes": bs(v)
            elif ty=="data": bs(bytes.fromhex(v))
    b(1,8); b(1,8); b(0,8); go(t); o.append(-1)
    while len(o)%8: o.insert(len(o)-1,0)
    o[-1]=1; f=bytes(int("".join(map(str,o[i:i+8])),2) for i in range(0,len(o),8)); n=len(f)
    return (bytes([0x58,n]) if n<256 else b"\x59"+n.to_bytes(2,"big"))+f
if __name__=="__main__":
    for f in sys.argv[1:]: open(f[:-4]+".hex","w").write(enc(uplc.parse(open(f).read())).hex()+"\n")
