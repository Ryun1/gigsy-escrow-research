"""NOT candidates: what the record would cost with one requirement deleted, i.e. the most that requirement can ever give back."""
from v import *
V = {"one-lock": r(B, ("[(\\ z (case c (case "+CHK+" z) z)) (case t [s s])]", "(case t [s s])")),
 "refund-time": r(B, (OLDLE, "false")),
 "self-award": (H/"PRICE-ONLY-no-self-award.src").read_text(), "lovelace-amount": (H/"PRICE-ONLY-no-funded.src").read_text(),
 "signature": r(B, ("(case signers [find (\\ x x) [f0 datum] true])", "[f0 datum]"))}
for n, s in V.items():
    p = H/("PRICE-ONLY-no-"+n+".src"); p.write_text(s)
    print("without", n.ljust(16), subprocess.run([sys.executable, str(R/"lab/cost.py"), str(p)], capture_output=True, text=True).stdout.strip())
