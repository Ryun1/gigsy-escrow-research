"""pad.py FILE..: padding bits in front of each byte-aligned constant, bits before and after it, and the final padding."""
import sys; sys.path[:0]=["lab/r2","lab"]
import tohex, uplc
def info(src):
    out=[]; t=uplc.parse(src)
    # replay flat() with hooks: count position by encoding prefix lengths
    pos=[24]
    def nat(n):
        while True:
            pos[0]+=8; n>>=7
            if not n: return
    def go(t):
        k=t[0]; pos[0]+=4
        if k=="var": nat(t[1]+1)
        elif k in("lam","force","delay"): go(t[1])
        elif k=="app": go(t[1]); go(t[2])
        elif k=="builtin": pos[0]+=7
        elif k=="constr":
            nat(t[1])
            for x in t[2]: pos[0]+=1; go(x)
            pos[0]+=1
        elif k=="case":
            go(t[1])
            for x in t[2]: pos[0]+=1; go(x)
            pos[0]+=1
        elif k=="con":
            pos[0]+=1+4+1 if t[1]!="unit" else 6
            if t[1]=="int": nat(2*t[2] if t[2]>=0 else -2*t[2]-1)
            elif t[1]=="bool": pos[0]+=1
            elif t[1] in("data","bytes"):
                n=len(bytes.fromhex(t[2]) if isinstance(t[2],str) else t[2]); p=8-pos[0]%8; out.append((pos[0],p)); pos[0]+=p+8+8*n+8
    go(t); return pos[0],out
if __name__=="__main__":
    for f in sys.argv[1:]:
        n,o=info(open(f).read()); print(f.split("/")[-1],"bits",n,"const (at, padding)",o,"without padding",n-sum(p-1 for _,p in o),"bytes",len(tohex.tohex(open(f).read()))//2)
