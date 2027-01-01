"""table.py: one row for each different (price, bits, run costs) under 10,700 in all.txt: wrong answers on the 14,046 stored transactions, and the memo line that names the file."""
import re, subprocess, sys
from pathlib import Path
from priceall import R, engine
sys.path.insert(0, str(R / "lab/c3")); import cases
memos = [(m.name, l) for m in sorted((R / "inbox").glob("*.md")) for l in m.read_text(errors="ignore").splitlines()]
rows = []; seen = set()
for l in open("all.txt"):
    f = l.split()
    if l[0] == ";" or not 9500 < int(f[0]) < 10700 or "/weak" in l: continue
    k = (f[0], f[2], f[4], f[5], "UNSAFE" in l)
    if k in seen: continue
    names = [x for x in f[7:] if x.endswith(".src")]
    if not names: continue
    seen.add(k); rows.append((f, names))
toks = []
for f, n in rows:
    try: toks.append(cases.tok(engine.Program(R / "candidates" / n[0]).term))
    except (SystemExit, Exception): toks.append(None)
B = [str(R / "lab/c3/moves/target/release/moves"), str(R / "lab/c3/work/escrow.cases"), "reps.tok", "--check"]; ans = {}
def go(ix):
    """a program the checker can't read stops the whole run, so halve until it's found"""
    if not ix: return
    Path("reps.tok").write_text("\n".join(toks[i] for i in ix) + "\n"); o = subprocess.run(["nice", "-n", "10", *B], capture_output=True, text=True).stdout.splitlines()
    if len(o) == len(ix):
        for i, l in zip(ix, o): m = re.search(r"\| (\d+) of", l); ans[i] = m[1] if m else "can't run"
    elif len(ix) == 1: ans[ix[0]] = "can't run"
    else: go(ix[:len(ix) // 2]); go(ix[len(ix) // 2:])
go([i for i, t in enumerate(toks) if t]); it = iter([ans[i] for i, t in enumerate(toks) if t]); print(f"; {len(rows)} rows, {len(ans)} given to the checker")
for (f, n), t in zip(rows, toks):
    w = next(it, "?") if t else "not checked"; says = ""
    for x in n:
        b = Path(x).stem
        for m, l in memos:
            if re.search(r"(?<![\w-])" + re.escape(b) + r"(?![\w-])", l) and re.search(r"exact|hole|wrong|verify|UNSAFE|EXACT", l): says = f"{m}: {'exact' if re.search(r'exact', l, re.I) and not re.search(r'not exact|inexact|NOT exact|UNSAFE', l) else 'see'}"; break
        if says: break
    print(f"{f[0]}\t{f[2]}\t{f[3]}\t{f[4]}\t{f[5]}\t{w}\t{n[0]}\t{says or 'not named in a memo'}")
