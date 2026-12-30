"""Exact prices for the two variants that need an extra shared function."""
from exact import *
f = loop("k v c", T % (f"[(\\ z (case (case c {E} unit) z)) {REC}]", FO))
ff = lambda s: s.replace("[f0 [f0 [f1 h]]]", "[g [f1 h]]").replace("[f0 [f0 z]]", "[g z]").replace("[f0 [f0 [f0 range]]]", "[g [f0 range]]")
for lov in (False, True):
    t = "-lov" if lov else ""
    for n, s in ((f"exact{t}-shared-f0f0", ff(prog(f, IN, SG, lov, extra="g (\\ x [f0 [f0 x]])"))),
                 # the found value is the output, so the outer search asks for the reference of the first input found by credential
                 (f"exact{t}-first-of-credential-key", prog(loop("k v c", T % (REC, "(case c h v)")), "[f1 (case ins [find (\\ i [f0 (case ins [find cred [cred i] false])]) [f0 purpose] false])]", SG, lov, extra=f"cred {Q}"))):
        (H / f"{n}.src").write_text(s + "\n"); r = cost.score(uplc.parse(s)); print(f"{n:36} {r['award']}  {r['bytes']} bytes {r['bits']} bits {r['steps']:.1f} steps")
