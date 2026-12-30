"""Safe repairs of the opener design. Each variant sweeps let order, funded/lov/ff choices; exact bits and steps."""
import sys, itertools
sys.path.insert(0,'candidates/auto')
from core import *
HD="#headList"
def prog(v,o,order):
    two=(lambda e:f"[ff {e}]") if o['ff'] else (lambda e:f"[f0 [f0 {e}]]")
    L=(lambda e:f"[ada {e}]") if o['lov'] else (lambda e:f"[ada [#unValueData [f1 {e}]]]")
    d=dict(f0="(\\ x (case [#unConstrData x] (\\ _ #headList)))",f1="(\\ x [#headList (case [#unConstrData x] (\\ _ #tailList))])",ff="(\\ x [f0 [f0 x]])",
      ada="(\\ o [#lookupCoin $ $ [#unValueData [f1 o]]])" if o['lov'] else "[#lookupCoin $ $]")
    LE=f"[#lessThanEqualsInteger [#unIData {two('[f0 range]')}] [#unIData [f1 datum]]]"
    EQ=f"[#equalsData {two('[f1 h]')} {two('[f1 z]')}]"
    loop=lambda M,H:f"[(\\ w (case [#unListData raw] [w w])) (\\ s h t (case [#equalsData [k h] v] [(\\ z {M}) (case t [s s])] {H}))]"
    K=f"(\\ o (case [funded {L("o")}] red [f0 o]))"; REF=f"(case c error (\\ _ {LE}))"
    CL=f"[#equalsData {two('v')}]"; OUTS="(case ins (\\ _ #tailList))"
    ins,red,sig="[find f0 purpose]","[find %s red]"%K,"[find (\\ x x) datum]"; W=None; S=None
    if v=="orig":   # unsafe on junk datums, for reference
        find=f"(\\ k x raw _ (case [#unConstrData x] (\\ c vl (case vl (\\ v r {loop(f'(case c z (case {EQ} z))',f'(case r (\\ _ _ h) (case c {CL}))')}) {REF}))))"
    elif v=="c3":   # callers open; signers pass their own mode number 2
        find=f"(\\ k c vl raw _ (case vl (\\ v r {loop(f'(case c z (case {EQ} z) z)',f'(case c (case r error {CL}) h h)')}) {REF}))"
        ins="(case [#unConstrData purpose] [find f0])"; red=f"(case [#unConstrData red] [find {K}])"; sig="(case [#unConstrData datum] (\\ _ [find (\\ x x) 2]))"
    elif v=="cons": # signers rebuild a clean one-field list, answer is the value searched for
        find=f"(\\ k c vl raw _ (case vl (\\ v r {loop(f'(case c z (case {EQ} z))','(case c (case r error v) h)')}) (case c error (case {LE} purpose))))"
        ins="(case [#unConstrData purpose] [find f0])"; red=f"(case [#unConstrData red] [find {K}])"; sig="[find (\\ x x) 0 [#mkCons [f0 datum] nil]]"
        W=lambda R,S:f"[#equalsData {two(R)} {S}]"
    elif v=="c3x":   # c3 with the whole payment credential compared: exact on script winners too
        find=f"(\\ k c vl raw _ (case vl (\\ v r {loop(f'(case c z (case {EQ} z) z)','(case c (case r error [#equalsData [f0 v]]) h h)')}) {REF}))"
        ins="(case [#unConstrData purpose] [find f0])"; red=f"(case [#unConstrData red] [find {K}])"; sig="(case [#unConstrData datum] (\\ _ [find (\\ x x) 2]))"
        W=lambda R,S:f"[{R} [#constrData zero [#mkCons {S} nil]]]"
    elif v=="c3l":  # c3 made exact with q11's tag choice: key winners give bytes, script winners a list
        CX="[#equalsData (case [#unConstrData [f0 v]] (\\ t (case t #headList #listData)))]"
        find=f"(\\ k c vl raw _ (case vl (\\ v r {loop(f'(case c z (case {EQ} z) z)',f'(case c (case r error {CX}) h h)')}) {REF}))"
        ins="(case [#unConstrData purpose] [find f0])"; red=f"(case [#unConstrData red] [find {K}])"; sig="(case [#unConstrData datum] (\\ _ [find (\\ x x) 2]))"
    elif v=="consx": # signers search from a rebuilt [key]; that same list then makes the credential
        find=f"(\\ k c vl raw _ (case vl (\\ v r {loop(f'(case c z (case {EQ} z))','(case c (case r error vl) h)')}) (case c error (case {LE} fields))))"
        ins="(case [#unConstrData purpose] [find f0])"; red=f"(case [#unConstrData red] [find {K}])"; sig="[find (\\ x x) zero [#mkCons [f0 datum] nil]]"
        find=find.replace("(case "+LE+" fields)",f"(case {LE} more)")
        W=lambda R,S:f"[#equalsData [f0 [#headList {R}]] [#constrData zero {S}]]"
    elif v=="wrap": # signers search from Some datum (always tag 0, one field); k turns the poster's key into the datum
        find=f"(\\ k x raw _ (case [#unConstrData x] (\\ c vl (case vl (\\ v r {loop(f'(case c z (case {EQ} z))','(case c (case r error v) h)')}) (case c error (case {LE} purpose))))))"
        sig="[find (\\ x (case [#equalsData x [f0 datum]] red datum)) [f1 purpose]]"; W=lambda R,S:f"[#equalsData {two(R)} [f0 {S}]]"
    elif v=="flag": # extra mode argument for signers only
        find=f"(\\ k m x raw _ (case [#unConstrData x] (\\ c vl (case vl (\\ v r {loop(f'(case m (case c z (case {EQ} z)) z)',f'(case m (case c (case r error {CL}) h) h)')}) {REF}))))"
        ins="[find f0 false purpose]"; red=f"[find {K} false red]"; sig="[find (\\ x x) true datum]"
    elif v=="own":  # signers get their own small loop
        find=f"(\\ k x raw _ (case [#unConstrData x] (\\ c vl (case vl (\\ v r {loop(f'(case c z (case {EQ} z))',f'(case c (case r error {CL}) h)')}) {REF}))))"
        S="[(\\ w (case [#unListData sg] [w w])) (\\ s h t (case [#equalsData h [f0 datum]] (case t [s s]) h))]"
    S=S and f"(case signers (\\ sg _ {S}))" or f"(case signers {sig})"
    R=f"(case {OUTS} {red})"; T=W(R,S) if W else f"[{R} {S}]"
    lets=f"datum [f0 [f1 purpose]] find {find} funded [#lessThanEqualsInteger {L(f'[f1 (case ins {ins})]')}]"
    lets=(f"ada {d['ada']} "+lets if o['pos']==1 else lets.replace(" funded [#less",f" ada {d['ada']} funded [#less") if o['pos']==2 else lets)
    b=f"(case {T} unit)"
    return f"(\\ ctx (let ({' '.join(n+' '+d[n] for n in order)}) (case (case [#unConstrData ctx] #dropList) (\\ tx rem (case rem (\\ red more (case more (\\ purpose nil (case [#unConstrData tx] (\\ zero ins (case [#dropList 7 ins] (\\ range signers (let ({lets}) {b})))))))))))))"
if __name__=="__main__":
    S=suite(600,9)
    for v in (sys.argv[1:] or ("orig","c3","cons","wrap","flag","own")):
        best=None
        for ff,lov,pos in itertools.product((0,1),(0,1),(0,1,2)):
            names=["f0","f1"]+(["ff"] if ff else [])+(["ada"] if pos==0 else [])
            for p in itertools.permutations(names):
                if ff and p.index("ff")<p.index("f0"): continue
                if lov and pos==0 and p.index("ada")<p.index("f1"): continue
                s=prog(v,dict(ff=ff,lov=lov,pos=pos),p); t=named(uplc.parse(s)); rt=runtime(comp(t))
                if rt is None: continue
                b=bitsof(t); a=award(b,rt)
                if best is None or a<best[0]: best=(a,b,rt,(ff,lov,pos,p),s)
        if best is None: print(v,"FAILS awards"); continue
        f=comp(named(uplc.parse(best[4]))); print(v,f"award {best[0]:.1f} bits {best[1]} run {best[2]:.0f} smooth {5.5*best[1]+best[2]:.0f}",best[3],"diffs",sum(allowed(f,c)!=w for c,w in S),"/",len(S))
        open(f"candidates/q9-opener/{v}.src","w").write(best[4]+"\n")
