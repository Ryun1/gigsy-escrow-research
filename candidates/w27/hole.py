"""hole.py FILES: redeemers Constr n [winner, x] paid by an output whose datum slot is Constr n [x]"""
import sys; sys.path[:0]=["lab/r2","lab","candidates/x10"]
from witness import *
S={"honest":aw(), "1 [w, hash], datum hash paid":aw(red=C(1,b,H),outs=[out(b,A,datum=C(1,H)),change]),
 "2 [w, datum], inline datum paid":aw(red=C(2,b,D0),outs=[out(b,A,datum=C(2,D0)),change]),
 "0 [w, hash], plain":aw(red=C(0,b,H)), "1 [w], plain":aw(red=C(1,b)), "1 [w, hash], plain":aw(red=C(1,b,H))}
for f in sys.argv[1:]:
    p=engine.Program(f); print(f)
    for n,t in S.items(): print("  ",n,"| reference",REF.answer(t.runs()),"| this",p.answer(t.runs()))
