#!/usr/bin/env python3
"""helpers.py [secs]: every helper M the enumerator writes for one record or one list (closed, up to BITS), smallest of each behaviour, then for each M the
smallest way to do three jobs the shop, the swap and the escrow have: A info in a one-element list -> datum's first field and rest;
B context -> transaction's first field, its rest, the context's other fields; (C, a loop over records, only where A and B leave room).
Run inside slot.sh. Results: out/helpers.json (resumable)"""
import subprocess, re, json, os, sys, time
here = os.path.dirname(os.path.abspath(__file__)); os.chdir(here); T0 = time.time(); LIM = float(sys.argv[1]) if len(sys.argv) > 1 else 480
K = "./enum/knots-h"; F = "out/helpers.json"; D = json.load(open(F)) if os.path.exists(F) else {"M": {}, "A": {}, "B": {}, "C": {}}
def save(): json.dump(D, open(F, "w"), indent=0)
def run(f, b, *a):
    o = subprocess.run([K, f, str(b), "show=6", "classes=100000", *a], capture_output=True, text=True).stdout; res = []; cl = None
    for l in o.split("\n"):
        if l.startswith("== "): cl = l[3:]
        m = re.match(r"  (\d+) bits, steps \[([\d.]+).*?\]  (.*)", l)
        if m: res.append((int(m[1]), float(m[2]), cl, m[3]))
    return "  complete" in o.split("\n")[0], res
if not D["M"]:
    for f, b in (("o-KX", 95), ("o-XK", 95), ("o-X", 80), ("l-KX", 95), ("l-XK", 95), ("l-X", 80), ("l-cK", 85)):
        ok, r = run(f"p/{f}.txt", b, "secs=60"); print(f, b, ok, len(r), flush=True)
        for x in r:
            if re.search(r"\b(fn|bool|pair|k|rec)\b", x[2]) : continue
            t = x[3].replace("?", "error"); m = re.search(r"\((\\.*)", t)
            # cut the helper out of its call
            i = t.index("(\\") if "(\\" in t else None
            if i is None: continue
            d = 0
            for j in range(i, len(t)):
                d += t[j] == "("; d -= t[j] == ")"
                if d == 0: break
            h = t[i:j + 1]
            if h.count("a") and "K" not in h and "X" not in h: D["M"].setdefault(h, [x[0], x[1], f + ": " + x[2]])
    save()
print(len(D["M"]), "helpers", flush=True)
def job(name, world, want, x0, M, b):
    f = f"out/tmp-h{os.getpid()}.txt"
    open(f, "w").write(f"leaves K X\nbi #headList #tailList #dropList #unConstrData\nints\nwant {want}\n" + "".join(f"probe hit 0 90 1 {world}:{n} [(\\ o ?P) {M}]\n" for n in (2, 3)))
    ok, r = run(f, b, "secs=20"); os.unlink(f); return ok, sorted(r, key=lambda x: (x[0], x[1]))[:3]
for M, (mb, st, cl) in sorted(D["M"].items(), key=lambda kv: kv[1][0]):
    for name, world, want, top in (("A", "chainl", "30 41", 60), ("B", "chain", "57 47 61", 48)):
        if M in D[name]: continue
        if time.time() - T0 > LIM: save(); sys.exit(print("time is up, run again"))
        for b in range(30, top + 1, 6):
            ok, r = job(name, world, want, None, M, b)
            if r or not ok: break
        D[name][M] = [ok, b, r]
    save()
rows = sorted((D["M"][M][0] + (D["A"][M][2] or [[99]])[0][0] + (D["B"][M][2] or [[99]])[0][0], M) for M in D["M"])
for t, M in rows[:40]: print(t, D["M"][M], "A", D["A"][M][2][:1], "B", D["B"][M][2][:1], M)
