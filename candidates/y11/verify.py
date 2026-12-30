"""verify.py FILE.. : every quick check on a find. Exit code 0 only if every check on every file positively passes; a crash, a missing file or output it can't read is a failure."""
import subprocess, sys, re, os, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]; PY = str(ROOT / ".venv/bin/python")
def run(*c):
    try: p = subprocess.run(c, cwd=ROOT, capture_output=True, text=True, timeout=900)
    except subprocess.TimeoutExpired: return 1, "timed out"
    return p.returncode, p.stdout + ("\n" + p.stderr if p.returncode else "")
def lines(o): return [l for l in o.splitlines() if l.strip()]
def last(o): return (lines(o) or ["no output"])[-1][:150]
def price(f):
    r, o = run(PY, "lab/r2/price.py", "round2", f); l = [x for x in lines(o) if x.startswith(pathlib.Path(f).name + ":")]; ok = r == 0 and len(l) == 1 and re.search(r": award \d+ ", l[0]) and "FAILS" not in l[0]; return bool(ok), (l[0].split(": ", 1)[1][:150] if l else last(o))
def fast(f):
    r, o = run("bash", "candidates/x0/fast/fast.sh", f); ok = r == 0 and re.search(r"^0 WRONG\s", o, re.M) and not re.search(r"^WRONG|aimed traps.*: [1-9]\d* of \d+ wrong", o, re.M); return bool(ok), next((l[:150] for l in lines(o) if "WRONG" in l), last(o))
def pair(script):
    def g(f):
        r, o = run(PY, script, f); v = re.findall(r"^(.*?) (\[[^\]]*\])$", o, re.M); return r == 0 and len(v) == 2 and v[0][0].startswith("reference") and v[0][1] == v[1][1], "; ".join(f"{pathlib.Path(a).name} {b}" for a, b in v) or last(o)
    return g
def witness(f):  # lines with 'without it' are about witness.py's own example programs, not the file
    r, o = run(PY, "candidates/x10/witness.py", f); t = [l for l in lines(o) if re.search(r"\breference\s+[0-3]\b", l) and "without it" not in l]; bad = [l for l in t if "all agree" not in l]; return r == 0 and len(t) >= 20 and not bad, f"{len(t)} cases, {len(bad)} differ" + (": " + bad[0][:100] if bad else "") if t else last(o)
def batch(f):
    r, o = run(PY, "candidates/w20/batch.py", f); v = [tuple(map(int, m)) for m in re.findall(r"transaction: (\d+), with 100 plain inputs before them: (\d+)", o)]; return r == 0 and len(v) == 2 and all(a >= b for a, b in zip(v[1], v[0])), f"{v[1]} against the reference's {v[0]}" if len(v) == 2 else last(o)
def award(f):
    r, o = run(PY, "candidates/y11/batch_award.py", f); t = [l for l in lines(o) if re.match(r"(award|refund|awards)\b", l)]; bad = [l for l in t if "WORSE" in l or "refused" in l]; return r == 0 and len(t) == 10 and not bad, f"{len(t)} kinds, {len(bad)} worse" + (": " + bad[0][:100] if bad else "") if t else last(o)
def hostile(f):  # odd tags, script winners, extra fields, on transactions with certificates, proposals, treasury and donation (Q111)
    r, o = run(PY, "candidates/w25/hostile.py", f); h = re.findall(r"^(\d+) cases, reference accepts (\d+)$", o, re.M); v = re.findall(r"^\S+ (\d+) differ (\[.*\])$", o, re.M); return r == 0 and h == [("292", "2")] and len(v) == 1 and v[0][0] == "0", f"{h[0][0]} cases, {v[0][0]} differ" + (": " + v[0][1][:100] if v[0][0] != "0" else "") if h and v else last(o)
CHECKS = [("price", price), ("fast.sh", fast), ("trap2", pair("candidates/y1/trap2.py")), ("trap_refscript", pair("candidates/x1/trap_refscript.py")), ("witness", witness), ("refund batches", batch), ("large awards", award), ("hostile tags", hostile)]
if len(sys.argv) < 2: print(__doc__); sys.exit(2)
fail = 0
for a in sys.argv[1:]:
    p = pathlib.Path(a); p = p if p.is_absolute() else (ROOT / p if (ROOT / p).is_file() else pathlib.Path.cwd() / p); print(f"=== {a}")
    if not p.is_file(): print("  FAIL  no such file"); fail += 1; continue
    f = os.path.relpath(p, ROOT); res = [(n, *c(f)) for n, c in CHECKS]
    for n, ok, note in res: print(f"  {'ok  ' if ok else 'FAIL'}  {n:15s} {note}")
    bad = [n for n, ok, _ in res if not ok]; fail += bool(bad); print("  ==> " + ("FAILED: " + ", ".join(bad) if bad else "passed every quick check; full and judge (candidates/y0/run.sh) still to run"))
sys.exit(1 if fail else 0)
