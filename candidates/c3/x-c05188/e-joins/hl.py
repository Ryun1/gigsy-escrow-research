from parts import *
def hl(s): return s.replace("#headList","HD").replace("(let (W ","(let (HD #headList W ",1)
def two2(a,b): return S.prog(f"(case fs (\\ w ex {a}) {b})")
for n,s in dict(unit=S.prog("unit"),sig=S.prog(f"[(\\ _ unit) {S.SIG}]"),key=two2(f"[(\\ _ unit) {S.KEY()}]","unit"),start=two2("unit",f"[(\\ _ unit) {S.START}]")).items():
    a,b=P.price(s,ctx),P.price(hl(s),ctx); print(n,b[0]-a[0],[round((y-x)/STEP,2) for x,y in zip(runs(s),runs(hl(s)))])
