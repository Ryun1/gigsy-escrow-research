import sys; from pathlib import Path
R=Path("/Users/xxxx/auto-research/gigsy-escrow-research"); sys.path[:0]=[str(R/"lab")]
import uplc
def load():
    L=(R/"lab/c3/work/two-of-three.cases").open(); nO,nG,n=map(int,L.readline().split()); O=[]
    for _ in range(nO):
        w=L.readline().split(); k=w[0]; a=w[1:]
        if k=="B": O.append(("B",bytes.fromhex(a[0]) if a else b""))
        elif k=="I": O.append(("I",int(a[0])))
        elif k=="C": O.append(("C",(int(a[0]),[O[int(i)] for i in a[1:]])))
        elif k=="L": O.append(("L",[O[int(i)] for i in a]))
        else: O.append(("M",[(O[int(a[i])],O[int(a[i+1])]) for i in range(0,len(a),2)]))
    return [O[int(L.readline().split()[1])] for _ in range(n)]
C=load()
for f in sys.argv[1:]:
    s="\n".join(l for l in Path(f).read_text().splitlines() if not l.startswith("#"))
    t=uplc.parse(s); P={}; rs=[]
    for c in C:
        r,m,cpu,st=uplc.evaluate(t,c,P); rs.append((st,round(m*.0577+cpu*.0000721,1),r))
    b=uplc.bits(t); run=sum(x[1] for x in rs)/3
    print(f, "bits",b,"run %.1f"%run,"price %.2f"%(44*uplc.size(t)+run),"smooth %.1f"%(5.5*b+run),[x[:2] for x in rs],[x[2][0] for x in rs])
    print("  ",{k:round(v/3,1) for k,v in sorted(P.items(),key=lambda x:-x[1])})
