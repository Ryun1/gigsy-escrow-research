from b import *
pay = S(eqp(con("tag", cons("w", cons(
        F(lam("_ o", case("o", F(lam("_ v _", hd("v"))))), S(F(lam("r _", eq("r","own"))), "ins")),
        cons(con("tag","more"), "ns"))))), hd(tl("tr")))
bad = eq("cr", hd(F(F(lam("cd _ _", case(uc("cd"), "#dropList"))), pay)))
award = case(ap("#unMapData", hd("v")), ap("#ifThenElse", bad))
refund = case("tag", "error", F(lam("x _", ap("#lessThanInteger", ui(hd("dl")), ui("x"))), "bd"))
fin = case(case(uc("red"), lam("tag rf", case("rf", lam("w more", award), refund))), "error", "unit")
body = F(lam("ins tr", case(ap("#dropList","6","tr"), lam("time u", case("u", lam("sg v",
        ap(lam("_", F(F(lam("bd ns _", fin)), "time")), S(eqp("cr"), "sg"))))))), "tx")
prog = lam("c", let("F", Fdef, let("S", Sdef,
   F(lam("tx r", case("r", lam("red p", case("p", F(lam("own d", case("d", F(F(lam("cr dl _ _ _", body)))))))))), "c"))))
write("a1", prog)
