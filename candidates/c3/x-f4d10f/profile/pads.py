"""pads.py FILE..: where each bytestring starts and how many bits its alignment wastes (1 is the least)"""
import sys; sys.path.insert(0, str(__import__("pathlib").Path(__file__).parent)); from prof import *
def go(t, at):
    k = t[0]
    if k == "con" and t[1] in ("bytes", "data"): a = at + 10; print(f"  {t[1]} at bit {at}: {(a // 8 + 1) * 8 - a} bits of padding")
    p = at + 4 + (uplc.varint(t[1]) if k == "constr" else 0)
    for i, c in enumerate([t[1]] if k in ("lam", "force", "delay") else [t[1], t[2]] if k == "app" else [t[1], *t[2]] if k == "case" else t[2] if k == "constr" else []):
        p += k == "constr" or k == "case" and i > 0; go(c, p); p = uplc.bits(c, p)
for f in sys.argv[1:]: t = uplc.parse(Path(f).read_text()); print(f, uplc.bits(t), "bits"); go(t, 24)
