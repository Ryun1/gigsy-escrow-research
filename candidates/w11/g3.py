from b import *
# a3: a search returns headList, so every verified search stands where a headList was needed anyway
def Sdefh(hit): return lam("p r", case(ap("#unListData", "r"), ap(lam("q", ap("q", "q")), lam("s h t", case(ap("p", "h"), case("t", ap("s", "s")), hit)))))
outs = hd(tl("tr"))
val = F(lam("_", "#headList"), hd("o"))
exp = con("tag", cons("w", cons(val, cons(con("tag","more"), "ns"))))
credf = F(lam("cd _", case(uc("cd"), "#dropList")), "w")
X = case(ap("#unMapData", "m"), ap("#ifThenElse", eq("cr", ap("S", eqp(exp), outs, credf))))
award = ap(lam("_", "unit"), S(F(lam("r o", case(eq("r","own"), "false", X))), "ins"))
refund = case("tag", "error", case(F(lam("x _", ap("#lessThanInteger", ui(hd("dl")), ui("x"))), "bd"), "error", "unit"))
fin = case(uc("red"), lam("tag rf", case("rf", lam("w more", award), refund)))
def whole(fin, hit="#headList"):
  k = lam("bd ns _ u", ap(lam("m", fin), case("u", ap("S", eqp("cr")))))
  k = lam("cr dl _ _ _", case(ap("#dropList","6","tr"), F(F(k))))
  k = lam("own d", case("d", F(F(k))))
  k = lam("ins tr r", case("r", lam("red p", case("p", F(k)))))
  return lam("c", let("F", Fdef, let("S", Sdefh(hit), F(F(k), "c"))))
if __name__=="__main__": write("a3", whole(fin))
