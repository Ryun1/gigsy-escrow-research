"""flat.py FILE.src..: writes FILE.hex with this file's own flat encoder, which keeps (data HEX) bytes exactly as written (Aiken re-encodes lists a byte longer)"""
import sys; sys.path[:0]=["lab/r2","lab"]
import engine, uplc
from pathlib import Path
TAG={v:k for k,v in engine.TAGS.items()}
def enc(t,o):
    def b(n,w): o.append(format(n,f"0{w}b"))
    def nat(n):
        while True:
            c=n&127; n>>=7; b((128 if n else 0)|c,8)
            if not n: break
    def bs(x):
        p=sum(map(len,o))%8; o.append("0"*(7-p)+"1")
        for i in range(0,len(x),255): y=x[i:i+255]; b(len(y),8); [b(c,8) for c in y]
        b(0,8)
    k=t[0]
    if k=="var": b(0,4); nat(t[1]+1)
    elif k=="delay": b(1,4); enc(t[1],o)
    elif k=="lam": b(2,4); enc(t[1],o)
    elif k=="app": b(3,4); enc(t[1],o); enc(t[2],o)
    elif k=="con":
        b(4,4); ty,v=t[1],t[2]; b({"int":0b1000001<<0,"bytes":0,"unit":0,"bool":0,"data":0}[ty]*0+{"int":0,"bytes":1,"unit":3,"bool":4,"data":8}[ty]|16,5); b(0,1)
        if ty=="int": nat(2*v if v>=0 else -2*v-1)
        elif ty=="bytes": bs(v)
        elif ty=="bool": b(int(v),1)
        elif ty=="data": bs(bytes.fromhex(v))
    elif k=="force": b(5,4); enc(t[1],o)
    elif k=="error": b(6,4)
    elif k=="builtin": b(7,4); b(TAG[t[1]],7)
    elif k in("constr","case"):
        if k=="constr": b(8,4); nat(t[1])
        else: b(9,4); enc(t[1],o)
        for x in t[2]: b(1,1); enc(x,o)
        b(0,1)
    return o
def tohex(src):
    o=enc(uplc.parse(src),[format(x,"08b") for x in (1,1,0)]); s="".join(o); s+="0"*(7-len(s)%8)+"1"
    f=int(s,2).to_bytes(len(s)//8,"big"); return (engine.head(2,len(f))+f).hex()
if __name__=="__main__":
    for f in sys.argv[1:]: Path(f).with_suffix(".hex").write_text(tohex(open(f).read())+"\n")
