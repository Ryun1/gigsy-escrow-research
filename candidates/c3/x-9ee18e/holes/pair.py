"""pair.py NAME FACT START.src TAG LIVE [SECS_A=20] [SECS_B=120] [HI=36] [MAX=48]: two places at once.
A: from START, every program with one part replaced (whole, or one piece kept) that is right but for FACT and at least 20 under LIVE (relaxed cases).
B: the repair on each, cheapest first per distinct shape: whole parts and one piece kept, under LIVE. FOUND lines are right on all cases."""
import subprocess, sys, re, time, json
from pathlib import Path
H = Path(__file__).resolve().parent; R = H.parents[3]; RF = H / "tool/target/release/refill"; sys.path.insert(0, str(R / "lab/c3")); import cases, uplc
def main(name, fact, start, tag, live, sa=20, sb=120, hi=40, mx=50, piece=''):
    live, sa, sb = float(live), float(sa), float(sb); D = H / "pair" / tag; (D / "found").mkdir(parents=True, exist_ok=True); full = H / f"cases/{name}-plus.cases"; full = full if full.exists() else R / f"lab/c3/work/{name}.cases"
    tok = lambda src: cases.tok(uplc.parse(src)); src = "\n".join(l for l in Path(start).read_text().split("\n") if l[:1] != "#"); (D / "x.tok").write_text(tok(src) + "\n"); dump = D / f"frames.{int(time.time())}.tsv"
    for k in (0, 1):
        o = subprocess.run([RF, H / f"cases/{name}-{fact}.cases", D / "x.tok", "--sharp", D / f"a.{time.time()}.sharp", "--repair", "--below", str(live - 20), "--kept", str(k), "--lo", "4", "--hi", "52", "--max", "52", "--slack", "8", "--secs", "2", "--total", str(sa), "--many", "400", "--dump", dump], cwd=D, capture_output=True, text=True).stdout; print(f"A kept {k}:", o.strip().split("\n")[-1], o.count("COMPLETE"), "complete;", re.findall("wrong on \\d+", o))
    F = {}
    if dump.exists():
        for l in dump.read_text().split("\n"):
            if l: p, b, s = l.split("\t"); F[s] = (float(p), int(b))
    seen = {}; Fs = [s for s in sorted(F, key=lambda s: F[s]) if seen.setdefault(F[s], []).append(s) or len(seen[F[s]]) <= 3]; print(len(Fs), "frames", F[Fs[0]] if Fs else "")
    t0 = time.time(); n = done = nreg = 0; best = []
    for s in Fs:
        if time.time() - t0 > sb: break
        (D / "y.tok").write_text(tok(s) + "\n"); room = min(60, max(4, int((live - F[s][0]) / 5.5))); allc = True
        for k in (0, 1):
            o = subprocess.run([RF, full, D / "y.tok", "--sharp", D / f"b.{time.time()}.sharp", "--repair", "--below", str(live - .004), "--kept", str(k), "--lo", "4", "--hi", str(hi), "--max", str(mx if k == 0 else int(mx) - 2), "--slack", str(room), "--secs", "2", "--total", "14", "--good", D / "x.tok"] + (["--piece", piece] if piece else []), cwd=D, capture_output=True, text=True).stdout
            a, c = len(re.findall("^#", o, re.M)), o.count("COMPLETE"); nreg += a; done += c; allc &= a == c and "stopped" not in o
            for m in re.finditer(r"FOUND ([\d.]+) (\d+) bits: (.*)", o): best.append((float(m[1]), int(m[2]), m[3]))
        n += 1
    best.sort(); print(f"B: {n} of {len(Fs)} frames repaired, regions {done} of {nreg} complete, {len(best)} right under {live}, {time.time()-t0:.0f}s")
    for i, b in enumerate(best[:3]): print("FOUND", b[0], b[1], b[2]); (D / f"best{i}.src").write_text(b[2] + "\n")
main(*sys.argv[1:])
