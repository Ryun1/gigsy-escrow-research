"""lab/cost.py FILE.. [-p]: size and local cost of candidates (.src notation, or .hex)."""
import math, sys, subprocess, re
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import uplc, ctx
def from_hex(h):
    import tempfile
    with tempfile.NamedTemporaryFile("w", suffix=".hex") as f:
        f.write(h.strip()); f.flush()
        s = subprocess.run([uplc.AIKEN, "uplc", "decode", "--hex", "-c", f.name], capture_output=True, text=True).stdout
    ts = re.findall(r"[()\[\]]|[^\s()\[\]]+", s); x = uplc.read(ts)[2]
    def c(x, env):
        if isinstance(x, str): return ("var", len(env) - 1 - max(i for i, n in enumerate(env) if n == x), x)
        h = x[0]
        if h == "APP": return ("app", c(x[1], env), c(x[2], env))
        if h == "lam": return ("lam", c(x[2], env + [x[1]]), x[1])
        if h in ("force", "delay"): return (h, c(x[1], env))
        if h == "builtin": return ("builtin", x[1])
        if h == "error": return ("error",)
        if h == "case": return ("case", c(x[1], env), [c(b, env) for b in x[2:]])
        if h == "constr": return ("constr", int(x[1]), [c(b, env) for b in x[2:]])
        ty, v = x[1], x[2] if len(x) > 2 else None
        if ty == "integer": return ("con", "int", int(v))
        if ty == "bytestring": return ("con", "bytes", bytes.fromhex(v[1:]))
        if ty == "unit": return ("con", "unit", ())
        if ty == "bool": return ("con", "bool", v == "True")
        if ty == "data":
            assert v == ["Constr", "1", ["APP"]], x; return ("con", "data", ("C", (1, [])))
        if ty == ["list", "data"]: assert v == ["APP"], x; return ("con", "list", [])
        raise NotImplementedError(x)
    return c(x, [])
def load(p):
    s = Path(p).read_text()
    return from_hex(s) if str(p).endswith(".hex") else uplc.parse(s)
def score(t, cases=None, prof=None):
    rs = [uplc.evaluate(t, c, prof) for c in (cases or ctx.AWARDS)]
    assert all(r[0] == ("unit", ()) for r in rs), "did not return unit"
    mem, cpu = (round(sum(r[i] for r in rs) / len(rs)) for i in (1, 2))
    n = uplc.size(t)
    return dict(bytes=n, bits=uplc.bits(t), mem=mem, cpu=cpu, steps=sum(r[3] for r in rs) / len(rs), award=math.ceil(n * 44 + mem * .0577 + cpu * .0000721))
if __name__ == "__main__":
    for p in [a for a in sys.argv[1:] if a != "-p"]:
        prof = {} if "-p" in sys.argv else None
        try: s = score(load(p), prof=prof)
        except uplc.Fail: print(f"{Path(p).name}: FAILS a priced award"); continue
        print(f"{Path(p).name}: award {s['award']}  {s['bytes']} bytes ({s['bits']} bits, {8 * (s['bytes'] - 2) - s['bits']} spare)  {s['mem']} mem  {s['cpu']} cpu  {s['steps']:.1f} steps")
        if prof:
            for k, v in sorted(prof.items(), key=lambda kv: -kv[1]): print(f"    {k:24} {v / len(ctx.AWARDS):8.1f}")
