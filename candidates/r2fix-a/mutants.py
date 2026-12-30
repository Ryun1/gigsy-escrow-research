"""mutants.py VARIANT FILE: drop each check in turn; the fuzzers must notice every one, or the test has a blind spot. Quick kit plus vm-free fuzz."""
import subprocess, sys; from pathlib import Path
H = Path(__file__).resolve().parent; R = H.parents[1]; v, f = sys.argv[1:]; s = (R / f).read_text(); s = s.rstrip()
M = {"signature": ("[ #equalsData poster ]", None)}
CUTS = [("redeemer count", "case [#tailList [#unMapData (case g (\\ _ #headList))]] error", "case unit"), ("own input", "[#equalsData r own] false", "true false"), ("winner address", "[#equalsData a w] false", "true false"),
        ("lovelace", "[#lessThanEqualsInteger (case money value) (case p value)]", "true"), ("whole value", "[#valueContains [#unValueData [#headList p]] [#unValueData [#headList money]]]", "true"),
        ("signature", "[#equalsData poster] ", "(\\ q true) "), ("extra redeemer fields", "case extra error", "case unit"), ("extra fields, second form", "(\\ _ extra)", "(\\ _ true)"),
        ("winner's hash", "case [#equalsData poster [first [first w]]]", "case false"), ("winner is a key", "(\\ kt (case kt #headList))", "(\\ kt #headList)"),
        ("winner's hash (F)", "case [#equalsData poster (case [#unConstrData [first w]] (\\ kt (case kt #headList)))]", "case false"), ("deadline", "[#lessThanEqualsInteger [#unIData [first [first [first range]]]] [#unIData [#headList dl]]]", "false"),
        ("second lock", "(case [#equalsData z lock] z)", "z"), ("other script inputs", "(case kind unit (case [#equalsData r own] error REST))", "")]
out = []
for name, a, b in CUTS:
    if s.count(a) != 1 or not b: continue
    p = H / f"kit/UNSAFE-{v}-{name.replace(' ', '-').replace(chr(39), '').replace(',', '')}.src"; p.write_text(s.replace(a, b)); out.append((name, p))
r = subprocess.run([sys.executable, H / "kit.py", v, *[p for _, p in out]], capture_output=True, text=True).stdout
for (name, p) in out:
    l = next((x for x in r.splitlines() if p.name in x), "no line"); print(f"{v}: without {name}: ", l.split("|")[1].strip() if "|" in l else l, "|", l.split("|")[-1].strip()[:60])
