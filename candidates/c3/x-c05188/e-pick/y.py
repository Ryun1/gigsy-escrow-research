"""y.py   one value picked by the tag, our own reference (award) or the start (refund), in the frame without another proof of the tag (e-sign/UNSAFE-pick-no-tag, 1,447 bits)"""
b = "\n".join(l for l in open("../e-sign/UNSAFE-pick-no-tag.src").read().splitlines() if l[:1] != "#")
def r(s, a, c): assert s.count(a) == 1, (a, s.count(a)); return s.replace(a, c)
ST = r"(case [#unConstrData bnd] (\ _ #headList))"
z = r(r(b, ST, "y"), "[#equalsData r own]", "[#equalsData r y]"); a = "\n (case [(case fs"; i = z.index(a) + 2; e = z.index(" unit))]]))]]") + 6
wrap = lambda Y, s=z: s[:i] + r"[(\ y " + s[i:e] + ") " + Y + "]" + s[e:]
open("y-own.src", "w").write(wrap(f"(case tag own {ST})") + "\n")
s = wrap(r"(case [#unConstrData (case tag i bnd)] (\ _ #headList))")
open("y-info.src", "w").write(r(r(s, r"(case more [O (\ own opt _ (case opt", r"(case more (\ i [O (\ _ opt _ (case opt"), "]]))]))))))]])", "]])) i])))))))]])") + "\n")
