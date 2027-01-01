"""floor.py   what each path needs that the other has no use for, in bits, counted on the parts of a5 (award) and the refund's test"""
from gen_m import *
import sys; from pathlib import Path; sys.path[:0]=[str(Path(__file__).resolve().parents[4]/"lab"),str(Path(__file__).resolve().parents[4]/"lab/r2")]
import engine, uplc
names="W O cre dl own ins tx red tag fs w kt s u low".split()
b=lambda t:uplc.bits(uplc.conv(uplc.read(uplc.tokens(t)),names),24)-24
if __name__=="__main__":
    a=b(A(CON)); r=b(TIME); print("award's test",a,"of which payment constant",b(CON),"value",b(VAL)); print("refund's test",r,"with both numbers in hand",b("[#lessThanEqualsInteger [#unIData s] [#unIData dl]]"))
    for n,al in (("a5 and r5",(9627.5,5521.3)),("a5 and r9 (helpers W and O kept)",(9627.5,5.5*877+6373.48-44*112))): print(n,"floor, smooth",round(sum(al)/2+5.5*(a+r)/2),"; + 94 to compare with a price")
    print("best-10289 smooth",round(5.5*1471+2104.57),"early-w",round(5.5*1472+2081.9))
