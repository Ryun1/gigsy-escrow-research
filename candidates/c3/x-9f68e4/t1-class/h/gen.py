"""gen.py: tom-5001's layout with the two lists swapped (keys outside, signers' closure made anew only for a key that has to follow a missing one), and variants"""
from pathlib import Path
H=Path(__file__).resolve().parent
K="[#unListData (case [#unConstrData [#headList (case [#unConstrData (case r (\\ _ #headList))] #dropList)]] (\\ _ #headList))]"
S="[#unListData [#headList (case [#unConstrData tx] (\\ _ [#dropList 8]))]]"
T="[#equalsByteString [#unBData x] [#unBData y]]"; D="[#equalsData x y]"
ctxa=lambda b: f"(\\ c (case [#unConstrData c] (\\ _ f (case f (\\ tx r {b})))))"
ctxb=lambda b: f"(\\ c (case (case [#unConstrData c] #dropList) (\\ tx r {b})))"
def core(K,S,T): return f"[(\\ o [(\\ t [(\\ _ unit) (case (case {K} t) t)]) [o (\\ s y n x (case {T} [(case n [s s] (\\ _ m (case m [o s]))) x] (\\ m m)))]]) (\\ w (case {S} [w w]))]"
for n,c in (('a',ctxa),('b',ctxb)):
    for q,t in (('',T),('d',D)):
        (H/f'sw-{n}{q}.src').write_text(c(core(K,S,t))+'\n')
        # the signers' field caught as a closed cell first
        (H/f'sw-{n}s{q}.src').write_text(c(f"(case (case [#unConstrData tx] (\\ _ [#dropList 8])) (\\ g _ {core(K,'[#unListData g]',t)}))")+'\n')
# Tom's own, exact: the first key's closure t is handed along on the stack, so the keys are read once (v2); or the keys' list is named (v1)
F2="(\\ s x n y (case T [(case n [s s] (\\ _ m t [(case m t) t])) y] (\\ m t m)))"
F1="(\\ s x n y (case T [(case n [s s] (\\ _ m (case m [o s]))) y] (\\ m m)))"
for n,c in (('a',ctxa),('b',ctxb)):
    for q,t in (('',T),('d',D)):
        v2=f"[(\\ t [(\\ _ unit) [(case [(case {S} t) t] t) t]]) [(\\ s (case {K} [s s])) {F2}]]".replace('case T',f'case {t}')
        v1=f"[(\\ o [(\\ t [(\\ _ unit) (case (case {S} t) t)]) [o {F1}]]) (\\ w (case ks [w w]))]".replace('case T',f'case {t}')
        (H/f'v2-{n}{q}.src').write_text(c(v2)+'\n'); (H/f'v1-{n}{q}.src').write_text(c(f"[(\\ ks {v1}) {K}]")+'\n')
