"""trap2.py FILE..: awards whose redeemer has a wrong tag and one extra field, paying the winner WITH a datum that matches (tag, field).
The reference refuses all. Every column must be 0. Columns: Constr 1 [key address, hash]; Constr 2 [key address, inline datum]; Constr 0 [script address, hash]."""
import sys; sys.path[:0]=["lab/r2","lab"]
import engine, gen
from tx import *
cfg=gen.load_config("round2"); h=B(b"\x07"*32)
def t(tag,w,x): return Tx(cfg,[Lock(5,datum=C(0,h28(1),I(DEADLINE)),act=("raw",C(tag,w,x)))],outs=[out(w,100*ADA,datum=C(tag or 1,x))])
K=C(0,C(0,h28(77)),C(1)); T=[t(1,K,h),t(2,K,I(5)),t(0,addr("other"),h)]
print("reference",[gen.reference(cfg).answer(x.runs()) for x in T])
for f in sys.argv[1:]: p=engine.Program(f); print(f,[p.answer(x.runs()) for x in T])
