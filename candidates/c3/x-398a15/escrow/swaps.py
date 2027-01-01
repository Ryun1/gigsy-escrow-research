#!/usr/bin/env python3
"""swaps.py   from combos-1/right.jsonl: what each single exchange of a part costs, starting from the four good layouts, and the cheapest right program at every bit count"""
import json
from pathlib import Path
R={tuple(o.split()):(b,float(p)-44*(b//8+3)) for p,b,o,s in map(json.loads,open(Path(__file__).parent/"combos-1/right.jsonl"))}
for name,o in (("early-w","early E fs named P kt tag nil CL bnd wait tag 0 0 0 0 0"),("a1","early E fs named drop tag tag ex TL bnd first tag 0 0 0 0 0"),("m5","early E tag named P kt kt ex TL bnd first fs 0 0 0 0 0"),("m1","m1 const O wait La 0 0 0 tag 0 0 0")):
    o=tuple(o.split()); b0,r0=R[o]; print(f"{name}: {b0} bits, run {r0:.2f}")
    for q,(b,r) in sorted(R.items(),key=lambda x:x[1]):
        d=[(i,x,y) for i,(x,y) in enumerate(zip(o,q)) if x!=y]
        if len(q)==len(o) and len(d)==1: print(f"   part {d[0][0]}: {d[0][1]} -> {d[0][2]}: {b-b0:+d} bits, run {r-r0:+.2f}")
