"""back.py NAME BELOW FIRST LAST STEP SECS [repair options]: puts the one-redeemer check back into frames FIRST, FIRST+STEP .. of NAME.frames, prints what is under BELOW."""
import re, subprocess, sys, time; from pathlib import Path
R = Path("/Users/xxxx/auto-research/gigsy-escrow-research"); H = R / "candidates/c3/coord-f46f26"; sys.path[:0] = [str(R / "lab/c3"), str(R / "lab/r2"), str(R / "lab")]
import cases, uplc
n, below, a, b, st, secs = sys.argv[1], sys.argv[2], *map(int, sys.argv[3:7]); opt = sys.argv[7:] or "--lo 4 --hi 31 --slack 24 --secs 1.5 --total 6".split()
F = (H / f"relax/{n}.frames").read_text().split("\n")[:-1]; t0 = time.time(); done = part = none = 0; best = []; i = a
for i in range(a, min(b, len(F)), st):
    if time.time() - t0 > secs: break
    p, bits, src = F[i].split("\t"); tok = cases.tok(uplc.parse(src)); m = re.search(r"b unListData c 1 v (\d+) l b headList", tok) or re.search(r"b unListData a b headList a b tailList v (\d+)", tok)
    if not m: none += 1; continue
    d = H / f"relax/tmp/{n}-{a}"; (d / "found").mkdir(parents=True, exist_ok=True); (d / "x.tok").write_text(tok + "\n")
    o = subprocess.run([str(H / "repair/target/release/refill"), str(R / f"lab/c3/work/{n}.cases"), "x.tok", "--sharp", f"g{i}.sharp", "--repair", "--good", str(H / f"repair/out/good-{n}/good.tok"), "--below", below, "--room", "125", "--piece", f"a b unMapData a b headList a a b dropList ki 8 v {m[1]}"] + opt, cwd=d, capture_output=True, text=True).stdout
    done += 1; part += len(re.findall(r"^#", o, re.M)) - o.count("COMPLETE"); best += [(float(q), int(z), i, s) for q, z, s in re.findall(r"FOUND ([\d.]+) (\d+) bits: (.*)", o)]
best = sorted(set(best)); print(f"{n} from {a} step {st}: {done} frames done, {none} without a known way to the transaction, {part} parts not finished, {len(best)} finds under {below}, {time.time() - t0:.0f} s, last {i} of {len(F)}")
for x in best[:6]: print(*x, sep="\t")
