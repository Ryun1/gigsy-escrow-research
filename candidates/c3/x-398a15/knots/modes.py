#!/usr/bin/env python3
"""Every calling convention for H1. A mode is the order of what waits on the stack: T test, H hit, L list, C the cell a `case` leaves
(head, then tail), W the search itself. What isn't on the stack is placed by the search. Writes p/m-*.txt"""
import itertools, sys, os
P = "hit 0 40 1 keys:hm|hit 0 60 0 keys:mhm|hit 0 80 0 keys:mmhm|hit 0 40 0 keys:hh|end 1 30 0 keys:|end 1 50 0 keys:m|end 1 70 0 keys:mm".split("|")
def skel(m, hole="?P"):
    w = "W" in m; t = "w" if w else hole
    if "C" in m:
        i = m.index("C"); pre, post = m[:i], m[i+1:]
        t = "(case L " + ("[" + " ".join([t, *pre]) + "]" if pre else t) + ")"; t = "[" + " ".join([t, *post]) + "]" if post else t
    elif m: t = "[" + " ".join([t, *m]) + "]"
    t = t.replace("W", "w")
    return "[(\\ w " + t + ") " + hole + "]" if w else t
modes = []
for k in range(0, 4):
    for s in itertools.permutations("THL", k):
        modes.append("".join(s))
        if "L" in s: modes.append("".join(s).replace("L", "C"))
full = [m for m in modes if len(m) == 3]
modes += [f for m in full + ["T","L","C","H","TL","LT","TC","CT","LH","HL","CH","HC"] for f in ("W" + m, m + "W")]
if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    for m in modes:
        leaves = [c for c in "THL" if c not in m and not (c == "L" and "C" in m)]
        need = (1 if "T" in m else 0) | (2 if "H" in m else 0)
        sk = skel(m)
        with open(f"{here}/p/m-{m or 'none'}.txt", "w") as f:
            f.write(f"; {m or 'nothing'} on the stack\nloops\n{'dups 1' + chr(10) if 'W' in m else ''}need {need}\nleaves {' '.join(leaves)}\n" + "".join(f"probe {p} {sk}\n" for p in P))
    print(len(modes), *[m or "none" for m in modes])
