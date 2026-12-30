from hand import *; import itertools, sys, multiprocessing as mp
from sweep import test
OPT=dict(ff=("","c","o","r","co","cr","or","cor"),lov=(0,1),ef=(0,1),mark=("datum","red"),dl=(1,0),hv=(0,1),cr=(0,1),hd=(0,1),tl=(0,1),sel=(0,1))
def build(o):
    hdv="hd" if o['hd'] else "#headList"; tlv="tl" if o['tl'] else "#tailList"
    F0=f"(\\ x (case [#unConstrData x] (\\ _ {hdv})))"; F1=f"(\\ x [{hdv} (case [#unConstrData x] (\\ _ {tlv}))])"; ID="(\\ x x)"
    L=(lambda e:f"[ada {e}]") if o['lov'] else (lambda e:f"[ada [#unValueData [f1 {e}]]]")
    ADAF="(\\ o [#lookupCoin $ $ [#unValueData [f1 o]]])" if o['lov'] else "[#lookupCoin $ $]"
    T=lambda u:(lambda e:f"[ff {e}]") if u in o['ff'] else (lambda e:f"[f0 [f0 {e}]]")
    C=(lambda e:f"[cred {e}]") if o['cr'] else (lambda e:T('c')(f"[f1 {e}]"))
    zc=C('z') if o['hv'] else T('c')('z')
    EQ=f"[#equalsData {C('h')} {zc}]"
    M=f"[(\\ z (case (case c {EQ} false) z)) (case t [s s])]" if o['ef'] else f"[(\\ z (case c (case {EQ} z) z)) (case t [s s])]"
    if o['hv']: H="h"
    elif o['sel']: H="[(case c f1 k) h]"
    else: H="(case c [f1 h] v)"
    find=f"(\\ k v c raw _ [(\\ w (case [#unListData raw] [w w])) (\\ s h t (case [#equalsData [k h] v] {M} {H}))])"
    defs=dict(f0=F0,f1=F1,ff="(\\ x [f0 [f0 x]])",ada=ADAF,find=find,hd="#headList",tl="#tailList",cred=f"(\\ i {T('c')('[f1 i]')})")
    if o['dl']: d="datum [f0 [f1 purpose]]"; cr="[f0 datum]"; dd="[f1 datum]"
    else: d=""; cr=("[ff [f1 purpose]]" if o['ff'] else "[f0 [f0 [f1 purpose]]]"); dd="[f1 [f0 [f1 purpose]]]"
    E=f"(\\ o (case [funded {L('o')}] {o['mark']} [f0 o]))"
    own="(case ins [find f0 [f0 purpose] false])"
    if o['hv']: own=f"[f1 {own}]"
    outs=f"(case (case ins (\\ _ {tlv})) (case fields [find {E}]))"
    if o['hv']: outs=f"[f0 {outs}]"
    body=f"""(case (case [#unConstrData ctx] #dropList) (\\ tx rem (case rem (\\ red more (case more (\\ purpose nil
 (case [#unConstrData red] (\\ tag fields (case [#unConstrData tx] (\\ _ ins (case [#dropList 7 ins] (\\ range signers
 (let ({d} funded [#lessThanEqualsInteger {L(own)}])
  (case [(case tag [#equalsData {T('o')(outs)}]
     (\\ _ (case fields error [#lessThanEqualsInteger [#unIData [f0 {T('r')('range')}]] [#unIData {dd}]])))
   (case signers [find {ID} {cr} true])] unit))))))))))))))"""
    names=(["hd"] if o['hd'] else [])+(["tl"] if o['tl'] else [])+["f0","f1"]+(["ff"] if o['ff'] else [])+(["cred"] if o['cr'] else [])+["ada","find"]
    return names,defs,body
DEP=dict(hd=(),tl=(),f0=("hd",),f1=("hd","tl"),ff=("f0",),cred=("ff","f0","f1"),ada=("f0","f1"),find=("f0","f1","ff","cred"))
def do(vals):
    o=dict(zip(OPT,vals))
    if not o['dl'] and o['mark']=='datum': return None
    if o['ff']=="c" and o['cr'] : return None
    if o['cr'] and not o['hv']: return None
    if o['hv'] and o['sel']: return None
    names,defs,body=build(o); rt=None; best=None
    pre=[n for n in names if n in('hd','tl')]; hot=[n for n in names if n not in pre]
    for order in itertools.permutations(hot):
        order=(*pre,*order)
        if any(d in order[i+1:] for i,n in enumerate(order) for d in DEP[n] if not(n=='ada' and not o['lov'])): continue
        s="(\\ ctx (let ("+" ".join(f"{n} {defs[n]}" for n in order)+")\n "+body+"))"
        t=named(uplc.parse(s))
        if rt is None: rt=runtime(comp(t))
        if rt is None: return ('FAIL',o)
        b=bitsof(t); v=(award(b,rt),b,round(rt,1))
        if best is None or v<best[0]: best=(v,{k:x for k,x in o.items() if x not in (0,"")},' '.join(order),s)
    return best
if __name__=="__main__":
    with mp.get_context("fork").Pool(4) as P_: rows=[r for r in P_.imap_unordered(do,itertools.product(*OPT.values()),chunksize=16) if r]
    print('fails',sum(r[0]=='FAIL' for r in rows)); rows=[r for r in rows if r[0]!='FAIL']; rows.sort(key=lambda r:r[0]); print(len(rows))
    for r in rows[:14]: print(*r[:3],'diffs',test(r[3]))
    (Path(__file__).parent/'sweep2-best.src').write_text(rows[0][3])
