import re
b=open("candidates/y0/base-11153.src").read(); y=open("candidates/r2-cross/y5.src").read()
def var(s,mode,X="(\\ _ error)"):
    if mode=="null": return s.replace("(\\ w extra ","(\\ w ").replace("(case rest error extra)","(case rest error #nullList)")
    s=s.replace("(\\ _ rest (case (case [#unConstrData red]","(\\ _ (case [#unConstrData red]").replace("(\\ w extra ","(\\ w ").replace("(case rest error extra)","#chooseList")
    s=s.replace("]]] fields)))) error unit)))","]]] (\\ _ _ fields)))))) "+X+"] error unit)").replace("]]] tag)))) error unit)))","]]] (\\ _ _ tag)))))) "+X+"] error unit)")
    return s.replace("(case [#unMapData (case g","(case [(case [#unMapData (case g")
for n,s in (("b",b),("y",y)):
    open(f"candidates/y1/{n}-null.src","w").write(var(s,"null")); open(f"candidates/y1/{n}-choose.src","w").write(var(s,"c"))
