from b import *
import g6
from g6 import *
pay7 = case(tl("tr"), ap("S", eqp(exp)))
P7 = F(lam("r o", case(eq("r","own"), "false", ap(lam("_", "z"), pay7))))
award7 = eq("cr", ap("S", P7, "ins", credf))
fin7 = case(case(uc("red"), lam("tag rf", case("rf", lam("w more", award7), refund))), "unit")
if __name__=="__main__": write("a7", skel(fin7))
