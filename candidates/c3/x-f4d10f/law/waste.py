#!/usr/bin/env python3
"""waste.py FILE.src..: total bits, bits to spare at the end, and what each bytestring or Data constant wastes on reaching a byte (0 to 7 more than it must).
A program with a constant can lose up to 7 bits there, and moving something of the right length to the other side of the constant wins them back."""
import sys; from pathlib import Path
sys.path[:0] = [str(Path(__file__).resolve().parents[4] / "lab")]; import uplc
def walk(t, at, out):
    k = t[0]
    if k in ("lam", "force", "delay"): return walk(t[1], at + 4, out)
    if k == "app": return walk(t[2], walk(t[1], at + 4, out), out)
    if k in ("case", "constr"):
        at = walk(t[1], at + 4, out) if k == "case" else at + 4 + uplc.varint(t[1])
        for b in t[2]: at = walk(b, at + 1, out)
        return at + 1
    if k == "con" and t[1] in ("bytes", "data"): out.append(7 - (at + 10) % 8)
    return uplc.bits(t, at)
if __name__ == "__main__":
    for f in sys.argv[1:]: o = []; n = walk(uplc.parse(Path(f).read_text()), 24, o); print(f"{Path(f).name}: {n} bits, {7 - n % 8} spare, wasted before constants {o}")
