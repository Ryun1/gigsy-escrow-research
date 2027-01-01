#!/bin/bash
# least bits for every set of up to three helpers, in parts of about a minute through the shared slot
cd /Users/xxxx/auto-research/gigsy-escrow-research/candidates/c3/x-c05188/e-fetch
python3 - > sets3.txt <<'P'
import itertools
X = ["N","F","FO","D","T","E","M","C","J","U","Q","G","L","OS","R","RS"]
for o in ("O","Os","Od",""):
    for n in range(4):
        for c in itertools.combinations(X,n):
            if o != "O" and {"FO"} & set(c) and o != "Os": continue
            if {"F","FO"} <= set(c) or {"D","T"} <= set(c) or {"U","Q"} <= set(c) or {"R","RS"} <= set(c): continue
            if not o and ({"D","T","E","M","OS"} & set(c) or not c): continue
            print("+".join(((o,) if o else ()) + c))
P
split -l 100 sets3.txt part-
for p in part-??; do [ -s least-$p.txt ] || ../../x-398a15/slot.sh ../../../../.venv/bin/python orders3.py least $(cat $p) > least-$p.txt 2>&1; done
