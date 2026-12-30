from b import *
from g3 import Sdefh, credf
outs = case("tr", lam("_", "#headList"))
val = F(lam("_", "#headList"), hd("o"))
exp = con("tag", cons("w", cons(val, cons(con("tag","more"), "ns"))))
def skel(fin, S0=None, F0=None):
  k = lam("bd ns _ u", case(ap("#unMapData", case("u", ap("S", eqp("cr")))), lam("_ z", fin)))
  k = lam("cr dl _ _ _", case(ap("#dropList","6","tr"), F(F(k))))
  k = lam("own d", case("d", F(F(k))))
  k = lam("ins tr r", case("r", lam("red p", case("p", F(k)))))
  return let("F", F0 or Fdef, let("S", S0 or Sdefh("#headList"), F(F(k))))
P = F(lam("r o", case(eq("r","own"), "false", ap(lam("_", "z"), S(eqp(exp), outs)))))
award = eq("cr", ap("S", P, "ins", credf))
refund = case("tag", "error", F(lam("x _", ap("#lessThanEqualsInteger", ui("x"), ui(hd("dl")))), "bd"))
fin = case(case(uc("red"), lam("tag rf", case("rf", lam("w more", award), refund))), "unit")
if __name__=="__main__": write("a6", skel(fin))
