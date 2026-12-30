"""The fixed compact version against its fixed readable version, and against the original. Run from the repo root."""
import sys,random; sys.path[:0]=['candidates/round2','lab']
from fuzz2 import *
M='candidates/r2-review/'; f,g,old=(cost.load(p) for p in (M+'fixed.hex',M+'fixed-readable.hex','candidates/round2/hand4.hex')); R=random.Random(35); n=int(sys.argv[1]); d=y=tighter=looser=notscript=0
for _ in range(n):
    c=gen(R,R.choice([.2,.35,.8])); a,b,o=ok(f,c),ok(g,c),ok(old,c); d+=a!=b; y+=a; tighter+=o and not a; looser+=a and not o
    if o and not a:
        tx=c[1][1][0][1][1]; outs=tx[2][1]; script=bool(outs) and outs[0][1][1][0][1][1][0][1][0]==1; notscript+=not script and len(tx[9][1])==1
print(f"{n} transactions: {y} allowed, {d} fixed compact/readable differences; fixed refuses {tighter} the original allowed ({notscript} of them with neither a script in the first output nor several contracts), allows {looser} it refused")
