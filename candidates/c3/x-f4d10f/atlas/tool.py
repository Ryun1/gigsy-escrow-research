"""Shared helpers: the notation of lab/uplc.py with every builtin of protocol 11, and the judge's own machine."""
import json, subprocess, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[3]
sys.path[:0] = [str(ROOT / "lab/r2"), str(ROOT / "lab")]
import engine, uplc, tohex
MORE = {54: ("bls12_381_G1_add", 2, 0), 71: ("keccak_256", 1, 0), 73: ("integerToByteString", 3, 0), 74: ("byteStringToInteger", 2, 0), 76: ("orByteString", 3, 0), 77: ("xorByteString", 3, 0),
        75: ("andByteString", 3, 0), 79: ("readBit", 2, 0), 80: ("writeBits", 3, 0), 82: ("shiftByteString", 2, 0), 83: ("rotateByteString", 2, 0), 84: ("countSetBits", 1, 0), 85: ("findFirstSetBit", 1, 0),
        81: ("replicateByte", 2, 0), 78: ("complementByteString", 1, 0), 86: ("ripemd_160", 1, 0), 87: ("expModInteger", 3, 0), 89: ("lengthOfArray", 1, 1), 90: ("listToArray", 1, 1), 91: ("indexArray", 2, 1), 92: ("bls12_381_G1_multiScalarMul", 2, 0),
        94: ("insertCoin", 4, 0), 96: ("unionValue", 2, 0), 98: ("valueData", 1, 0), 100: ("scaleValue", 2, 0), 101: ("multiIndexArray", 2, 1)}
ALL = dict(engine.TAGS)
for n, (name, ar, f) in MORE.items(): ALL[n] = name; uplc.ARITY[name] = ar; f and uplc.FORCES.__setitem__(name, f)
for name, ar in dict(verifyEd25519Signature=3, chooseUnit=2).items(): uplc.ARITY[name] = ar
for n in range(128):
    if n not in ALL: ALL[n] = f"tag{n}"; uplc.ARITY[f"tag{n}"] = 1
tohex.NUM.update({name: n for n, name in ALL.items()})
def wrap(b): return (engine.head(2, len(b)) + b).hex()
def hexof(src): return wrap(tohex.flat(uplc.parse(src) if isinstance(src, str) else src))
def vm(jobs):
    r = subprocess.run(["node", "--no-warnings", str(HERE / "vm.mjs")], input=json.dumps(jobs), capture_output=True, text=True)
    if r.returncode: raise RuntimeError(r.stderr)
    return json.loads(r.stdout)
def price(x): return x["mem"] * .0577 + x["cpu"] * .0000721
