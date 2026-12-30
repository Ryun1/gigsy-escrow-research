"""tohex.py FILE.src: writes FILE.hex, in the notation of lab/uplc.py. (data HEX) constants keep exactly the bytes given."""
import sys
from pathlib import Path
H = Path(__file__).resolve().parent; sys.path[:0] = [str(H), str(H.parent)]
import engine, uplc
# Written out by hand, not by Aiken: Aiken re-spells Data constants with indefinite lists, which can cost a byte.
TAG = dict(var=0, delay=1, lam=2, app=3, con=4, force=5, error=6, builtin=7, constr=8, case=9)
NUM = {name: n for n, name in engine.TAGS.items()}
def flat(t):
    o = []
    def put(n, w): o.extend(n >> i & 1 for i in range(w - 1, -1, -1))
    def nat(n):
        while True:
            put((128 if n > 127 else 0) | n & 127, 8); n >>= 7
            if not n: return
    def many(xs):
        for x in xs: put(1, 1); go(x)
        put(0, 1)
    def types(*ts):
        for x in ts: put(1, 1); put(x, 4)
        put(0, 1)
    def blob(b):
        k = 8 - len(o) % 8; put(1, k)
        for i in range(0, len(b), 255): c = b[i:i + 255]; put(len(c), 8); [put(x, 8) for x in c]
        put(0, 8)
    def go(t):
        k = t[0]; put(TAG[k], 4)
        if k == "var": nat(t[1] + 1)
        elif k in ("lam", "force", "delay"): go(t[1])
        elif k == "app": go(t[1]); go(t[2])
        elif k == "builtin": put(NUM[t[1]], 7)
        elif k == "constr": nat(t[1]); many(t[2])
        elif k == "case": go(t[1]); many(t[2])
        elif k == "con":
            ty, v = t[1], t[2]
            if ty == "int": types(0); nat(2 * v if v >= 0 else -2 * v - 1)
            elif ty == "bytes": types(1); blob(v)
            elif ty == "unit": types(3)
            elif ty == "nil": types(7, 5, 8); put(0, 1)
            elif ty == "bool": types(4); put(int(v), 1)
            elif ty == "data": types(8); blob(bytes.fromhex(v) if isinstance(v, str) else v)
            else: raise SystemExit(f"tohex.py can't write a {ty} constant")
    for n in (1, 1, 0): nat(n)
    go(t); put(1, 8 - len(o) % 8)
    return bytes(int("".join(map(str, o[i:i + 8])), 2) for i in range(0, len(o), 8))
def tohex(src):
    b = flat(uplc.parse(src)); n = len(b); return ((bytes([0x40 + n]) if n < 24 else bytes([0x58, n]) if n < 256 else b"\x59" + n.to_bytes(2, "big")) + b).hex()
if __name__ == "__main__":
    for f in sys.argv[1:]: Path(f).with_suffix(".hex").write_text(tohex(Path(f).read_text()) + "\n")
