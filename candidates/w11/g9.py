from b import *
from g3 import credf
from g6 import skel
import g6
def constr(i,*a): return f"(constr {i} {' '.join(a)})"
P = F(lam("r o", case(eq("r","own"), "false", constr(1,"o"))))      # a hit hands its output list to the search's headList
val = F(lam("_", "#headList"), S(P, "ins"))
exp = con("tag", cons("w", cons(val, cons(con("tag","more"), "ns"))))
outs = case("tr", lam("_", "#headList"))
award = case(eq("cr", ap("S", eqp(exp), outs, credf)), "z")
refund = case(F(lam("x _", ap("#lessThanEqualsInteger", ui("x"), ui(hd("dl")))), "bd"), "tag")
fin = case(case(uc("red"), lam("tag rf", case("rf", lam("w more", award), refund))), "error", "unit")
if __name__=="__main__": write("a9", skel(fin))
