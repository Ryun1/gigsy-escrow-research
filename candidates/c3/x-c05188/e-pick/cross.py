"""#ifThenElse as the ending, fed on a refund by d6b's list (tag 1 gives [deadline]). From x-9ee18e/oneredeemer/UNSAFE-ift-dl.src; the award's tag is then proved in both places of the payment, the credential's by the drop"""
from price import *; import parts; C = scored("escrow")
s = "\n".join(l for l in open("../../x-9ee18e/oneredeemer/UNSAFE-ift-dl.src").read().splitlines() if l[:1] != "#"); print("UNSAFE-ift-dl", price(s, C))
a = r"(case [#unConstrData (case [#unConstrData w] (\ _ #headList))] (\ kt "; i = s.index(a); e = parts.end_of(s, i); pay = s[i + len(a):e - 2]; assert s[e - 2:e] == "))"
t = s[:i] + f"[{pay.replace('#constrData kt', '#constrData tag')} (case [#unConstrData (case [#unConstrData w] (\\ _ #headList))] #dropList)]" + s[e:]
open("cross.src", "w").write(t + "\n"); print("cross", price(t, C))
