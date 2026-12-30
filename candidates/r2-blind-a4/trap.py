"""trap.py FILE..: a script paid with a datum hash, redeemer Constr 0 [script address, hash]. The reference refuses it."""
import sys; sys.path[:0]=["lab/r2","lab"]
import engine, gen
from tx import *
cfg=gen.load_config("round2"); h=B(b"\x07"*32); w=addr("other")
t=Tx(cfg,[Lock(5,datum=C(0,h28(1),I(DEADLINE)),act=("raw",C(0,w,h)))],outs=[out(w,100*ADA,datum=C(1,h))])
print("reference", gen.reference(cfg).answer(t.runs()))
for f in sys.argv[1:]: print(f, engine.Program(f).answer(t.runs()))
