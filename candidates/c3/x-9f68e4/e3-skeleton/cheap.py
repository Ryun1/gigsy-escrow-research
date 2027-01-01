"""cheap.py [LIMIT=10450]   every distinct (bits, run) of the escrow programs on disk in this contest's folders, priced here; which are right has to be checked apart"""
import sys, glob, re, price
from pathlib import Path
R=Path(__file__).resolve().parents[2]; lim=float(sys.argv[1]) if len(sys.argv)>1 else 10450; seen={}; bad=0; n=0
fs=[f for pat in ("escrow/*.src","escrow/w-0d26ba/*.src","escrow/w3-0d26ba/*.src","x-f4d10f/escrow-new/*.src","x-398a15/escrow/end/*.src","x-9f68e4/e1-blind/*.src","x-9f68e4/e2-blind/*.src","x-9f68e4/e4-sharing/*.src","x-398a15/knots/real/escrow*.src") for f in glob.glob(str(R/pat))]
for f in sorted(fs):
    n+=1
    try: b,run,p=price.price(Path(f).read_text())
    except Exception: bad+=1; continue
    if p<=lim: seen.setdefault((b,round(run,1)),[p,[]])[1].append(str(Path(f).relative_to(R)))
print(n,"files,",bad,"not priced (refuse a scored transaction, or another notation)")
for (b,r),(p,names) in sorted(seen.items(),key=lambda x:x[1][0]): print(f"{p:.2f}\t{b}\t{r}\t{'; '.join(names[:3])}{' +'+str(len(names)-3) if len(names)>3 else ''}")
