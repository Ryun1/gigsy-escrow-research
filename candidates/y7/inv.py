"""inv.py: inversions built on the 11,153 shape (found = headList). Writes .src and .hex (three builtins lab/uplc.py doesn't list are added here)"""
import sys
from mk import H
sys.path[:0]=[str(H.parent.parent/"lab"),str(H.parent.parent/"lab/r2"),str(H.parent/"r2-cross")]
import uplc; uplc.ARITY.update(mapData=1,mkPairData=2,mkNilPairData=1)
import enc
K="[#unListData (data 82d87980d87a80)]"; NONE="(data d87a80)"; OUTS="(case txr (\\ _ #headList))"
T="[O (\\ r res (case [#equalsData r OWN] false (constr 1 res)))]"
VAL="[O (\\ _ #headList) [S "+T+" ins]]"
DEFS="O (\\ k x (case [#unConstrData x] (\\ _ f (case f k)))) F [O (\\ a _ a)] S (\\ t r (case [#unListData r] [(\\ p [p p]) (\\ s h u (case [t h] (case u [s s]) #headList))]))"
START="[#unIData [F [F [F range]]]]"; DL="[#unIData [#headList dl]]"
LE=f"[#lessThanEqualsInteger {START} {DL}]"; LT=f"[#lessThanInteger {DL} {START}]"
wrap=lambda t,x: f"[#constrData {t} [#mkCons {x} nil]]"
keyl=lambda w: f"(case [#unConstrData [F {w}]] #dropList)"
def prog(body,own="own",named=False):
    return f"(let ({DEFS}) [O [O (\\ ins txr cr (case cr (\\ red more (case more [O (\\ own opt nil (case opt [O [O (\\ poster dl _ _ (case [#dropList 6 txr] (\\ range g (case [#unMapData RD] (\\ pair rest (case {body} error unit))))))]]))]))))]])".replace("RD","(case g [S [#equalsData poster]])").replace("OWN",own) if not named else prog("BODY",own).replace("(case [#unMapData (case g [S [#equalsData poster]])] (\\ pair rest (case BODY error unit)))","[(\\ rd (case "+body.replace("OWN",own)+" error unit)) (case g [S [#equalsData poster]])]")
P={}
W="[#mkCons "+VAL+" "+K+"]"
PAY=lambda tag,w: f"[#constrData {tag} [#mkCons {w} {W}]]"
aft=f"(case [#unConstrData red] (\\ tag fs (case fs AWARD (case {LE} tag))))"
P["a-rebuild-two-eq"]=prog(f"(case [#equalsData red {NONE}] (case [#equalsData poster [S [O (\\ a t (case [#equalsData red {wrap(0,'a')}] false (case [#equalsData [#constrData 0 t] [#constrData 0 {W}]] false (constr 1 {keyl('a')}))))] {OUTS}]] (case rest error true)) {LT})")
P["b-rebuild-one-eq"]=prog(f"(case [#equalsData red {NONE}] (case [#equalsData poster [S [O (\\ a t (case [#equalsData [#constrData 0 [#mkCons red {W}]] [#constrData 0 [#mkCons {wrap(0,'a')} t]]] false (constr 1 {keyl('a')})))] {OUTS}]] (case rest error true)) {LT})")
P["c-rebuild-from-red"]=prog(f"(case [#equalsData red {NONE}] [(\\ w (case [#equalsData red {wrap(0,'w')}] error (case [#equalsData poster [S [#equalsData {PAY('0','w')}] {OUTS} {keyl('w')}]] (case rest error true)))) [F red]] {LT})".replace("] error (case [#eq","] false (case [#eq"))
ent="[#mapData [#mkCons [#mkPairData "+wrap(1,"own")+" "+wrap(0,"w")+"] [#mkNilPairData unit]]]"
P["d-rebuild-entry"]=prog(aft.replace("AWARD",f"(\\ w _ (case [#equalsData rd {ent}] false (case [#equalsData poster [S [#equalsData {PAY('0','w')}] {OUTS} {keyl('w')}]] true)))"),named=True)
P["e-read-entry"]=prog(aft.replace("AWARD",f"(\\ _ _ (case pair [O (\\ mine _ red (case [#unConstrData red] (\\ tag fs (case fs (\\ w (case rest error (case [#equalsData poster [S [#equalsData {PAY('tag','w')}] {OUTS} {keyl('w')}]] #nullList)))))))]))").replace("(\\ mine _ red","(\\ mine _ red"),own="mine")
P["f-tail-of-output"]=prog(aft.replace("AWARD",f"(\\ w (case rest error (case [#equalsData poster [S [O (\\ a t (case [#equalsData a w] false [#equalsData [#constrData tag t] [#constrData 0 {W}]]))] {OUTS} {keyl('w')}]] #nullList)))"))
for n,s in P.items():
    try: t=uplc.parse(s)
    except Exception as e: print(n,type(e).__name__,e); continue
    (H/f"UNSAFE-inv-{n}.src").write_text(s+"\n"); (H/f"UNSAFE-inv-{n}.hex").write_text(enc.enc(t)+"\n")
