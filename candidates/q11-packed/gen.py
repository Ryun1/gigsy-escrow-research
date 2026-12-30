"""Packed-job designs. Each design supplies: shared lets, X (own lock's output or input), W pieces, S. Best let order is searched."""
import sys, itertools
sys.path.insert(0,str(__import__('pathlib').Path(__file__).resolve().parents[1]/'auto'))
from core import *
import core
_db=core.db
def db2(t,env=()):
    if t[0]=="f": return ("force",core.db(t[1],env))
    if t[0]=="z": return ("delay",core.db(t[1],env))
    return _db(t,env)
core.db=db2
H="#headList"
F0=f"(\\ x (case [#unConstrData x] (\\ _ {H})))"; F1=f"(\\ x [{H} (case [#unConstrData x] (\\ _ #tailList))])"
ADA="[#lookupCoin $ $]"; LE="#lessThanEqualsInteger"
lov=lambda e:f"[ada [#unValueData [f1 {e}]]]"
cr=lambda h:f"[f0 [f0 [f1 {h}]]]"
EARLY=lambda d:f"[{LE} [#unIData [f0 [f0 [f0 range]]]] [#unIData [f1 {d}]]]"
OUTS="(case ins (\\ _ #tailList))"
def prog(top, inner, final, names=("f0","f1","ada"), more={}):
    """top: extra outer lets; inner: string of lets after opening; final: boolean"""
    d=dict(f0=F0,f1=F1,ada=ADA,**top); return d, inner, final
def text(d,order,inner,final):
    return f"""(\\ ctx (let ({' '.join(n+' '+d[n] for n in order)})
 (case (case [#unConstrData ctx] #dropList) (\\ tx rem (case rem (\\ red more (case more (\\ purpose _
 (case [#unConstrData red] (\\ tag fields (case [#unConstrData tx] (\\ _ ins (case [#dropList 7 ins] (\\ range signers
 (let ({inner}) (case {final} unit))))))))))))))))"""
LOOP=lambda body,args,nil="":f"(\\ {args} raw _ [(\\ w (case [#unListData raw] [w w]{nil})) (\\ s h t {body})])"
REC="(case t [s s])"; Z="(~ (case t [s s]))"
def designs():
    D={}
    base=dict(datum="datum [f0 [f1 purpose]]")
    K="(\\ o (case [funded "+lov('o')+"] datum [f0 o]))"
    fund=lambda X:f"funded [{LE} [ada [#unValueData [f1 {X}]]]]"
    W=lambda aw,fb="purpose",d="datum":f"(case (case tag {OUTS} {EARLY(d)}) (case fields {aw} {fb}))"
    # 0 baseline
    f=LOOP(f"(case [#equalsData [k h] v] [(\\ z (case c (case [#equalsData {cr('h')} [f0 [f0 z]]] z) z)) {REC}] (case c [f1 h] v))","k v c")
    D["base"]=(dict(find=f),base['datum']+" "+fund("(case ins [find f0 [f0 purpose] false])"),f"[#equalsData [f0 [f0 {W(f'[find {K}]')}]] (case signers [find (\\ x x) [f0 datum] true])]")
    # P5 caller supplies the whole step; recursion passed as a delayed term
    stepI=f"(\\ h r (case [#equalsData [f0 h] [f0 purpose]] [(\\ z (case [#equalsData {cr('h')} [f0 [f0 z]]] z)) (! r)] [f1 h]))"
    stepS="(\\ h r (case [#equalsData h [f0 datum]] (! r) h))"
    stepP=lambda hit:f"(\\ o r (case [#equalsData (case [funded {lov('o')}] datum [f0 o]) v] (! r) {hit}))"
    D["P5-thunk"]=(dict(find=LOOP(f"[g h {Z}]","g")),base['datum']+" "+fund(f"(case ins [find {stepI}])"),
        f"[#equalsData [f0 [f0 {W('(\\ v e [find '+stepP('(case e error v)')+'])')}]] (case signers [find {stepS}])]")
    # P5b recursion passed as a function of a dummy: r applied to anything, here h
    zz=lambda s:s.replace("(! r)","[r h]")
    D["P5-lam"]=(dict(find=LOOP("[g h (\\ _ (case t [s s]))]","g")),base['datum']+" "+fund(f"(case ins [find {zz(stepI)}])"),
        f"[#equalsData [f0 [f0 {W('(\\ v e [find '+stepP('(case e error v)').replace('(! r)','[r o]')+'])')}]] (case signers [find {zz(stepS)}])]")
    # P5c the step returns which way to go; the loop applies (case bool REC HIT) : bool step, result h
    # F1 strict right fold with a base value whose f0 f0 is the poster's key: "not found" reads as a self award
    nil=" sd"
    fold=LOOP("[g h (case t [s s] sd)]","g",nil)
    gI=f"(\\ h z (case [#equalsData [f0 h] [f0 purpose]] (case [#equalsData {cr('h')} [f0 [f0 z]]] z) [f1 h]))"
    gP=f"(\\ o z (case [#equalsData (case [funded {lov('o')}] sd [f0 o]) v] z (case e error v)))"
    gS=lambda w:f"(\\ h z (case [#equalsData h cre] z {w}))"
    D["F1-fold"]=(dict(),f"sd [f1 purpose] fold {fold} "+fund(f"(case ins [fold {gI}])")+" cre [f0 [f0 sd]]",
        f"[#equalsData [f0 [f0 (case signers [fold {gS(W('(\\ v e [fold '+gP+'])',d='[f0 sd]'))}])]] cre]")
    # F2 same nil base but early exit, eq shared
    f=LOOP(f"(case [#equalsData [k h] v] [m h (case t [s s])] h)","k v m")
    mI=f"(\\ h z (case [#equalsData {cr('h')} [f0 [f0 [f1 z]]]] z))"; mid="(\\ _ z z)"
    D["P2-miss"]=(dict(find=f),base['datum']+" "+fund(f"[f1 (case ins [find f0 [f0 purpose] {mI}])]"),
        f"[#equalsData [f0 [f0 {W('(\\ v e [find '+K+' v (case e error '+mid+')])')}]] (case signers [find (\\ x x) [f0 datum] {mid}])]")
    D["P2-miss"]=(D["P2-miss"][0],D["P2-miss"][1],D["P2-miss"][2].replace("[f0 [f0 (case (case tag","[f0 [f0 [f0 (case (case tag").replace(" purpose))]] (case signers"," range))]]] (case signers"))
    # P2v: m also gives the hit: hit = [n h v]
    # J: one job function called with (h, bool, thunk)?  job h -> constr? : (case [eq [k h] v] [j h REC] [j2 h])
    f=LOOP(f"(case [#equalsData [k h] v] (case j (\\ a b [a h {REC}])) (case j (\\ a b [b h])))","k v j")
    D["P3-constr"]=(dict(find=f),base['datum']+" "+fund(f"(case ins [find f0 [f0 purpose] (constr 0 (\\ h z (case [#equalsData {cr('h')} [f0 [f0 z]]] z)) f1)])"),
        f"[#equalsData [f0 [f0 {W('(\\ v e [find '+K+' v (case e error (constr 0 (\\ _ z z) (\\ _ v)))])')}]] (case signers [find (\\ x x) [f0 datum] (constr 0 (\\ _ z z) (\\ x x))])]")
    # P4: c evaluated once per find, giving the miss combiner; hit still tests c
    f=f"(\\ k v c raw _ [(\\ m w (case [#unListData raw] [w w])) (case c (\\ h z (case [#equalsData {cr('h')} [f0 [f0 z]]] z)) (\\ _ z z)) (\\ s h t (case [#equalsData [k h] v] [m h {REC}] (case c [f1 h] v)))])"
    f=f"(\\ k v c raw _ [(\\ m [(\\ w (case [#unListData raw] [w w])) (\\ s h t (case [#equalsData [k h] v] [m h {REC}] (case c [f1 h] v)))]) (case c (\\ h z (case [#equalsData {cr('h')} [f0 [f0 z]]] z)) (\\ _ z z))])"
    D["P4-once"]=(dict(find=f),)+D["base"][1:]
    # S: the caller supplies the whole loop, only the list opening is shared
    start="(\\ g raw _ (case [#unListData raw] [g g]))"
    sI=lambda ref:f"(\\ s h t (case [#equalsData [f0 h] {ref}] [(\\ z (case [#equalsData {cr('h')} [f0 [f0 z]]] z)) {REC}] [f1 h]))"
    sS="(\\ s h t (case [#equalsData h [f0 datum]] (case t [s s]) h))"
    sP=lambda hit:f"(\\ s o t (case [#equalsData (case [funded {lov('o')}] datum [f0 o]) v] (case t [s s]) {hit}))"
    D["S-start"]=(dict(start=start),base['datum']+" "+fund(f"(case ins [start {sI('[f0 purpose]')}])"),
        f"[#equalsData [f0 [f0 {W('(\\ v e [start '+sP('(case e error v)')+'])')}]] (case signers [start {sS}])]")
    # S2: loops for signers and payouts share a (k v e) step; inputs keep their own
    sf=f"(\\ k v e raw _ (case [#unListData raw] [(\\ g [g g]) (\\ s h t (case [#equalsData [k h] v] (case t [s s]) (case e error v)))]))"
    sf="(\\ k v e raw _ [start (\\ s h t (case [#equalsData [k h] v] (case t [s s]) (case e error v))) raw _])"
    sf="(\\ k v e [start (\\ s h t (case [#equalsData [k h] v] (case t [s s]) (case e error v)))])"
    D["S2-two"]=(dict(start=start,sf=sf),base['datum']+" "+fund(f"(case ins [start {sI('[f0 purpose]')}])"),
        f"[#equalsData [f0 [f0 {W(f'[sf {K}]')}]] (case signers [sf (\\ x x) [f0 datum] true])]")
    # H: every hit returns the item itself; leftovers checked at the call; flag tested only on a miss
    f=LOOP(f"(case [#equalsData [k h] v] [(\\ z (case c (case [#equalsData {cr('h')} {cr('z')}] z) z)) {REC}] h)","k v c")
    D["H-item"]=(dict(find=f),base['datum']+" "+fund("[f1 (case ins [find f0 [f0 purpose] false])]"),
        f"[#equalsData [f0 [f0 [f0 {W('(\\ v e (case e error [find '+K+' v true]))','range')}]]] (case signers [find (\\ x x) [f0 datum] true])]")
    # H2: credential accessor used for both sides of the miss test
    f=LOOP(f"(case [#equalsData [k h] v] [(\\ z (case [#equalsData [g h] [g z]] z)) {REC}] h)","k g v")
    D["H2-cmp"]=(dict(find=f),base['datum']+" "+fund(f"[f1 (case ins [find f0 (\\ i {cr('i')}) [f0 purpose]])]"),
        f"[#equalsData [f0 [f0 [f0 {W('(\\ v e (case e error [find '+K+' (\\ x x) v]))','range')}]]] (case signers [find (\\ x x) (\\ x x) [f0 datum]])]")
    f=LOOP(f"(case [#equalsData [k h] v] [(\\ z (case [#equalsData [g h] [g z]] z)) {REC}] h)","k v g")
    D["H3-cmpK"]=(dict(find=f.replace("k v g raw","k v e g raw").replace("] h)","] (case e error h))")),base['datum']+" "+fund(f"[f1 (case ins [find f0 [f0 purpose] true (\\ i {cr('i')})])]"),
        f"[#equalsData [f0 [f0 [f0 (case (case tag {OUTS} {EARLY('datum')}) [(case fields [find {K}] (\\ _ range)) (\\ x x)])]]] (case signers [find (\\ x x) [f0 datum] true (\\ x x)])]")
    return D
def ev(name,spec,show_=True):
    top,inner,final=spec; d=dict(f0=F0,f1=F1,ada=ADA,**top); best=None; rt=None
    for p in itertools.permutations(d):
        if 'find' in d and p.index('find')<max(p.index('f0'),p.index('f1')) and 'f0' in d['find']: continue
        s=text(d,p,inner,final)
        try: t=named(uplc.parse(s))
        except NameError: continue
        if rt is None:
            f=comp(t); rt=runtime(f)
            if rt is None: print(name,"FAILS an award"); return
        b=bitsof(t); a=award(b,rt)
        if best is None or a<best[0]: best=(a,b,s)
    return best[0],best[1],rt,sum(allowed(f,c)!=w for c,w in SU),best[2]
SU=suite(1500,7)
if __name__=="__main__":
    for n,s in designs().items():
        if len(sys.argv)>1 and n not in sys.argv[1:]: continue
        r=ev(n,s)
        if r: print(f"{n:12} award {r[0]:.0f} bits {r[1]} run {r[2]:.0f} diffs {r[3]}/{len(SU)}"); open(f"candidates/q11-packed/{n}.src","w").write(r[4]+"\n")
