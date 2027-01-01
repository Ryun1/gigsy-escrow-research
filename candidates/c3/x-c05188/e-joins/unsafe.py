"""unsafe.py: writes the wrong programs worth keeping and the right ones, prices and checks them."""
from real import *
A=[l.strip().split(" ",5) for f in ("sol-h-both.txt","sol-h-named-pick.txt","sol-n-both.txt","sol-n-named-pick.txt") for l in open(H/f)]
def pick(p,b,w=None): return next(x for x in A if x[0]==p and x[1]==b and (w is None or w in x[5]))
K=[("UNSAFE-no-date","; no deadline and no start: any signed refund is let out",pick("9486.09","1346","KEYkk")),
 ("UNSAFE-no-date-pick","; the same with the address opened by a pick",pick("9513.36","1346","KEYcd")),
 ("UNSAFE-start-only","; the start is read but not compared with the deadline; a script winner with a hash is let out",pick("9914.97","1421")),
 ("UNSAFE-many-redeemers","; one redeemer is not proved (e-pairs' d-single)",pick("9934.20","1422")),
 ("UNSAFE-tail","; no deadline and no start, a script winner with a hash is let out; the map's tail is asked by #tailList",pick("9391.16","1328")),
 ("two-a",None,pick("10209.74","1458")),("d6b",None,pick("10182.00","1460")),("live-tie",None,pick("10173.78","1463"))]
for n,why,x in K:
    s=prog_of(x[4],x[5],n=="UNSAFE-many-redeemers"); f=H/f"{n}.src"; f.write_text((why+"\n" if why else "")+s+"\n"); r=P.price(s,ctx); a=runs(s)
    print(f"{n:22} {r[2]:.2f} {r[0]} bits, {a[0]:.1f} {a[1]:.1f} | {check(f).split('|')[-1]} | small cases {x[3]}")
