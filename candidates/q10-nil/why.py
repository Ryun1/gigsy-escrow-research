from m import *
t=comp(named(uplc.parse(Path(sys.argv[1]).read_text())))
def sh(d):
    k,v=d.k,d.v
    if k=="C": return f"C{v[0]}("+",".join(map(sh,v[1]))+")"
    if k=="B": return v[:2].hex()+("" if len(v) else "∅")
    if k=="I": return str(v)
    if k=="L": return "["+",".join(map(sh,v))+"]"
    return "{"+",".join(sh(a)+":"+sh(b) for a,b in v)+"}"
for c,w in S:
    if allowed(t,c)!=w:
        x=c[0].v[1]; tx=x[0].v[1]; print("want",w,"red",sh(x[1]),"pur",sh(x[2]),"outs",sh(tx[2])[:150],"rng",sh(tx[7]),"runs",len(c)); 
