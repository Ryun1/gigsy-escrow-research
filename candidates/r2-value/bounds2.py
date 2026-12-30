from v import *
s = r(B, (" "+ADA, ""), (FUN, "own "+OWN), ("(\\ o (case "+PK+" datum [f0 o]))", "f0"))
p = H/"PRICE-ONLY-no-lovelace-at-all.src"; p.write_text(s)
print(subprocess.run([sys.executable, str(R/"lab/cost.py"), str(p)], capture_output=True, text=True).stdout)
