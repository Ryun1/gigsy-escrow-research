from ext import *
t = uplc.parse((ROOT / "candidates/gigsy-217.src").read_text())
print("encoder same as aiken:", encode(t) == uplc.encode(t), len(encode(t))//2, uplc.size(t)); print("price on judge machine", real(t))
# force counts: apply 0..3 forces then dummy unit args; the machine complains differently
ts = []
for n in NAMES:
    for f in range(4):
        b = ("builtin", n)
        for _ in range(f): b = ("force", b)
        u = ("con", "unit", ()); ts.append((f"{n}.{f}", ("case", ("app", ("lam", u, "x"), b), [u]), []))
        for _ in range(1): ts.append((f"{n}.{f}a", ("case", ("app", ("lam", u, "x"), ("app", b, u)), [u]), []))
r = vm(ts)
for n in NAMES:
    # right force count = the largest f that evaluates (over-forcing fails)
    fs = [f for f in range(4) if r[f"{n}.{f}"][0]]; mx = max(fs) if fs else None
    flag = "" if mx == uplc.FORCES[n] else f"  <-- table says {uplc.FORCES[n]}"
    if flag or mx is None or mx: print(n, "forces", mx, flag, r[f"{n}.0"][3][:80] if mx is None else "")
