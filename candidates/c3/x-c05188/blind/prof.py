"""prof.py NAME FILE.src: run cost by kind of node, on the scored transactions"""
import sys; sys.path[:0]=["lab","lab/r2"]
import engine, uplc
L=open(f"lab/c3/work/{sys.argv[1]}.cases").read().split("\n"); n,g,sc=map(int,L[0].split()); O=[]
for r in L[1:n+1]:
    p=r.split(" ")
    if p[0]=="I": O.append(("I",int(p[1])))
    elif p[0]=="B": O.append(("B",bytes.fromhex(p[1]) if len(p)>1 else b""))
    elif p[0]=="C": O.append(("C",(int(p[1]),[O[int(i)] for i in p[2:]])))
    elif p[0]=="L": O.append(("L",[O[int(i)] for i in p[1:]]))
    else: q=[O[int(i)] for i in p[1:]]; O.append(("M",list(zip(q[::2],q[1::2]))))
t=uplc.parse(open(sys.argv[2]).read()); print("bits",uplc.bits(t))
tot=0
for r in L[n+1:n+1+sc]:
    f={}; v,m,c,s=uplc.evaluate(t,O[int(r.split()[1])],f); k=m*.0577+c*.0000721; tot+=k/sc
    print(v, round(k), s, {a:round(b) for a,b in sorted(f.items(),key=lambda x:-x[1])})
print("run",round(tot,1))
