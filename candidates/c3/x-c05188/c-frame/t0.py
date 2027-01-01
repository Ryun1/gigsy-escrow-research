from price import *; import parts, sys
sys.path.insert(0,str(R/"lab/c3")); import cases
C=scored("counter")
for n,b in (("7721",parts.BASE),("7775",parts.OLD)):
    s=parts.build(b); r=(R/f"candidates/c3/counter/best-{n}.src").read_text(); print(n,price(s,C),price(r,C),"same program" if cases.tok(uplc.parse(s))==cases.tok(uplc.parse(r)) else "DIFFERENT")
if "-v" in sys.argv: print(s)
b0=price(parts.build(parts.BASE),C)
for k,v in parts.SLOTS.items():
    for x in v:
        s=parts.build({**parts.BASE,k:x}); p=s and price(s,C); print(f"{k:9}{x:12}", p and (p[0]-b0[0], round(p[1]-b0[1],3)) or ("excluded" if not s else "FAILS"))
