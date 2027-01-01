from price import *; import parts, sys, time
C = scored("escrow"); B = parts.PICK0
D6 = {k: parts.BASE[k] for k in ("frame", "map", "one", "winner")}
for n, d in (("../e-pairs/d6b", D6), ("../e-pairs/d6b-n", dict(D6, names="N")), ("../e-pairs/d6a", dict(D6, map="list-case")), ("../e-pairs/d6i", dict(D6, names="I")), ("../e-pairs/d6i-n", dict(D6, names="IN")), ("../e-tag/two-a", dict(frame="two-a")), ("../e-tag/two-b", dict(frame="two-b")), ("../e-tag/two-t", dict(frame="two-a", map="split")), ("../e-tag/p-pk", dict(map="pk")), ("pick", {}), ("pick-test-named", dict(eqname="yes")), ("pick-open", dict(frame="open")), ("pick-made", dict(map="made")), ("false-plain", dict(one="test", winner="first")), ("UNSAFE-pick-no-tag", dict(frame="both", refund="whole", slot="inner")), ("../../coord-f46f26/repair/two/pick-tagex", dict(frame="both", refund="whole", slot="inner"))):
    s = parts.build({**B, **d}); r = "\n".join(l for l in (H / (f"{n}.src" if "/" in n else f"../e-sign/{n}.src")).read_text().splitlines() if l[:1] != "#"); print(n, s and price(s, C), price(r, C))
b0 = price(parts.build(B), C); t = time.time(); n = 0
B = parts.BASE; b0 = price(parts.build(B), C)
DR = dict(opener='drop')
for d in (dict(DR, info='snd'), dict(DR, info='head'), dict(DR, info='head', cred='hit'), dict(DR, info='snd', cred='hit'), dict(DR, info='straight', ours='more'), dict(DR, info='straight', ours='more', cred='hit'), dict(DR, info='straight', ours='more', cred='hit', names='N')) + tuple(dict(DR, info='straight', ours=o, map='list-pair', cred='hit') for o in ('key', 'key-case', 'whole')):
    s = parts.build({**B, **d}); q = s and price(s, C); print('d6b +', d, q and (q[0] - b0[0], round(q[1] - b0[1], 2), round(q[2], 2)))
for k, v in parts.SLOTS.items():
    for x in v:
        if B[k] == x: continue
        s = parts.build({**B, k: x}); p = s and price(s, C); n += 1; print(f"{k:9}{x:12}", p and f"{p[0]-b0[0]:+4d} {p[1]-b0[1]:+9.3f} {5.5*(p[0]-b0[0])+p[1]-b0[1]:+9.2f}" or ("excluded" if not s else "FAILS"))
print((time.time() - t) / n)
