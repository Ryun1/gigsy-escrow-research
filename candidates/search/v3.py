from build import *
W0="[(\\ w (case [#unListData raw] [w w])) (\\ s h t %s)]"
# rest is a list: nonempty for signers/outputs, the empty tail after purpose for inputs => flag
FLAG="(\\ k v raw c "+W0%"(case [#equalsData [k h] v] [(\\ z (case c (\\ _ _ z) (case [#equalsData [cred h] [cred z]] z))) (case t [s s])] h)"+")"
def ed(s,cr=True):
    if cr: s=s.replace("datum [f0 [f1 purpose]] ","").replace("[f1 datum]","[f1 [f0 [f1 purpose]]]").replace("[f0 datum]","[cred purpose]").replace("datum","purpose")
    return s.replace("(\\ purpose _\n","(\\ purpose nil\n")
c=dict(find=FLAG,sign="(case signers [find "+ID+" [f0 datum]])",outf="[find (\\ o (case [funded LOV_o] datum [f0 o])) addr]")
import itertools
def best(name,mk):
    b=None
    for order in itertools.permutations(['f0','f1','cred','ada','find']):
        try: t=uplc.parse(mk(" ".join(order)))
        except NameError: continue
        n=(uplc.size(t),uplc.bits(t))
        if b is None or n<b[0]: b=(n,mk(" ".join(order)))
    return show(name,b[1])
for lov in (False,True):
    best(f"T35-flag-lov{int(lov)}",lambda o:ed(skel(**c,order=o,lov=lov,own="[find f0 [f0 purpose] [#headList ins] nil]")))
    # inputs bound directly
    def m(o):
        s=ed(skel(**c,order=o,lov=lov,own="[find f0 [f0 purpose] inputs nil]"))
        s=s.replace("(case [#unConstrData tx] (\\ _ ins","(case (case [#unConstrData tx] #dropList) (\\ inputs rest").replace("[#dropList 7 ins]","[#dropList 6 rest]").replace("(case ins (\\ _ #tailList))","[#tailList rest]")
        return s
    best(f"T35-flag-inputs-lov{int(lov)}",m)
# per-order-of-input run cost of the base
import ctx
t=cost.load(D+"/base.src")
for i,cx in enumerate(ctx.AWARDS):
    r=uplc.evaluate(t,cx); print(i,r[3],round(r[1]*.0577+r[2]*.0000721),end=" | ")
