"""Place each let of the k-on-datum design in every legal scope; report min bits and award."""
import sys, itertools; sys.path.insert(0,'lab'); import uplc,cost
F0="(\\ x (case [#unConstrData x] (\\ _ #headList)))"; F1="(\\ x [#headList (case [#unConstrData x] (\\ _ #tailList))])"
def FIND(m): return "(\\ raw _ v c k [(\\ w (case [#unListData raw] [w w])) (\\ s h t (case [#equalsData [k h] v] [(\\ z "+m+") (case t [s s])] (case c [f1 h] v)))])"
EQ="[#equalsData [f0 [f0 [f1 h]]] [f0 [f0 z]]]"
Ms={"unit":f"(case (case c {EQ} unit) z)","n":f"(case c (case {EQ} z) z)"}
RDs={"y":"(case tag (\\ y [#lookupCoin $ $ [#unValueData y]]) #unIData)"}
def build(D,fp,rp,dp,marker="ctx",fin=0,opn=0):
    # scopes 0 ctx,1 rem,2 purpose,3 fields,4 ins,5 signers ; list order inside scope by priority
    L={i:[] for i in range(6)}
    L[fp].append("find "+D["find"])
    for n,p in sorted((("rd",rp),("datum",dp)),reverse=D["rev"]): L[p].append(n+" "+D[n])
    W=lambda i,b:"(let ("+" ".join(L[i])+") "+b+")" if L[i] else b
    own="[(case ins find) [f0 purpose] false f0]"
    A="[(case tag f1 (\\ _ [f0 [f0 [f0 range]]])) %s]"%own
    cred="[#constrData z [#mkCons [(case signers find) [f0 datum] true (\\ x x)] nil]]"
    x="[f0 [(case fields (case (case ins (\\ _ #tailList)) find) (\\ k [k datum])) (\\ o (case [funded [rd [f1 o]]] "+marker+" [f0 o]))]]"
    a,b=(cred,x) if fin else (x,cred)
    b="(let (funded [#lessThanEqualsInteger [rd "+A+"]]) (case [#equalsData "+a+" "+b+"] unit))"
    b="(case [#dropList 7 ins] (\\ range signers "+W(5,b)+"))"
    b="(case [#unConstrData tx] (\\ z ins "+W(4,b)+"))"
    b="(case [#unConstrData red] (\\ tag fields "+W(3,b)+"))"
    b="(case more (\\ purpose nil "+W(2,b)+"))"
    b="(case (case [#unConstrData ctx] #dropList) (\\ tx rem (case rem (\\ red more "+W(1,b)+"))))"
    return "(\\ ctx (let (f0 "+F0+" f1 "+F1+") "+W(0,b)+"))"
if __name__=="__main__":
    R=[]
    for m,rev,fp,rp,dp,mk,fin in itertools.product(Ms,(0,1),range(6),(3,4,5),(2,3,4,5),("ctx","red"),(0,1)):
        if mk=="red": continue
        D=dict(find=FIND(Ms[m]),rd=RDs["y"],datum="[f0 [f1 purpose]]",rev=rev)
        s=build(D,fp,rp,dp,mk,fin); r=cost.score(uplc.parse(s)); R.append((r["award"],r["bits"],r["steps"],(m,rev,fp,rp,dp,mk,fin),s))
    R.sort()
    for r in R[:8]: print(*r[:-1])
    print(min(R,key=lambda r:r[1])[:-1])
    open("candidates/n2-branchless/b-sweep.src","w").write(R[0][-1])
