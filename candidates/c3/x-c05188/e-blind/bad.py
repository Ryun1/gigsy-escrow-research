"""bad.py FILE.src [n]: shows the first n transactions of escrow.cases that FILE answers wrongly"""
import sys
R="/Users/xxxx/auto-research/gigsy-escrow-research/lab"; sys.path[:0]=[R+"/r2",R]
import engine, uplc
from engine import D
f=open(R+"/c3/work/escrow.cases"); no,ng,ns=map(int,f.readline().split()); O=[]
def mk(line):
    p=line.rstrip("\n").split(" "); k=p[0]
    if k=="B": return D("B",bytes.fromhex(p[1] if len(p)>1 else ""))
    a=[int(x) for x in p[1:]]
    if k=="I": return D("I",a[0])
    if k=="C": return D("C",(a[0],[O[i] for i in a[1:]]))
    if k=="L": return D("L",[O[i] for i in a])
    return D("M",[(O[a[i]],O[a[i+1]]) for i in range(0,len(a),2)])
for _ in range(no): O.append(mk(f.readline()))
G=[list(map(int,f.readline().split())) for _ in range(ng)]
def show(d,ind=0):
    k,v=d.k,d.v
    if k=="B": return "#"+v.hex()[:6]
    if k=="I": return str(v)
    if k=="C": return f"{v[0]}<"+" ".join(show(x) for x in v[1])+">"
    if k=="L": return "["+" ".join(show(x) for x in v)+"]"
    return "{"+" ".join(show(a)+":"+show(b) for a,b in v)+"}"
if __name__=="__main__":
    f=engine.comp(uplc.parse(open(sys.argv[1]).read())); n=int(sys.argv[2]) if len(sys.argv)>2 else 3; bad=0
    for g in G:
        try: ok=all(engine.run(f,O[i]) is not None for i in g[1:])
        except engine.Over: ok=False
        if ok!=bool(g[0]):
            bad+=1
            if bad<=n: print("want",g[0]); [print("  ",show(O[i])) for i in g[1:]]
    print(bad,"wrong")
