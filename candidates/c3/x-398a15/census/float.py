"""float.py LEVEL BASE.src "CHECK" BEST_BITS OUTDIR [--kept 1] [--hi 60] [--secs 6] [--each 60] [--total 500]
BASE lacks one check. CHECK is the check with E for what comes after, e.g. "(case [#tailList [#unMapData m]] error E)". It is put in front of every
subterm in turn (exact, but dear); the wide refill then looks for a term that does the check and its neighbours' work at once, with at most BEST_BITS
in all. One line a place in OUTDIR/log.txt; places done are skipped, so it can be started again."""
import sys, subprocess, time, re
from pathlib import Path
R = Path("/Users/xxxx/auto-research/gigsy-escrow-research"); H = R / "candidates/c3/x-398a15/census"
sys.path[:0] = [str(R / "lab/c3"), str(R / "lab/r2"), str(R / "lab")]
import uplc, cases
def opt(k, d): return type(d)(sys.argv[sys.argv.index(k) + 1]) if k in sys.argv else d
def kids(t):
    k = t[0]
    return [t[1]] if k in ("lam", "force", "delay") else [t[1], t[2]] if k == "app" else [t[1], *t[2]] if k == "case" else list(t[2]) if k == "constr" else []
def put(t, p, f, env=()):
    """f(subterm, names bound there, inner last) at path p; paths as in refill"""
    if not p: return f(t, env)
    i, k = p[0], t[0]
    if k == "lam": return ("lam", put(t[1], p[1:], f, (*env, t[2])), t[2])
    if k == "app": return ("app", *(put(x, p[1:], f, env) if j == i else x for j, x in enumerate(t[1:3])))
    a = [put(x, p[1:], f, env) if j == i else x for j, x in enumerate(kids(t))]
    return ("case", a[0], a[1:]) if k == "case" else ("constr", t[1], a)
def paths(t, p=(), env=()):
    yield p, t, env
    if t[0] == "force": return
    for i, x in enumerate(kids(t)): yield from paths(x, (*p, i), (*env, t[2]) if t[0] == "lam" else env)
def shift(u, by, c=0):
    k = u[0]
    if k == "var": return ("var", u[1] + by * (u[1] >= c), u[2])
    if k == "lam": return ("lam", shift(u[1], by, c + 1), u[2])
    if k == "app": return ("app", shift(u[1], by, c), shift(u[2], by, c))
    if k == "case": return ("case", shift(u[1], by, c), [shift(b, by, c) for b in u[2]])
    if k == "constr": return ("constr", u[1], [shift(b, by, c) for b in u[2]])
    return u
def fill(u, e, d=0):
    """the innermost free name of u (HOLE) replaced by e, the others one down"""
    k = u[0]
    if k == "var": return shift(e, d) if u[1] == d else ("var", u[1] - (u[1] > d), u[2])
    if k == "lam": return ("lam", fill(u[1], e, d + 1), u[2])
    if k == "app": return ("app", fill(u[1], e, d), fill(u[2], e, d))
    if k == "case": return ("case", fill(u[1], e, d), [fill(b, e, d) for b in u[2]])
    if k == "constr": return ("constr", u[1], [fill(b, e, d) for b in u[2]])
    return u
def main():
    lvl, base, check, best, out = sys.argv[1:6]; best = int(best); out = H / out; (out / "found").mkdir(exist_ok=True, parents=True)
    t = uplc.parse((H / base).read_text()); check = re.sub(r"\bE\b", "HOLE", check)
    def ins(e, env): return fill(uplc.conv(uplc.read(uplc.tokens(check)), [*env, "HOLE"]), e)
    log = out / "log.txt"; done = {l.split("|")[0].strip() for l in log.read_text().splitlines()} if log.exists() else set(); t0 = time.time(); n = 0; pl = []
    for p, x, e in paths(t):
        try: ins(x, e); pl.append(p)
        except NameError: pass
    for p in pl:
        key = ",".join(map(str, p)) or "top"
        if key in done: continue
        if time.time() - t0 > opt("--total", 500): print(f"stopped at {key}"); break
        q = put(t, p, ins); b = uplc.bits(q); f = out / "p.tok"; f.write_text(cases.tok(q) + "\n"); slack = best - b
        args = [str(H / "wide/target2/release/refill"), str(R / f"lab/c3/work/{lvl}.cases"), str(f), "--sharp", str(out / "cases.sharp"), "--wide", "--node", ",".join(map(str, p)), "--slack", str(slack), "--kept", str(opt("--kept", 1)), "--lo", "12", "--hi", str(opt("--hi", 70)), "--secs", str(opt("--secs", 6.0)), "--total", str(opt("--each", 60))]
        r = subprocess.run(args, capture_output=True, text=True, cwd=out); s = r.stdout
        reg = re.findall(r"^#\d+ region.*$", s, re.M); comp = sum("COMPLETE" in z for z in reg); fs = sorted(set(re.findall(r"FOUND ([\d.]+) (\d+) bits: (.*)", s)), key=lambda z: float(z[0])); n += 1
        if r.returncode: print(key, "error", r.stderr[-300:]); continue
        with open(log, "a") as g: g.write(f"{key} | {b} bits, slack {slack} | {'WRONG there' if 'wrong Some' in s else f'{comp} of {len(reg)} regions complete'} | {len(fs)} finds{' ' + fs[0][0] + ' ' + fs[0][1] if fs else ''}\n")
        for z in fs[:4]: open(out / "finds.txt", "a").write(f"{z[0]} {z[1]} {z[2]}\n")
    print(n, "places;", len(pl), "in all")
main()
