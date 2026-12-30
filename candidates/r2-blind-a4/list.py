import sys,itertools; sys.path[:0]=["lab","candidates/r2-blind-a4"]
import uplc,gen4,pad
for kind in "ce":
    r=[]
    for o in itertools.product((0,1),repeat=8):
        s=gen4.build(kind,*o)
        if s: b,p=pad.pad(uplc.parse(s)); r.append((b,p[0],o))
    r.sort(); print(kind); 
    for x in r[:14]: print("  ",x, x[0]-x[1])
