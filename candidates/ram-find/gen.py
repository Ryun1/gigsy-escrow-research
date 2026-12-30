"""find variants inside ramosn's exact design (credit: ramosn). MAIN fixed as ram2's best / ram0; only find, its flag and its callers vary."""
import sys,itertools; sys.path[:0]=['candidates/auto','lab']
from core import *
CHK="(\\ z (case [#equalsData [cr %s] [cr z]] z))"
LOOP="(case [#unListData raw] [w w])"
def std(miss,hit,sbody=None,w=LOOP,pre="\\ s"):
    return f"(\\ K v c raw [(\\ w {w}) ({pre} {sbody or '[K (\\ a b (case [#equalsData a v] '+miss+' '+hit+'))]'})])"
HIT="(\\ _ (case c [#headList b] v))"
F={}
F["base"]=std(f"(case b (case c (\\ p _ t [{CHK%'p'} (case t [s s])]) [s s]))",HIT)
# loop takes the list itself
lb=lambda m,h:"(case l [K (\\ a b (case [#equalsData a v] "+m+" "+h+"))])"
F["list"]=std("","",lb(f"(case c (\\ t [{CHK%'[#headList b]'} [s s t]]) [s s b])",HIT),"[w w [#unListData raw]]","\\ s l")
# one shared self-application
F["share"]=std(f"[(\\ r (case b (case c (\\ p _ t [{CHK%'p'} (case t r)]) r))) [s s]]",HIT)
F["share2"]=std(f"(case b [(\\ r (case c (\\ p _ t [{CHK%'p'} (case t r)]) r)) [s s]])",HIT)
# recursion always runs on a list l2, then the flag decides on the check
F["pick"]=std(f"(case c (\\ t [{CHK%'[#headList b]'} (case t [s s])]) (case b [s s]))",HIT)
F["pick2"]=std(f"(case b (case c (\\ p _ t [{CHK%'p'} (case t [s s])]) [s s]))","(\\ _ (case c #headList (\\ _ v) b))".replace("(case c #headList (\\ _ v) b)","[(case c #headList (\\ _ v)) b]"))
# flag chosen once: a pair of handlers
F["once"]=("(\\ K v c raw [(\\ w (case [#unListData raw] [w w])) (\\ s [K (\\ a b [(case c (\\ e (case e (case b (\\ p _ t [%s (case t [s s])])) (\\ _ [#headList b]))) (\\ e (case e (case b [s s]) (\\ _ v)))) [#equalsData a v]])])])"%(CHK%'p'))
# hit returns a / v
F["reta"]=std(f"(case b (case c (\\ p _ t [{CHK%'p'} (case t [s s])]) [s s]))","(\\ _ (case c [#headList b] a))")
F["casehit"]=std(f"(case b (case c (\\ p _ t [{CHK%'p'} (case t [s s])]) [s s]))","(\\ _ (case c (case b (\\ p _ p)) v))")
# tail argument taken by the continuation, both modes
F["lead"]=std(f"(case b (case c (\\ p _ t (case [#equalsData [cr p] [cr (case t [s s])]] (case t [s s]))) [s s]))",HIT)
def build(find,pos,redpos,lov=True,order=0):
    H="#headList"; LOV=f"(\\ r [#lookupCoin $ $ [#unValueData [{H} r]]])" if lov else "[#lookupCoin $ $]"
    L=(lambda r:f"[lov {r}]") if lov else (lambda r:f"[lov [#unValueData [{H} {r}]]]")
    lt=lambda i,b: f"(let (lov {LOV}) {b})" if pos==i else b
    cr=f"[u (\\ a _ (case [#unConstrData a] (\\ tag (case tag {H} #listData))))]"
    X=f"[#lessThanEqualsInteger [#unIData (case [#unConstrData [cr range]] (\\ _ {H}))] [#unIData [{H} dl]]]"
    OWN="[u (\\ _ lov) [find u own false ins]]" if lov else f"[lov [#unValueData [u (\\ _ {H}) [find u own false ins]]]]"
    kk=f"(\\ j [u (\\ q r [j (case [funded {L('r')}] creator q)])])"
    b=f"(let (funded [#lessThanEqualsInteger {OWN}]) (case [#equalsData [cr (case (case tag [#tailList txr] {X}) (case fields [find {kk}] range))] (case sg [find (\\ x x) creator true])] unit))"
    b=lt(6,b); b=f"(case [#dropList 6 txr] (\\ range sg {b}))"; b=lt(5,b)
    if not redpos: b=f"(case [#unConstrData red] (\\ tag fields {b}))"
    b=lt(4,b); b=f"(case dt [u [u (\\ creator dl _ _ _ {b})]])"; b=f"(case more [u (\\ own dt {b})])"
    if redpos: b=f"(case [#unConstrData red] (\\ tag fields {b}))"
    b=lt(3,f"(case ctxr (\\ red more {b}))"); b=f"[u [u (\\ ins txr ctxr {b})]]"; b=lt(2,b); b=f"(let (find {find}) {b})"; b=lt(1,b)
    return f"(let (u (\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))) (let (cr {cr}) {b}))"
if __name__=="__main__":
    S=suite(300,5); R=[]
    for n,f in F.items():
        best=None
        for pos in (1,2,3,4,5,6):
            for rp in (0,1):
                for lov in (True,False):
                    s=build(f,pos,rp,lov); t=named(uplc.parse(s)); rt=runtime(comp(t))
                    if rt is None: continue
                    b=bitsof(t); x=(award(b,rt),5.5*b+rt,b,round(rt,1),pos,rp,lov,s)
                    for i,k in ((0,0),(1,1)):
                        pass
                    if best is None or x[:2]<best[:2]: best=x
        if best is None: print(n,"FAIL"); continue
        g=comp(named(uplc.parse(best[7]))); print(n,*[round(v,1) if isinstance(v,float) else v for v in best[:7]],'diffs',sum(allowed(g,c)!=w for c,w in S),flush=True)
        open(f'candidates/ram-find/{n}.src','w').write(best[7]+"\n")
