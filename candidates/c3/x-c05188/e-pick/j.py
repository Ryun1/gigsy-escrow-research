"""two-a with J = first field as a number, for start and deadline"""
from price import *; import parts; C = scored("escrow"); s = parts.build(parts.TWOA)
def r(s, a, c): assert s.count(a) == 1, (a, s.count(a)); return s.replace(a, c)
s = r(r(s, r"[#unIData (case [#unConstrData bnd] (\ _ #headList))]", "[O J bnd]"), "[#unIData [#headList dl]]", "(case dl J)")
i = s.rindex(r") (\ k x (case"); s = r"[(\ O [(\ J " + s[len(r"[(\ O "):i] + r") (\ d _ [#unIData d])]" + s[i:]
open("two-a-J.src", "w").write(s + "\n"); print(price(s, C))
