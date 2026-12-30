"""d-exists: a single function. G u k x: some cell (h, t) of the list u x has k h t true, else fail. Opening is a hit at the first cell."""
G="(\\ u k x (case [u x] [(\\ p [p p]) (\\ s h t (case [k h t] (case t [s s] false) true))]))"
FI="(\\ x (case [#unConstrData x] (\\ _ fs fs)))"
lam=lambda v,b:f"(\\ {v} {b})"
app=lambda *a:"["+" ".join(a)+"]"
case=lambda *a:"(case "+" ".join(a)+")"
def O(v,b,x): return app("O",lam(v,b),x)
def S(v,b,x): return app("G","#unListData",lam(v,b),x)
def build(tail_of=case("txr",lam("_","#headList"))):
    exp=app("#constrData","tag",app("#mkCons","w",app("#mkCons",app("#headList","money"),"[#unListData (data 82d87980d87a80)]")))
    pay=S("h _",app("#equalsData","h",exp),tail_of)
    inp=S("i _",O("r res",case(app("#equalsData","r","own"),"false",case("res",lam("o _",O("_ money",pay,"o")))),"i"),"ins")
    win=O("c _",case(app("#unConstrData","c"),lam("kt fs",case("kt",case(app("#equalsData",app("#headList","fs"),"poster"),"true")))),"w")
    award=lam("w more2",case("more2","error",case("[#unMapData rd]",lam("_ others",case("others","error",case(win,"error",inp))))))
    ref=O("lb _",O("ex _",O("st _",case("[#lessThanEqualsInteger [#unIData st] [#unIData [#headList dl]]]",case("tag","error","true")),"ex"),"lb"),"range")
    body=case(app("#dropList","6","txr"),lam("range g",case("g",lam("sg g2",case(S("h _","[#equalsData h poster]","sg"),"error",
        case("g2",lam("rd _",case("[#unConstrData red]",lam("tag fields",case("fields",award,ref)))))))))) 
    b=O("own opt",case("opt",lam("som _",O("dat _",O("poster dl",body,"dat"),"som"))),"info")
    ctx=O("tx cr",O("ins txr",case("cr",lam("red more",case("more",lam("info _",b)))),"tx"),"ctx")
    return f"[(\\ G [(\\ O (\\ ctx (case {ctx} error unit))) [G {FI}]]) {G}]\n"
open("d-exists.src","w").write(build())
