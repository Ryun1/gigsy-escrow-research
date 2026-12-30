"""tiny combinators that write lab/uplc.py notation"""
def lam(vs, b): return f"(\\ {vs} {b})"
def ap(*a): return "[" + " ".join(a) + "]"
def case(x, *b): return f"(case {x} " + " ".join(b) + ")"
def let(v, e, b): return ap(lam(v, b), e)
def letc(ves, b): return f"(letc ({' '.join(ves)}) {b})"
uc = lambda x: ap("#unConstrData", x)
hd = lambda x: ap("#headList", x)
tl = lambda x: ap("#tailList", x)
eq = lambda a, b: ap("#equalsData", a, b)
eqp = lambda a: ap("#equalsData", a)
cons = lambda a, b: ap("#mkCons", a, b)
con = lambda t, l: ap("#constrData", t, l)
ui = lambda x: ap("#unIData", x)
Fdef = lam("k x", case(uc("x"), lam("_ f", case("f", "k"))))
F = lambda k, *x: ap("F", k, *x)
Sdef = lam("p r", case(ap("#unListData", "r"), ap(lam("q", ap("q", "q")), lam("s h t", case(ap("p", "h"), case("t", ap("s", "s")), "h")))))
S = lambda p, r: ap("S", p, r)
def write(n, s): open(f"candidates/w11/{n}.src", "w").write(s + "\n")
