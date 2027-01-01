from price import *; import parts, sys, time
C = scored("escrow")
for n, b in (("escrow/best-10174", parts.BASE), ("x-9ee18e/proofs/n9", parts.OLD), ("x-9ee18e/proofs/n4", dict(parts.BASE, refund="record")), ("x-9ee18e/proofs/n6", dict(parts.BASE, refund="whole")), ("x-9ee18e/proofs/r2", dict(parts.BASE, refund="swapped")), ("x-9ee18e/proofs/n7", dict(parts.BASE, dl="case")), ("x-9ee18e/proofs/n8", dict(parts.BASE, names="H")), ("x-9ee18e/proofs/r1", dict(parts.BASE, bound="each")), ("x-9ee18e/proofs/r5", dict(parts.BASE, red="early-list", names="N"))):
    r = (R / f"candidates/c3/{n}.src").read_text(); s = parts.build(b); print(n, s and price(s, C), price(r, C))
b0 = price(parts.build(parts.BASE), C); t = time.time(); n = 0
for k, v in parts.SLOTS.items():
    for x in v:
        if parts.BASE[k] == x: continue
        s = parts.build({**parts.BASE, k: x}); p = s and price(s, C); n += 1; print(f"{k:9}{x:12}", p and f"{p[0]-b0[0]:+4d} {p[1]-b0[1]:+9.3f} {5.5*(p[0]-b0[0])+p[1]-b0[1]:+9.2f}" or ("excluded" if not s else "FAILS"))
print((time.time() - t) / n)
