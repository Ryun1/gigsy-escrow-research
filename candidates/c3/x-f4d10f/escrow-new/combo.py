# sizes of every combination of hand-picked spellings (sizes only, no search); prints the smallest of each family
import sys, itertools
from pathlib import Path
sys.path.insert(0,"lab"); import uplc
SN="(\\ _ #headList)"
def prog(fam,w,snd,rr,loop,jj,cr):
    s="snd" if snd else SN
    oo=(lambda k: f"[OO {k}]") if jj else (lambda k: f"[O [O {k}]]")
    first=lambda x: f"(case [#unConstrData {x}] {s})"
    LOOP={0:"(\\ T raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [T h] (case t [s s]) #headList))]))",
          1:"(\\ T raw [(\\ s [(case [#unListData raw] s) s]) (\\ h t s (case [T h] [(case t s) s] #headList))])"}[loop]
    val=f"[O {s} [S [O (\\ r res (case [#equalsData r own] false (constr 1 res)))] ins]]"
    outs=f"(case tx {s})"; W="w" if w==0 else "[#headList fs]"
    def pay(k,nd): return f"[S [#equalsData [#constrData {k} [#mkCons {W} [#mkCons {val} [#mkCons {nd} cl]]]]] {outs}]"
    dl="[#unIData [#headList dl]]"
    if fam=="a1":   # the redeemers map waits; dropList proves the key, the redeemer's tag is the payment's
        c=first("w") if w==0 else "c"
        body=f"(case [#equalsData C [{pay('tag','[#constrData tag ex]')} (case [#unConstrData {c}] #dropList)]] #tailList)"
        A=f"(\\ w ex {body})" if w==0 else f"[O (\\ c _ ex {body})]"
        R=f"(case [#lessThanEqualsInteger [#unIData {first('bnd')}] {dl}] (\\ _ tag))" if rr==0 else f"[O (\\ s _ (case [#lessThanEqualsInteger [#unIData s] {dl}] (\\ _ tag))) bnd]"
        X=f"[(case [#unConstrData red] (\\ tag fs (case fs {A} {R}))) [#unMapData (case g [S [#equalsData C]])]]"
    else:           # the map's tail and the bound wait for chooseList
        c=first("w") if w==0 else "c"
        body=f"(case [#equalsData C (case [#unConstrData {c}] (\\ kt {pay('kt','[#constrData tag e]')}))] #chooseList)"
        A=f"(\\ w {body})" if w==0 else f"[O (\\ c _ {body})]"
        R=f"(\\ _ [O (\\ s _ (case [#lessThanEqualsInteger [#unIData s] {dl}] tag))])" if rr==0 else f"(\\ _ _ (case [#lessThanEqualsInteger [#unIData {first('bnd')}] {dl}] tag))"
        X=f"[(case [#unMapData (case g [S [#equalsData C]])] (\\ _ (case [#unConstrData red] (\\ tag fs (case fs {A} {R}))))) bnd]"
    info={0:lambda F:f"(case cr (\\ red i (case i [O (\\ own o _ (case o {F}))])))",
          1:lambda F:f"[(\\ red [O (\\ own o (case o {F})) (case cr {s})]) [#headList cr]]"}[cr]
    F4=f"(\\ C dl e _ (case [#dropList 6 tx] {oo('(\\ bnd cl _ g (case '+X+' error unit))')}))"
    binds="O (\\ k x (case [#unConstrData x] (\\ _ f (case f k)))) "+("snd "+SN+" " if snd else "")+("OO (\\ k [O [O k]]) " if jj else "")+"S "+LOOP
    return f"(let ({binds}) {oo('(\\ ins tx cr '+info(oo(F4))+')')})"
if __name__=="__main__":
    bits=uplc.bits if hasattr(uplc,"bits") else uplc.size
    rows=[]
    for o in itertools.product(["a1","s6"],[0,1],[0,1],[0,1],[0,1],[0,1],[0,1]):
        src=prog(*o); rows.append((bits(uplc.parse(src)),o,src))
    rows.sort(key=lambda r:r[0])
    for fam in ("a1","s6"):
        for i,(b,o,src) in enumerate([r for r in rows if r[1][0]==fam][:8]):
            print(b,o); (Path(__file__).parent/"combos"/f"combo-{fam}-{i}.src").write_text(src+"\n")
