from b import *
from g3 import Sdefh, outs, exp, credf
def prog(eqarg=lambda x: eq("cr", x), sdef=None):
  X = case(eqarg(ap("S", eqp(exp), outs, credf)), "z")
  award = ap(lam("_", "unit"), S(F(lam("r o", case(eq("r","own"), "false", X))), "ins"))
  refund = case("tag", "error", case(F(lam("x _", ap("#lessThanEqualsInteger", ui("x"), ui(hd("dl")))), "bd"), "unit"))
  fin = case(uc("red"), lam("tag rf", case("rf", lam("w more", award), refund)))
  k = lam("bd ns _ u", case(ap("#unMapData", case("u", ap("S", eqp("cr")))), lam("_ z", fin)))
  k = lam("cr dl _ _ _", case(ap("#dropList","6","tr"), F(F(k))))
  k = lam("own d", case("d", F(F(k))))
  k = lam("ins tr r", case("r", lam("red p", case("p", F(k)))))
  return let("F", Fdef, let("S", sdef or Sdefh("#headList"), F(F(k))))
if __name__=="__main__": write("a5", prog())
