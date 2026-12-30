import sys, itertools; sys.path.insert(0,'lab'); sys.path.insert(0,'candidates/n2-branchless'); import uplc,cost
from sweep import F0,F1,FIND,Ms
RDs={"y":"(case tag (\\ y [#lookupCoin $ $ [#unValueData y]]) #unIData)",
 "map":"(case tag (\\ y (case [#headList (case [#headList [#unMapData y]] (\\ _ #unMapData))] (\\ _ #unIData))) #unIData)",
 "ada":"(case tag [(\\ a y [a [#unValueData y]]) [#lookupCoin $ $]] #unIData)"}
def build(m,rd,fp,rp,dp,rev,opn,inl,dat="let",order="raw _ v c k"):
    D=dict(rd=RDs[rd],datum="[f0 [f1 purpose]]"); L={i:[] for i in range(6)}
    L[fp].append("find "+FIND(Ms[m]))
    dd="datum" if dat=="let" else D["datum"]
    for n,p in sorted([("rd",rp)]+([("datum",dp)] if dat=="let" else []),reverse=rev): L[p].append(n+" "+D[n])
    W=lambda i,b:"(let ("+" ".join(L[i])+") "+b+")" if L[i] else b
    own="[(case ins find) [f0 purpose] false f0]"
    LE="[#lessThanEqualsInteger [rd [(case tag f1 (\\ _ [f0 [f0 [f0 range]]])) %s]]]"%own
    cred="[#constrData z [#mkCons [(case signers find) [f0 "+dd+"] true (\\ x x)] nil]]"
    x="[f0 [(case fields (case (case ins (\\ _ #tailList)) find) (\\ k [k "+dd+"])) (\\ o (case ["+(LE if inl else "funded")+" [rd [f1 o]]] ctx [f0 o]))]]"
    b="(case [#equalsData "+x+" "+cred+"] unit)"
    if not inl: b="(let (funded "+LE+") "+b+")"
    b="(case [#dropList 7 ins] (\\ range signers "+W(5,b)+"))"
    b="(case [#unConstrData "+("[f0 ctx]" if opn else "tx")+"] (\\ z ins "+W(4,b)+"))"
    b="(case [#unConstrData red] (\\ tag fields "+W(3,b)+"))"
    b="(case more (\\ purpose nil "+W(2,b)+"))"
    b="(case (case [#unConstrData ctx] (\\ _ #tailList)) (\\ red more "+W(1,b)+"))" if opn else "(case (case [#unConstrData ctx] #dropList) (\\ tx rem (case rem (\\ red more "+W(1,b)+"))))"
    return "(\\ ctx (let (f0 "+F0+" f1 "+F1+") "+W(0,b)+"))"
if __name__=="__main__":
    best={}
    for rd,m,opn,inl,dat in itertools.product(RDs,Ms,(0,1),(0,1),("let","in")):
        for fp,rp,dp,rev in itertools.product(range(6),(3,4,5),(2,4) if dat=="let" else (2,),(0,1)):
            s=build(m,rd,fp,rp,dp,rev,opn,inl,dat); t=uplc.parse(s); b=uplc.bits(t); k=(rd,m,opn,inl,dat)
            if k not in best or b<best[k][0]: best[k]=(b,s,t,(fp,rp,dp,rev))
    R=[]
    for k,(b,s,t,p) in best.items(): r=cost.score(t); R.append((r["award"],r["bytes"],b,round(r["steps"],1),k,p,s))
    R.sort(key=lambda r:r[0])
    for r in R[:14]: print(*r[:-1])
    print("min bits",*min(R,key=lambda r:r[2])[:-1])
    open("candidates/n2-branchless/c-sweep.src","w").write(R[0][-1])
