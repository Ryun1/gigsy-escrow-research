"""fast.py FILE.src..: compare programs with the reference's stored answers. Called by fast.sh."""
import subprocess, sys, tempfile, os
from pathlib import Path
D = Path(__file__).resolve().parent; sys.path.insert(0, str(D)); import tok, uplc
import fast_known
ok, bad, kit = [], 0, []
for f in sys.argv[1:]:
    try:
        t = tok.tok(uplc.parse(Path(f).read_text())); no = fast_known.unknown(t)
    except Exception as e: no = [f"{type(e).__name__}: {e}"]
    if no: kit.append((f, ", ".join(no)))
    else: ok.append((f, " ".join(t)))
if ok:
    with tempfile.NamedTemporaryFile("w", suffix=".tok", delete=False) as h: h.write("\n".join(t for _, t in ok) + "\n")
    exe = os.environ.get("FAST_BIN", str(D / "refill"))
    ps = [subprocess.Popen(["nice", "-n", "5", exe, str(D / c), h.name, "--check"], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True) for c in ("cases.txt", "cases2.txt")]
    outs = [[l for l in p.communicate()[0].splitlines() if l.startswith("program ")] for p in ps]
    for i, (f, _) in enumerate(ok):
        a, b = (o[i] if i < len(o) else None for o in outs)
        if not a or not b: print(f"NOT CHECKED  {f}: the checker stopped early"); bad = 1; continue
        right = "| 0 of" in a and "| 0 of" in b; bad |= not right
        print(f"{'0 WRONG    ' if right else 'WRONG      '}  {f}: {a.split(': ', 1)[1]}" + ("" if "| 0 of" in b else "\n             aimed traps (stored scripts, datum hashes): " + b.split("| ", 1)[1]))
if kit:                                                # anything the fast evaluator can't run goes through the kit's own engine on fewer transactions
    import kitrun
    for (f, right, m), (_, why) in zip(kitrun.run([f for f, _ in kit]), kit):
        bad |= not right
        print(f"{'NOT CHECKED' if right is None else '0 WRONG    ' if right else 'WRONG      '}  {f}: {m}" + ("" if right is None else f" (slower set, because it uses {why})"))
sys.exit(bad)
