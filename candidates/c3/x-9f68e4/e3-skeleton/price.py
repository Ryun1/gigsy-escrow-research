#!/usr/bin/env python3
"""price.py FILE.src..: bits, run (average of the two scored transactions) and price before rounding, measured by x-f4d10f/profile/prof.py's engine"""
import sys
from pathlib import Path
R = Path(__file__).resolve().parents[4]; sys.path[:0] = [str(R / "candidates/c3/x-f4d10f/profile")]
import prof, uplc
CS = prof.scored("escrow")
def price(src):
    t = uplc.parse(src); b = uplc.bits(t); x, fixed, _ = prof.measure(t, CS); run = x.run + fixed
    return b, run, 44 * uplc.size(t) + run
if __name__ == "__main__":
    for f in sys.argv[1:]:
        b, run, p = price(Path(f).read_text()); print(f"{f}: {p:.2f}  {b} bits  run {run:.2f}")
