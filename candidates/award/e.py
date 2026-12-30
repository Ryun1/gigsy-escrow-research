import sys, itertools; sys.path.insert(0,'lab')
import uplc, cost
from v import val,F0,F1
W="(\\ k v [(\\ s [s s]) (\\ s l (case l (\\ h (case [#equalsData [k h] v] [s s] (\\ _ l))) unit))])"
CR="(\\ i [f0 [f0 [f1 i]]])"
def close(b): return b+")"*(b.count("(")-b.count(")"))
def run(name,body,helpers,save=None,arg="ctx"):
    out=None
    for lov in (0,1):
        h=dict(helpers)
        if lov: h.pop("ada",0); h["lov"]="(\\ o [#lookupCoin $ $ [#unValueData [f1 o]]])"
        best=None
        for p in itertools.permutations(h):
            s=val(close("(\\ ctx (let (%s) %s"%(" ".join(f"{n} {h[n]}" for n in p),body)),lov)
            try: t=uplc.parse(s)
            except NameError: continue
            k=uplc.bits(t)
            if best is None or k<best[0]: best=(k,s,p)
        try: r=cost.score(uplc.parse(best[1]))
        except (uplc.Fail,AssertionError) as e: print(f"{name:26} lov{lov}: FAILS {best[0]}b"); continue
        x=(r["award"],best[1]); out=min(out or x,x)
        print(f"{name:26} lov{lov}: award {r['award']} {r['bytes']}B {r['bits']}b {r['steps']:.1f} steps {best[2]}")
    if save and out: open(f"candidates/award/{save}.src","w").write(out[1]+"\n")
    return out
HD="(case (case [#unConstrData ctx] #dropList) (\\ tx rem (case rem (\\ red more (case more (\\ purpose nil (case [#unConstrData red] (\\ tag fields (case [#unConstrData tx] (\\ _ ins (case [#dropList 7 ins] (\\ range signers "
H0=[("f0",F0),("f1",F1),("ada","[#lookupCoin $ $]"),("find",W),("cred",CR)]
LE="[#lessThanEqualsInteger [#unIData [f0 [f0 [f0 range]]]] [#unIData [f1 [f0 [f1 purpose]]]]]"
raw=lambda x:f"[#unListData [#headList {x}]]"
EL="(\\ o (case [#lessThanEqualsInteger VAL([f1 i]) VAL(o)] red [f0 o]))"
OUT=f"[find {EL} addr {raw('(case ins (\\ _ #tailList))')}]"
SG=f"[find (\\ x x) [cred purpose] {raw('signers')}]"
if __name__=="__main__":
    A=f"(case fields (\\ addr end (case end error (case {OUT} (\\ _ _ [#equalsData [f0 [f0 addr]]])))))"
    R=f"(\\ _ (case fields error {LE}))"
    own=f"[find f0 [f0 purpose] {raw('ins')}]"
    run("E1",HD+f"(case {own} (\\ i t (case [(case tag {A} {R}) [#headList {SG}]] [find cred [cred i] t]))",H0,"e1")
    A2=f"(case fields (\\ addr end (case end error [#equalsData [f0 [f0 [f0 [#headList {OUT}]]]]])))"
    run("E1 output head",HD+f"(case {own} (\\ i t (case [(case tag {A2} {R}) [#headList {SG}]] [find cred [cred i] t]))",H0)
    A3=f"(case fields (\\ addr end (case end error (case {OUT} (\\ _ _ [#equalsData [f0 [f0 addr]] c])))))"
    R3=f"(case fields error {LE})"
    run("E1 signer case",HD+f"(case {own} (\\ i t (case {SG} (\\ c _ (case (case tag {A3} {R3}) [find cred [cred i] t]))",H0)
    # raw/_ wrapper inside find; the last search works on t, so give it a second entry
    W2="(\\ k v raw _ [walk k v [#unListData raw]])"
    H2=[("f0",F0),("f1",F1),("ada","[#lookupCoin $ $]"),("walk",W),("find",W2),("cred",CR)]
    OUT4=f"(case (case ins (\\ _ #tailList)) [find {EL} addr])"
    A4=f"(case fields (\\ addr end (case end error (case {OUT4} (\\ _ _ [#equalsData [f0 [f0 addr]]])))))"
    run("E2 two entries",HD+f"(case (case ins [find f0 [f0 purpose]]) (\\ i t (case [(case tag {A4} {R}) [#headList (case signers [find (\\ x x) [cred purpose]])]] [walk cred [cred i] t]))",H2)
