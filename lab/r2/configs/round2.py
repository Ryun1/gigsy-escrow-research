"""round2: written by newconfig.py from plutus.json. Checked by hand against Round 2's escrow.ak and scripts/round2/cases.mjs."""
from tx import *
REFERENCE = "refs/round2.json"
VALIDATOR = 'escrow.escrow.else'
PARAMS = []                         # Data applied to the reference first
RECORD = TARGET = None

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
REFUNDS = [dict(pays=[], lo=60_000), dict(pays=[], lock=7000, lo=5 * HOUR, hi=9 * HOUR)]
