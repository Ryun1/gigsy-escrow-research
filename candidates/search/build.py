"""Variants of the search and of the single-lock check. Prints local cost, writes .src files."""
import sys, os
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D+'/../../lab')
import uplc, cost
F0="(\\ x (case [#unConstrData x] (\\ _ #headList)))"
F1="[#headList (case [#unConstrData x] (\\ _ #tailList))]"
F1="(\\ x "+F1+")"
CRED="(\\ i [f0 [f0 [f1 i]]])"; ID="(\\ x x)"
REFUND="(case fields error [#lessThanEqualsInteger [#unIData [f0 [f0 [f0 range]]]] [#unIData [f1 datum]]])"
OUTS="(case ins (\\ _ #tailList))"
FIND="""(\\ cmp k v raw _ [(\\ w (case [#unListData raw] [w w])) (\\ s h t (case [#equalsData [k h] v]
  [(\\ z (case [#equalsData [cmp h] [cmp z]] z)) (case t [s s])] h))])"""
def skel(find=FIND, own="(case ins [find "+CRED+" f0 [f0 purpose]])", sign="(case signers [find "+ID+" "+ID+" [f0 datum]])",
         outf="[find "+ID+" (\\ o (case [funded LOV_o] datum [f0 o])) addr]", paid="[(\\ _ [f0 [f0 addr]]) OUT]", pre="", extra="", lov=False, let="let",
         award="(case fields (\\ addr end (case end error [#equalsData PAID])))", refund="(\\ _ "+REFUND+")", final="(case [(case tag AWARD REFUND) SIGN] unit)", binds="", order="f0 f1 ada find", body=None):
    if lov: A="(\\ o [#lookupCoin $ $ [#unValueData [f1 o]]])"; L=lambda e:f"[ada {e}]"
    else: A="[#lookupCoin $ $]"; L=lambda e:f"[ada [#unValueData [f1 {e}]]]"
    defs=dict(f0=F0,f1=F1,ada=A,find=find)
    if 'cred' in order: defs['cred']=CRED
    b=" ".join(f"{n} {defs[n]}" for n in order.split())
    s=f"""(\\ ctx ({let} ({b} {extra})
 (case (case [#unConstrData ctx] #dropList) (\\ tx rem (case rem (\\ red more (case more (\\ purpose _
 (case [#unConstrData red] (\\ tag fields (case [#unConstrData tx] (\\ _ ins (case [#dropList 7 ins] (\\ range signers
 (let (datum [f0 [f1 purpose]] {pre} funded [#lessThanEqualsInteger {L("[f1 OWN]")}] {binds})
  FINAL)))))))))))))))"""
    s=s.replace("FINAL",final).replace("AWARD",award).replace("REFUND",refund).replace("SIGN",sign).replace("PAID",paid).replace("OUT",f"(case {OUTS} {outf})").replace("OWN",own).replace("LOV_o",L("o"))
    return s
def show(name, s, write=True):
    t=uplc.parse(s)
    try: r=cost.score(t)
    except uplc.Fail: print(f"{name:28} FAILS"); return None
    print(f"{name:28} award {r['award']} bytes {r['bytes']} bits {r['bits']} spare {8*(r['bytes']-2)-r['bits']} steps {r['steps']:.1f} run {r['mem']*.0577+r['cpu']*.0000721:.0f}  smooth {r['award']-44*r['bytes']+5.5*r['bits']+88:.0f}")
    if write: open(f"{D}/{name}.src","w").write(s)
    return r
