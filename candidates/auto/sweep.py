from hand import *; import itertools, sys
Sx=suite(4000,9)
print('marker/other suite',len(Sx),'allowed',sum(w for _,w in Sx))
def test(s): f=comp(named(uplc.parse(s))); return sum(allowed(f,a)!=w for a,w in Sx)
F0="(\\ x (case [#unConstrData x] (\\ _ #headList)))"; F1="(\\ x [#headList (case [#unConstrData x] (\\ _ #tailList))])"; ID="(\\ x x)"
OPT=dict(ffc=(0,1),ffo=(0,1),ffr=(0,1),lov=(0,1),ef=(0,1),mark=("datum","f1f0","red"),ea=(0,1),dl=(1,0))
def build(o,order):
    g=lambda k:o[k]
    L=(lambda e:f"[ada {e}]") if g('lov') else (lambda e:f"[ada [#unValueData [f1 {e}]]]")
    ADAF="(\\ o [#lookupCoin $ $ [#unValueData [f1 o]]])" if g('lov') else "[#lookupCoin $ $]"
    T=lambda u:(lambda e:f"[ff {e}]") if u else (lambda e:f"[f0 [f0 {e}]]")
    EQ=f"[#equalsData {T(g('ffc'))('[f1 h]')} {T(g('ffc'))('z')}]"
    M=f"[(\\ z (case (case c {EQ} false) z)) (case t [s s])]" if g('ef') else f"[(\\ z (case c (case {EQ} z) z)) (case t [s s])]"
    test_="[e [k h]]" if g('ea') else "[#equalsData [k h] v]"
    find=f"(\\ k v c raw _ [(\\ w (case [#unListData raw] [w w])) (\\ s h t (case {test_} {M} (case c [f1 h] v)))])"
    if g('ea'): find=f"(\\ k v c raw _ (let (e [#equalsData v] w (\\ s h t (case {test_} {M} (case c [f1 h] v)))) (case [#unListData raw] [w w])))"
    defs=dict(f0=F0,f1=F1,ff="(\\ x [f0 [f0 x]])",ada=ADAF,find=find)
    b=" ".join(f"{n} {defs[n]}" for n in order)
    if g('dl'): d="datum [f0 [f1 purpose]]"; cr="[f0 datum]"; dd="[f1 datum]"
    else: d=""; cr=("[ff [f1 purpose]]" if g('ffc') or g('ffo') or g('ffr') else "[f0 [f0 [f1 purpose]]]"); dd="[f1 [f0 [f1 purpose]]]"
    E={"datum":f"(\\ o (case [funded {L('o')}] datum [f0 o]))","red":f"(\\ o (case [funded {L('o')}] red [f0 o]))","f1f0":f"(\\ o [(case [funded {L('o')}] f1 f0) o])"}[g('mark')]
    return f"""(\\ ctx (let ({b})
 (case (case [#unConstrData ctx] #dropList) (\\ tx rem (case rem (\\ red more (case more (\\ purpose nil
 (case [#unConstrData red] (\\ tag fields (case [#unConstrData tx] (\\ _ ins (case [#dropList 7 ins] (\\ range signers
 (let ({d} funded [#lessThanEqualsInteger {L("(case ins [find f0 [f0 purpose] false])")}])
  (case [(case tag [#equalsData {T(g('ffo'))(f"(case (case ins (\\ _ #tailList)) (case fields [find {E}]))")}]
     (\\ _ (case fields error [#lessThanEqualsInteger [#unIData [f0 {T(g('ffr'))('range')}]] [#unIData {dd}]])))
   (case signers [find {ID} {cr} true])] unit))))))))))))))))"""
if __name__=="__main__":
    rows=[]
    for vals in itertools.product(*OPT.values()):
        o=dict(zip(OPT,vals))
        if not o['dl'] and o['mark']=='datum': continue
        names=['f0','f1']+(['ff'] if o['ffc'] or o['ffo'] or o['ffr'] else [])+['ada','find']; best=None; rt=None
        for order in itertools.permutations(names):
            try: t=named(uplc.parse(build(o,order)))
            except NameError: continue
            if rt is None: rt=runtime(comp(t))
            if rt is None: break
            b=bitsof(t); v=(award(b,rt),b,round(rt,1),{k:x for k,x in o.items() if x not in (0,)},' '.join(order))
            if best is None or v[:2]<best[:2]: best=(*v,build(o,order))
        if best: rows.append(best)
    rows.sort(key=lambda r:r[:2])
    for r in rows[:10]: print(*r[:5],'diffs',test(r[5]))
    (Path(__file__).parent/'sweep-best.src').write_text(rows[0][5])
