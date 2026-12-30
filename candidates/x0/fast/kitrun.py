"""kitrun.py FILE.src..: the kit's own engine on stored transactions (every quick suite, the datum-hash and stored-script traps, x10's witnesses). Runs every builtin the kit runs."""
import gc, pickle, sys, time
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parents[2] / "lab/r2"), str(HERE.parents[2] / "lab")]
import engine
def run(files):
    gc.disable(); G = pickle.loads((HERE / "kitcases.pkl").read_bytes()); out = []; na = sum(a for a, _ in G); sys.setrecursionlimit(20000)
    for f in files:
        t = time.time()
        try:
            p = engine.Program(f); lets = refuses = over = 0; first = ""
            for i, (want, runs) in enumerate(G):
                y = p.answer(runs)
                if y > 1: over += 1
                if (y == 1) != bool(want):
                    lets += y == 1; refuses += y != 1
                    if not first: r = runs[0].v[1][1]; first = f" first: group {i}, redeemer {repr(r)[:90]}"
        except Exception as e: out.append((f, None, f"{type(e).__name__}: {e}")); continue
        out.append((f, lets + refuses == 0, f"kit engine: {lets + refuses} of {len(G)} wrong ({na} allowed): lets out {lets}, refuses {refuses}, {over} over budget or stopped{first} [{time.time() - t:.1f}s]"))
    return out
if __name__ == "__main__":
    for f, ok, m in run(sys.argv[1:]): print("NOT CHECKED" if ok is None else "0 WRONG    " if ok else "WRONG      ", f + ":", m)
