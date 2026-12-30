from b import *
# a2: hit is unit; the input's own test carries the rest of the award
Sd = lam("p r", case(ap("#unListData", "r"), ap(lam("q", ap("q", "q")), lam("s h t", case(ap("p", "h"), case("t", ap("s", "s")), "unit")))))
val = case("o", F(lam("_ v _", hd("v"))))
pay = S(eqp(con("tag", cons("w", cons(val, cons(con("tag","more"), "ns"))))), hd(tl("tr")))
bad = eq("cr", hd(F(lam("cd _", case(uc("cd"), "#dropList")), "w")))
X = case(ap("#unMapData", hd("v")), ap("#ifThenElse", bad))
award = S(F(lam("r o", case(eq("r","own"), "false", case(pay, X)))), "ins")
refund = case("tag", "error", case(F(lam("x _", ap("#lessThanInteger", ui(hd("dl")), ui("x"))), "bd"), "error", "unit"))
fin = case(uc("red"), lam("tag rf", case("rf", lam("w more", award), refund)))
body = F(lam("ins tr", case(ap("#dropList","6","tr"), lam("time u", case("u", lam("sg v",
        case(S(eqp("cr"), "sg"), F(F(lam("bd ns _", fin)), "time"))))))), "tx")
prog = lam("c", let("F", Fdef, let("S", Sd,
   F(lam("tx r", case("r", lam("red p", case("p", F(lam("own d", case("d", F(F(lam("cr dl _ _ _", body)))))))))), "c"))))
write("a2", prog)
