"""Prices a program in about a millisecond: bits, and run cost averaged over the judge's two scored transactions. Same machine as lab/r2/engine.py."""
import json, sys, re
from pathlib import Path
R = Path("/Users/xxxx/auto-research/gigsy-escrow-research"); H = Path(__file__).resolve().parent
sys.path[:0] = [str(R / "lab/r2"), str(R / "lab")]
import engine, uplc
def real(t):
    """bits without the filler in front of a string: this adds up, the full count doesn't"""
    k = t[0]
    if k == "var": return 4 + uplc.varint(t[1] + 1)
    if k in ("lam", "force", "delay"): return 4 + real(t[1])
    if k == "app": return 4 + real(t[1]) + real(t[2])
    if k == "case": return 5 + real(t[1]) + sum(1 + real(b) for b in t[2])
    if k == "constr": return 5 + uplc.varint(t[1]) + sum(1 + real(b) for b in t[2])
    if k == "con" and t[1] == "bytes": return 18 + 8 * (len(t[2]) + (len(t[2]) + 254) // 255)
    return uplc.bits(t, 0)
def scored(name):
    f = H / f"scored-{name}.json"
    if not f.exists(): f.write_text(json.dumps([r["runs"] for r in json.load(open(R / f"lab/c3/work/{name}.json"))["rows"] if r["scored"]]))
    return [[engine.uncbor(bytes.fromhex(c)) for c in r] for r in json.loads(f.read_text())]
def price(src, ctx):
    """(bits, run lovelace to three decimals, price before rounding) or None when it refuses a scored transaction"""
    try: t = uplc.parse(src)
    except NameError: return None          # a name used where it isn't known: these two rows don't go together
    f = engine.comp(t); mem = cpu = 0
    for r in ctx:
        for c in r:
            try: x = engine.run(f, c)
            except engine.Over: return None
            if x is None: return None
            m, u = engine.units(x); mem += m; cpu += u
    mem, cpu = round(mem / len(ctx)), round(cpu / len(ctx)); b = uplc.bits(t); run = .0577 * mem + .0000721 * cpu
    return b, run, 44 * uplc.size(t) + run, 24 + real(t)
