"""cells.py: bits and run (award, refund) of each fact by itself. (@fact TERM) in a source marks what a part is for; O and W's work goes to whoever calls them."""
import sys; from shapes import *; import uplc; from uplc import *
sys.path.insert(0,C+"e-steps"); import tr
LAB={}; old=uplc.conv
def conv(x,env):
    if isinstance(x,list) and x[0].startswith("@"):
        t=conv(x[1],env); LAB[id(t)]=x[0][1:]; KEEP.append(t); return t
    return old(x,env)
KEEP=[]; uplc.conv=conv
STEP=tr.STEP
def cells(src):
    LAB.clear(); t=uplc.parse(src); L={}
    def mark(t,cur):
        cur=LAB.get(id(t),cur); L[id(t)]=cur
        for k in tr.kids(t): mark(k,cur)
    mark(t,"opening"); bits={}
    def add(l,n): bits[l]=bits.get(l,0)+n
    def go(t):
        k=t[0]; l=L[id(t)]
        if k=="app": add(L[id(t[2])],4)
        elif k in ("case","constr"): add(l,P.real(t)-sum(P.real(x) for x in tr.kids(t)))
        else: add(l,P.real(t)-sum(P.real(x) for x in tr.kids(t)))
        for x in tr.kids(t): go(x)
    go(t); runs=[]
    for r in ctx:
        run={}
        def pay(l,q): run[l]=run.get(l,0)+q
        def ap(f,x,l):
            if f[0]=="clo": return ev(f[1],(x,f[2]),l)
            need(f[0]=="bi" and f[2]==0); a=[*f[3],x]
            if len(a)<ARITY[f[1]]: return ("bi",f[1],0,a,f[4])
            v,c,m=run_builtin(f[1],a); pay(f[4],m*.0577+c*.0000721); return v
        def ev(t,env,cur):
            while True:
                k=t[0]; l=L[id(t)]; l=cur if l=="shared" else l
                if k=="error": raise tr.Fail
                pay(l if k!="app" else (cur if L[id(t[2])]=="shared" else L[id(t[2])]),STEP)
                if k=="var":
                    e=env
                    for _ in range(t[1]): e=e[1]
                    return e[0]
                if k=="lam": return ("clo",t[1],env)
                if k=="con": return (t[1],t[2])
                if k=="builtin": return ("bi",t[1],FORCES.get(t[1],0),[],l)
                if k=="force": v=ev(t[1],env,l); return ("bi",v[1],v[2]-1,v[3],v[4])
                if k=="app":
                    f=ev(t[1],env,l); x=ev(t[2],env,l)
                    if f[0]=="clo": t,env,cur=f[1],(x,f[2]),l; continue
                    return ap(f,x,l)
                if k=="constr": return ("constr",t[1],[ev(a,env,l) for a in t[2]])
                s=ev(t[1],env,l); bs=t[2]
                if s[0]=="constr": i,a=s[1],s[2]
                elif s[0] in("bool","int"): i,a=int(s[1]),[]
                elif s[0]=="unit": i,a=0,[]
                elif s[0]=="pair": i,a=0,[s[1],s[2]]
                else: i,a=(0,[s[1][0],("list",s[1][1:])]) if s[1] else (1,[])
                v=ev(bs[i],env,l)
                for x in a: v=ap(v,x,l)
                return v
        sys.setrecursionlimit(100000); pay("opening",2*STEP+5.77+.00721); ap(ev(t,None,"opening"),("data",tr.tup(r[0])),"opening"); runs.append(run)
    return bits,runs
ORDER=["shared","opening","signature","tag, fields","one redeemer","not the poster","deadline, start","payment","end"]
def table(progs):
    R={n:cells(s) for n,s in progs.items()}; names=list(R)
    print("| Fact | "+" | ".join(names)+" |"); print("|---"*(len(names)+1)+"|")
    tot={n:[24 if True else 0,0,0] for n in names}
    for o in ORDER:
        row=[]
        for n in names:
            b,(a,r)=R[n]; x=(b.pop(o,0),a.pop(o,0),r.pop(o,0)); tot[n]=[p+q for p,q in zip(tot[n],x)]; row.append(f"{x[0]}; {x[1]:.0f}, {x[2]:.0f}")
        print(f"| {o} | "+" | ".join(row)+" |")
    print("| sum (with 24 of version) | "+" | ".join(f"{t[0]}; {t[1]:.1f}, {t[2]:.1f}" for t in tot.values())+" |")
    for n in names: assert not R[n][0], R[n][0]
F=lambda f,x: f"(@{f} {x})"
T_,S_,P_,D_,Y_,G_="tag_fields","one_redeemer","not_the_poster","deadline_start","payment","signature"
ORDER=["shared","opening",G_,T_,S_,P_,D_,Y_,"end"]
WO=lambda s: s.replace("(let (W (\\ test","(let (W (@shared (\\ test",1).replace("#headList))])) O (\\ k x (case [#unConstrData x] (\\ _ fs (case fs k)))) ","#headList))]))) O (@shared (\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))) ",1)
sig=F(G_,SIG); key=F(Y_,KEY()); st=F(D_,START); cre=F(P_,"cre")
Vv=F(S_,f"(case [{F(T_,'(case tag '+F(S_,'#tailList')+' '+F(D_,'(\\ _ dl)')+')')} [#unMapData {sig}]] {F(D_,J)} {cre})")
A={}
A["d6b"]=prog(F("end",f"(case [{F(T_,'(case fs (\\ w ex '+F(P_,'[#equalsData '+key+']')+') '+F(D_,'[#lessThanEqualsInteger '+st+']')+')')} {Vv}] unit)"))
A["range-arg"]=top(f"(case [#dropList 6 tx] (\\ range g\n {F('end','(case [(@opening [O [O '+F(T_,'(case fs (\\ w ex (@opening (\\ _ closed _ '+F(P_,'[#equalsData '+key+']')+'))) '+F(D_,'[O (\\ s _ _ _ [#lessThanEqualsInteger [#unIData s]])]')+')')+'] range]) '+Vv+'] unit)')}))")
def opened(by,n):
    pay_=F(Y_,FIND()); inner=F(T_,f"(case tag (case fs (\\ w ex {pay_})) {F(D_,'#headList')})") if by=="tag" else F(T_,f"(case fs (\\ w ex {pay_}) {F(D_,'#headList')})")
    z=F(Y_,f"(case [#unConstrData {F(T_,'(case fs (\\ w _ '+F(Y_,CRED)+') '+F(D_,'bnd')+')')}] (\\ kt {inner}))")
    f=F(S_,f"(case [{F(T_,'(case tag '+F(S_,'#tailList')+' '+F(D_,'(\\ _ dl)')+')')} [#unMapData {sig}]] {F(D_,'(\\ d _ z [#lessThanEqualsInteger [#unIData z] [#unIData d]])')} {F(P_,E)})")
    A[n]=prog(F("end",f"(case [{f} {z}] unit)"))
opened("fs","UNSAFE-open-fs"); opened("tag","UNSAFE-open-tag")
pk="[O "+F(S_,K0)+" w]"
A["UNSAFE-one-equal"]=prog(F("end","(case ["+F(S_,f"(\\ m {F(P_,'[#equalsData '+F(T_,'(case tag '+F(P_,'cre')+' red)')+' '+F(T_,'(case fs (\\ w ex '+F(Y_,KEY(cred=pk))+') '+F(D_,'(case [#lessThanEqualsInteger '+START+' '+DLN+'] cre)')+')')+']')})")+f" {sig}] unit)"))
if __name__=="__main__":
    B={n:WO(s) for n,s in A.items()}; table(B)
    import re
    for n,s in A.items():
        q=re.sub(r"\(@\S+ ","(@ ",s); 
        r=P.price(s,ctx); print(n,r and (r[0],round(r[1],1),round(r[2],2)))
