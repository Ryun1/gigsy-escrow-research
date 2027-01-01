#!/usr/bin/env python3
"""climb.py LEVEL FILE.src.. [--width 10] [--secs 55] [--jobs 4] [--with builtin,builtin] [--more]
Refills every part of a program (refill.sh), from several programs at once: each round keeps the WIDTH best by smooth price (price without the rounding to whole bytes) and goes on from those,
until a round finds nothing better or the time is up. Give it several different programs of your own as starts. Then any.sh on the cheapest finds until one passes everything.
Kept as candidates/c3/LEVEL/best-PRICE.src. Working files stay in a new folder under /tmp."""
import re, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
R = Path(__file__).resolve().parents[2]
MODES = [["--lo", "12", "--hi", "39", "--secs", "3"], ["--lo", "40", "--hi", "66", "--secs", "5"], ["--kept", "1", "--lo", "12", "--hi", "40", "--secs", "2"]]
sys.path[:0] = [str(R / "lab/r2"), str(R / "lab")]
import engine, uplc; sys.path.insert(0, str(R / "lab/c3")); import c3
def up(t, c=0):
    k = t[0]
    if k == "var": return ("var", t[1] + (t[1] >= c), *t[2:])
    if k == "lam": return ("lam", up(t[1], c + 1), *t[2:])
    if k in ("force", "delay"): return (k, up(t[1], c))
    if k == "app": return (k, up(t[1], c), up(t[2], c))
    if k == "constr": return (k, t[1], [up(x, c) for x in t[2]])
    if k == "case": return (k, up(t[1], c), [up(x, c) for x in t[2]])
    return t
def forced(t):
    while t[0] == "force": t = t[1]
    return t[1] if t[0] == "builtin" else None
def tidy(t):
    """[g [#tailList x]] and [g [#sndPair x]] are both (case x (\\ _ g)): same answers, a builtin less. 13 bits off a second element."""
    k = t[0]
    if k == "lam": return ("lam", tidy(t[1]), *t[2:])
    if k in ("force", "delay"): return (k, tidy(t[1]))
    if k == "constr": return (k, t[1], [tidy(x) for x in t[2]])
    if k == "case": return (k, tidy(t[1]), [tidy(x) for x in t[2]])
    if k == "app":
        f, x = tidy(t[1]), tidy(t[2])
        if x[0] == "app" and forced(x[1]) in ("tailList", "sndPair") and f[0] != "lam" and not (f[0] == "app" and forced(f) is None and f[1][0] == "var"): return ("case", x[2], [("lam", up(f), "_")])
        return (k, f, x)
    return t
def smooth(p, bits): n = bits // 8 + 1; return p - 44 * (n + (1 if n < 24 else 2 if n < 256 else 3)) + 5.5 * bits
def main(a):
    o = dict(width=10, secs=55, jobs=4); extra = []; files = []
    while a:
        x = a.pop(0)
        if x[:2] == "--" and x[2:] in o: o[x[2:]] = int(a.pop(0))
        elif x == "--with": extra += [x, a.pop(0)]
        elif x == "--more": extra.append(x)
        else: files.append(x)
    if len(files) < 2: sys.exit(__doc__)
    lev, *files = files; T = Path(tempfile.mkdtemp(prefix="c3climb.", dir="/tmp")); t0 = time.time(); n = [0]; seen = set(); left = lambda: o["secs"] - (time.time() - t0)
    D = R / f"lab/c3/work/{lev}.cases"
    if not D.exists(): subprocess.run([R / "lab/c3/refill.sh", lev, files[0], "--check"], cwd=R, check=True, stdout=subprocess.DEVNULL)
    def job(f, m):
        if left() < 1: return f, None, [], (0, 0)
        n[0] += 1; k = n[0]; r = subprocess.run([R / "lab/c3/refill.sh", lev, str(f), "--sharp", str(T / f"{k}.sharp"), "--total", str(max(2, min(25, int(left())))), *m, *extra], cwd=R, capture_output=True, text=True).stdout
        b = re.search(r"base price ([\d.]+) bits (\d+).* wrong (\S+)", r)
        if not b or b[3] != "None": print(f"{f}: {'wrong on the test transactions' if b else 'could not be read: ' + r[-300:]}"); return f, None, [], (0, 0)
        g = [(float(p), int(c), s) for p, c, s in re.findall(r"^CHEAPER MUTANT ([\d.]+) (\d+) (.*)$", r, re.M) + re.findall(r"^  FOUND ([\d.]+) (\d+) bits: (.*)$", r, re.M)]
        return f, (float(b[1]), int(b[2])), g, (len(re.findall("^#", r, re.M)), r.count("COMPLETE"))
    beam = [Path(f).resolve() for f in files]
    for i, f in enumerate(files):
        a = uplc.parse(Path(f).read_text()); b = tidy(a)
        if b != a: g = T / f"tidy{i}.src"; g.write_text(c3.show(b) + "\n"); beam.append(g)
    best = {}; low = 1e9
    with ThreadPoolExecutor(o["jobs"]) as ex:
        for rnd in range(1, 60):
            new = []; parts = [0, 0]
            for f, b, g, c in ex.map(lambda x: job(*x), [(f, m) for f in beam for m in MODES]):
                parts[0] += c[0]; parts[1] += c[1]
                if b and rnd == 1: s = f.read_text(); best[s] = (b[0], b[1]); low = min(low, smooth(*b))
                for p, bits, s in g:
                    if s not in seen: seen.add(s); best[s] = (p, bits); new.append((smooth(p, bits), p, bits, s))
            if not best: return 1
            new.sort(); m = min(best.values()); print(f"round {rnd}: {len(beam)} programs, {parts[1]} of {parts[0]} parts finished, {len(new)} new; cheapest {m[0]:.1f}, smooth {min([low] + [x[0] for x in new[:1]]):.1f}  [{time.time() - t0:.0f}s]", flush=True)
            if not new or new[0][0] > low + 12 or left() < 2: print("stopped:", "out of time" if left() < 2 else "nothing better"); break
            low = min(low, new[0][0]); beam = []
            for i, x in enumerate(new[:o["width"]]): f = T / f"r{rnd}-{i}.src"; f.write_text(x[3] + "\n"); beam.append(f)
    out = R / f"candidates/c3/{lev}"; out.mkdir(parents=True, exist_ok=True)
    for i, (s, (p, bits)) in enumerate(sorted(best.items(), key=lambda x: x[1])[:6]):
        f = T / f"end{i}.src"; f.write_text(s if s.endswith("\n") else s + "\n"); r = subprocess.run([R / "lab/c3/any.sh", lev, str(f)], cwd=R, capture_output=True, text=True); txt = "\n".join(l for l in r.stdout.splitlines() if "reference" not in l)
        if r.returncode == 0: k = out / f"best-{re.search(r'^end.*?hex: (\d+) ', r.stdout, re.M)[1]}.src"; k.write_text(f.read_text()); print(s.strip()); print(txt); print("kept as", k.relative_to(R)); return 0
        print(f"{p:.1f} fails the full check: {txt[-400:]}")
    return 1
if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
