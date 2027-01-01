"""steps.py: bits, steps and price of every .src here (scored transactions only, no answers checked)"""
import sys,json; from pathlib import Path; sys.setrecursionlimit(100000)
R=Path(__file__).resolve().parents[4]; sys.path[:0]=[str(R/"lab/c3"),str(R/"lab/r2"),str(R/"lab")]
import engine, tohex; from engine import uncbor
H=Path(__file__).parent; L={}
A=R/"candidates/c3/x-f4d10f/arch/all"
for f in [H/a for a in sys.argv[1:]]:
    n=f.stem; l="shop" if "shop" in n else "swap"
    if l not in L: L[l]=[[uncbor(bytes.fromhex(c)) for c in r["runs"]] for r in json.load(open(R/f"lab/c3/work/{l}.json"))["rows"] if r["scored"]]
    r=engine.score(engine.Program(f),L[l]); print(f"{n:24} {r['bits'] if r else '?'} bits {r['steps'] if r else 'refuses'} steps")
