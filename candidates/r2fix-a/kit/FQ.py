"""Round 1's contract: an award names the winner's address, a refund names nothing."""
from tx import *
REFERENCE = "/Users/xxxx/auto-research/gigsy-escrow-research/candidates/r2fix-f/ref-FQ.hex"      # plutus.json or .hex, relative to lab/r2
VALIDATOR = None                    # the validator's title, needed only when plutus.json has several spending validators
PARAMS = []                         # Data applied to the reference first, if the published contract still takes parameters
RECORD = TARGET = None           # "probe" asks bin/probe-target; or put numbers here, or None

def datum(owner, deadline):         # owner: the poster's key hash (Data); deadline: milliseconds
    return C(0, owner, I(deadline))
def award(v):                       # v.winner: the address being paid; v.index, v.paid and the rest are in the README
    return C(0, v.winner)
def refund(v):
    return C(1)

# The transactions the judge prices, each run with the poster's coin after and before the lock. Times count from the deadline.
PRICED = [
    dict(win="builder", pays=[("builder", 100)]),
    dict(win="builder", pays=[("builder", 100)], lo=-HOUR, hi=0),
    dict(win="builder", pays=[("builder", 7000)], lock=7000),
    dict(win="thief", pays=[("thief", 100)]),
    dict(win="builder", pays=[("thief", 3), ("builder", 100)]),
    dict(win="builder*", pays=[("builder*", 100)]),
]
REFUNDS = [dict(pays=[("poster", 100)], lo=1000), dict(pays=[], lock=7000, lo=5 * HOUR, hi=9 * HOUR)]
