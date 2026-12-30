import sys,itertools; sys.path[:0]=["lab","candidates/r2-blind-a4"]
import uplc,gen4,pad
for kind in "cegh":
  for snd in (0,1):
    r=[]
    for o in itertools.product((0,1),repeat=8):
        if o[5]!=snd: continue
        if kind=="c" and o[6]: continue
        s=gen4.build(kind,*o)
        if s: b,p=pad.pad(uplc.parse(s)); r.append((b,p[0],o,s))
    r.sort(); print(kind,snd,[x[:3] for x in r[:3]]); open(f"candidates/r2-blind-a4/{kind}{snd}.src","w").write(r[0][3])
