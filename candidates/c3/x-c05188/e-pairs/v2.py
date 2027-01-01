from pp import *
DLI = "[#unIData [#headList dl]]"; START = f"[#unIData (case [#unConstrData bnd] {N})]"
def payc(cred, N=N): return pay(N, cred)
def pick(t0, t1, cond, un=f"[#unMapData {MAP}]"):
    return prog(f"(case [(case fs (\\ w ex t [{C} {payc(f'[O {cond} w]')}]) [#lessThanEqualsInteger {START}]) [(case tag {t0} {t1}) {un}]] unit)")
show("pk1", pick("#tailList", f"(\\ _ {DLI})", "[#chooseList t]"))
show("pk2", pick("#tailList", f"(\\ _ {DLI})", "(\\ c s (case t s c))"))
show("pk3", pick("#tailList", f"(\\ _ {DLI})", "(\\ c _ (case t error c))"))
