from b import *
from g9 import exp, outs, credf
from g3 import Sdefh
# a10: the branch of `case map` is chosen by the redeemer: an award hands it (ifThenElse BAD), so no name is needed for the map's tail
A = ap("#ifThenElse", eq("cr", ap("S", eqp(exp), outs, credf)))
R = lam("_ _", case(F(lam("x _", ap("#lessThanEqualsInteger", ui("x"), ui(hd("dl")))), "bd"), "tag"))
disp = case(uc("red"), lam("tag rf", case("rf", lam("w more", A), R)))
k = lam("bd ns _ u", case(case(ap("#unMapData", case("u", ap("S", eqp("cr")))), disp), "error", "unit"))
k = lam("cr dl _ _ _", case(ap("#dropList","6","tr"), F(F(k))))
k = lam("own d", case("d", F(F(k))))
k = lam("ins tr r", case("r", lam("red p", case("p", F(k)))))
write("a10", let("F", Fdef, let("S", Sdefh("#headList"), F(F(k)))))
