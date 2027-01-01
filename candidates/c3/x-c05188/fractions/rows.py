"""rows.py NAME [set=slot:choice]   every row alone, right or wrong on all the stored transactions (the same binary as check.sh), and the table for the memo"""
import sys, subprocess, time
sys.argv = [sys.argv[0], sys.argv[1], *sys.argv[2:], "room=0"]
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()): import solve as S
sys.path.insert(0, str(S.R / "lab/c3")); import cases
D = S.H / "rows"; D.mkdir(exist_ok=True); T = time.time(); n = 0; seen = {}
tag = S.name + ("-opener" if S.M is S.lock2 else "") + "".join("-" + x for x in S.SET.values())
for k in S.names:
    for x, o in enumerate(S.opts[k]):
        s = S.singles[k, x]
        if not x: continue
        if not s: print(f"| {k} | {S.label(o)} | only with another row | | | |"); continue
        src = S.M.build(S.name, {**S.BASE, **o}); f = D / f"{tag}-{n:03d}.src"; n += 1
        f.write_text(f"; {S.label(o)}\n{src}\n")
        t = cases.tok(S.uplc.parse(src))
        if t not in seen:
            g = D / "x.tok"; g.write_text(t + "\n")
            r = subprocess.run([S.R / "candidates/c3/tools-b87ff1/bin/size", S.R / f"lab/c3/work/{S.name}.cases", g, "--check"], capture_output=True, text=True).stdout.strip().splitlines()
            seen[t] = r[-1].split("|")[1].split(":")[0].strip() if r else "no answer"
        p = S.price(src, S.C); print(f"| {k} | {S.label(o)} | {s[0]:+d} | {s[1]:+.3f} | {p[0]} bits, {p[2]:.3f} | {seen[t]} |")
print(f"{n} rows, {len(seen)} programs, {time.time() - T:.1f} s", file=sys.stderr)
