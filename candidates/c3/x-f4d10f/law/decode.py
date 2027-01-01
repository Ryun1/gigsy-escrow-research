#!/usr/bin/env python3
"""decode.py FILE.hex: every bit of a posted program, header to padding, and how many bits each kind of thing takes. Written from Flat.hs, not from tohex.py."""
import sys; from pathlib import Path; from collections import Counter
sys.path[:0] = [str(Path(__file__).resolve().parents[4] / "lab/r2")]; import engine
NAME = {n: k for n, k in engine.TAGS.items()}; TAG = "var delay lam app con force error builtin constr case".split()
def main(f, quiet=False):
    b = bytes.fromhex(Path(f).read_text().strip()); h = 1 if b[0] < 0x58 else 2 if b[0] == 0x58 else 3; s = "".join(f"{x:08b}" for x in b[h:]); p = 0; use = Counter(); rows = []
    say = lambda bits, what, kind: (use.update({kind: len(bits)}), rows.append((bits, what)))
    def take(n): nonlocal p; r = s[p:p + n]; p += n; return r
    def nat():
        bits = ""; v = i = 0
        while True:
            c = take(8); bits += c; v |= int(c[1:], 2) << i; i += 7
            if c[0] == "0": return bits, v
    def many(d, k):
        while True:
            c = take(1); say(c, "  " * d + ("one more" if c == "1" else "no more"), "list bits")
            if c == "0": return
            term(d + 1)
    def term(d):
        t = take(4); k = TAG[int(t, 2)]; pad = "  " * d
        if k == "var": x, v = nat(); say(t + x, f"{pad}var {v}", "var")
        elif k == "builtin": x = take(7); say(t + x, f"{pad}builtin {NAME[int(x, 2)]}", k)
        elif k == "con":
            y = []; x = ""
            while (c := take(1)) == "1": n = take(4); x += c + n; y.append(int(n, 2))
            x += c
            if y == [0]: z, v = nat(); x += z; v = v >> 1 if v % 2 == 0 else -(v >> 1) - 1
            elif y == [4]: v = take(1); x += v
            elif y == [3]: v = "()"
            elif y in ([1], [8]):
                z = ""
                while (c := take(1)) == "0": z += c
                z += c; v = ""
                while True:
                    c = take(8); z += c; n = int(c, 2)
                    if not n: break
                    c = take(8 * n); z += c; v += c
                x += z
            else: v = [take(1)]; x += v[0]
            say(t + x, f"{pad}constant of type {y}: {v}", "constant")
        else:
            say(t, pad + k, k)
            if k == "constr": x, v = nat(); say(x, f"{pad}tag {v}", k)
            for _ in range({"app": 2, "lam": 1, "delay": 1, "force": 1, "case": 1}.get(k, 0)): term(d + 1)
            if k in ("case", "constr"): many(d, k)
    print(f"{f}: {len(b)} bytes = {h} of CBOR header ({b[:h].hex()}) + {len(b) - h} of flat")
    for _ in range(3): x, v = nat(); say(x, f"version number {v}", "version")
    term(0); say(s[p:], "padding", "padding"); assert s[p:] == "0" * (len(s) - p - 1) + "1" and len(s) - p <= 8, "padding isn't minimal"
    if not quiet: [print(f"{a:>26}  {w}") for a, w in rows]
    print(dict(use), sum(use.values()), "bits"); assert sum(use.values()) == 8 * (len(b) - h)
for f in [a for a in sys.argv[1:] if a[0] != "-"]: main(f, "-q" in sys.argv)
