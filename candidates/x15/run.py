import sys; sys.argv=["x",sys.argv[1]]; sys.path.insert(0,"candidates/x15")
from ending import *
M=int(sys.argv[1]); print("terms", sum(len(terms(b,0)) for b in range(4,M+1)), "up to", M, "bits")
sets=[(["p"],False),(["n"],False),(["p"],True),(["n"],True),(["n","n"],False),(["n","p"],False),(["n","n"],True),(["n","p"],True),(["n","n","p"],False),(["n","n","n"],False)]
if M<=25: sets+=[(["n","n","p"],True),(["n","n","n","p"],False)]
else: sets=[(["p"],False),(["n"],False),(["p"],True),(["n"],True),(["n","p"],False),(["n","n"],False)]
seen=0
for h in sorted(search(sets,M)): show(h); seen+=1
print("total",seen)
