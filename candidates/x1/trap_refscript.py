"""trap_refscript.py FILE..: the lock itself carries a reference script (the ledger allows it). Case 1: ordinary payment, the reference passes.
Case 2: the payment carries the same script, the reference refuses. A program must print the reference's pair."""
import sys; sys.path[:0]=["lab/r2","lab"]
import engine, gen
from tx import *
cfg=gen.load_config("round2"); s=C(0,B(b"\x07"*28)); w=addr("builder")
T=[Tx(cfg,[Lock(5,datum=cfg.datum(h28(1),DEADLINE),act=("award",w),script=s)],outs=[out(w,100*ADA,script=x)]) for x in (NONE,s)]
f=lambda p:[p.answer(t.runs()) for t in T]
print("reference",f(gen.reference(cfg)))
for a in sys.argv[1:]: print(a,f(engine.Program(a)))
