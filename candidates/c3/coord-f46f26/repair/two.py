"""two.py NAME LIVE MIN SECS TAG FILE.tsv.. -- repair options: repairs every wrong program of the tables (from --loose) that costs MIN or more, cheapest rebuilds first, under LIVE."""
import subprocess, sys, time, re, os; from pathlib import Path
R = Path("/Users/xxxx/auto-research/gigsy-escrow-research"); H = R / "candidates/c3/coord-f46f26/repair"; i = sys.argv.index("--"); n, live, low, secs, tag, *fs = sys.argv[1:i]; opt = sys.argv[i + 1:]; live = float(live); t0 = time.time()
F = {}
for f in fs:
    for l in open(H / f if f.endswith(".tsv") else H / "out" / f / "loose.tsv"): p, b, *k, s = l.rstrip("\n").split("\t"); F[s] = (float(p), int(b), int(k[0]) if k else 0)
L = sorted((x for x in F.items() if x[1][0] >= float(low)), key=lambda x: x[1][0], reverse="CHEAP" not in os.environ) if "ASIS" not in os.environ else list(F.items()); print(len(L), "programs", flush=True); done = opened = 0; best = []
for j, (s, (p, b, k)) in enumerate(L):
    if j < int(os.environ.get("FROM", 0)): continue
    if time.time() - t0 > float(secs): break
    top = b
    while 44 * ((top + 1) // 8 + 1 - (b // 8 + 1)) + p < live and top < b + 80: top += 1          # the most bits that could still win at the same run
    (H / "two").mkdir(exist_ok=True); src = H / f"two/{tag}-{j}.src"; src.write_text(s + "\n"); room = int(os.environ.get("ROOM", top - b))
    subprocess.run(["nice", str(H / "run.sh"), n, str(src), f"two-{tag}-{j}", str(live - .005), "--room", str(room), "--slack", os.environ.get("SLACK") or str(min(room, 34)), *opt], capture_output=True)
    o = (H / f"out/two-{tag}-{j}/out").read_text(); a = len(re.findall("^#", o, re.M)); c = o.count(" COMPLETE"); done += 1; opened += a - c; got = re.findall(r"FOUND ([\d.]+) (\d+) bits: (.*)", o); best += got
    print(f"{j} {p:.2f} {b} bits, wrong on {k}, room {room}: {c} of {a} parts{' stopped' if 'stopped before' in o else ''}", *(f"FOUND {q} {z}" for q, z, _ in got[:2]), flush=True)
    for q, z, t in got[:3]: (H / f"two/FOUND-{n}-{q}-{z}.src").write_text(t + "\n")
print(f"{done} of {len(L)} programs, {opened} parts not finished, {len(best)} finds, {time.time() - t0:.0f} s")
