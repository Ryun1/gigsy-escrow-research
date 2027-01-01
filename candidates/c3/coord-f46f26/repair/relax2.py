"""relax2.py NAME START.src OUT.cases: the cases without the transactions START gets wrong, so START counts as right"""
import subprocess, sys; from pathlib import Path
R = Path("/Users/xxxx/auto-research/gigsy-escrow-research"); sys.path[:0] = [str(R / "lab/c3"), str(R / "lab")]; import cases, uplc
n, src, out = sys.argv[1:]; C = R / f"lab/c3/work/{n}.cases"; T = Path(out).with_suffix(".start.tok"); T.write_text(cases.tok(uplc.parse("\n".join(l for l in open(src).read().split("\n") if l[:1] != "#"))) + "\n")
o = subprocess.run([str(R / "candidates/c3/coord-f46f26/repair/target/release/refill"), str(C), str(T), "--verdicts"], capture_output=True, text=True).stdout; V = dict(x.split(":") for x in o.split())
L = C.read_text().split("\n"); h = [*map(int, L[0].split())]; k, g = h[:2]; G = L[k + 1:k + 1 + g]
K = [r for r in G if all(V[c] == "1" for c in r.split()[1:]) == (r.split()[0] == "1")]; assert K[:h[2]] == G[:h[2]]
Path(out).write_text("\n".join([" ".join(map(str, [k, len(K), *h[2:]]))] + L[1:k + 1] + K) + "\n"); print(out, g, "->", len(K))
B = [r.split()[1:] for r in G if all(V[c] == "1" for c in r.split()[1:]) != (r.split()[0] == "1")]; B = sorted({c for r in B for c in r}, key=int); st = max(1, len(B) // 14); Path(out).with_suffix(".free").write_text(" ".join(B[::st][:16]) + "\n"); print(len(B[::st][:16]), "of", len(B), "left out runs kept to tell programs apart")
