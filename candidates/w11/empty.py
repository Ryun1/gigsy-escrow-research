# are the suite's differences the empty redeemers map? same refund, with and without one
import sys
sys.path[:0]=["lab/r2"]
import gen, engine
from tx import *
cfg=gen.load_config("round2"); ref=gen.reference(cfg); p=engine.Program("candidates/w11/a10.src")
for hide in (None,"redeemers"):
    t=Tx(cfg,[Lock(5,datum=cfg.datum(h28(1),DEADLINE))],others=[(C(0,B(b"\x01"*32),I(0)),out("poster",77*ADA))],lo=DEADLINE+1,hide=hide)
    print(hide, ref.answer(t.runs()), p.answer(t.runs()))
