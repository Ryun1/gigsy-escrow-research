"""#headList (H) or #headList and #tailList bound at the root, on the nearest programs: price only."""
from gen import *
C3 = H.parents[1]
for f in ["x-9ee18e/oneredeemer/ctl-live", "x-9ee18e/oneredeemer/UNSAFE-ctl-single", "x-c05188/e-pairs/d6b", "x-c05188/e-tag/two-a", "x-9ee18e/oneredeemer/UNSAFE-sb-slot", "x-9ee18e/oneredeemer/UNSAFE-ift-dl"]:
    s = "\n".join(l for l in (C3 / f"{f}.src").read_text().split("\n") if l[:1] != "#")
    t = s.replace("#headList", "H").replace("(let (W ", "(let (H #headList W ", 1)
    for n, x in (("", s), (" +H", t)):
        p = P.price(x, ctx); print(f"{f.split('/')[-1] + n:26}", p[0], round(p[1], 1), round(p[2], 2), [round(P.price(x, [c])[1], 1) for c in ctx])
