"""check.py FILE.src.. [--full]: price a candidate, then a fast differential test against the real contract (~10 s).
Prints the first few counterexamples. --full adds redeem, marker, grid, fuzz and ledger (minutes; only for award <= 12856).
A price without 'quick 0 diffs' means nothing. A quick pass is not a proof either: use --full before claiming anything."""
import sys, subprocess, time
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(ROOT / "candidates/auto")); sys.path.insert(0, str(ROOT / "lab"))
import core, cost, uplc
def brief(run):
    tx, red, pur = run.v[1][0], run.v[1][1], run.v[1][2]; f = tx.v[1]
    return f"red={str(red.key)[:110]} purposeTag={pur.v[0]} datum={str(pur.v[1][-1].key)[:90]} nIn={len(f[0].v)} nOut={len(f[2].v)} signers={[s.v[:1].hex() for s in f[8].v]} lo={f[7].v[1][0].v[1][0].key}"
S = None
def quick(t, n=2500, seed=11):
    global S
    S = S or cached(n, seed); f = core.comp(core.named(t)); bad = []
    for runs, want in S:
        try: got = core.allowed(f, runs)
        except RecursionError: got = False
        if got != want: bad.append((want, got, runs))
    return bad
def exact(t):
    """An award to a SCRIPT address whose hash bytes equal the poster's key hash: the real contract pays it (it compares the whole credential)."""
    from ctx import C, ref, datum, out, context, h28, value, ADA
    f = core.comp(core.named(t)); own, d = ref(5), datum(); same = []
    for st in (C(1), C(0, C(0, C(0, h28(0x12))))):
        w = C(0, C(1, h28(1)), st); pay = C(0, w, value(100 * ADA), C(0), C(1))
        runs = [core.mk(context([(own, out("contract", 100 * ADA, d))], [pay], ["poster"], C(0, w), own, d))]
        same.append(core.allowed(f, runs) == core.allowed(core.REAL, runs))
    return all(same)
def fakes():
    """lab/marker.py's cases on the fast evaluator: awards whose 'winner' is any piece of the transaction, unpaid, underpaid or paid."""
    import marker
    from ctx import C, I, ref, datum, out, context, ADA, HOUR, DEADLINE
    r = []; own, d = ref(5), datum(); A = 100 * ADA
    for outs in ([], [out("thief", 5 * ADA)], [out("builder", A - 1), out("poster", A)], [out("builder", A)], [out("contract", 5 * ADA, d), out("thief", A)]):
        for extra in ([], [I(1)]):
            mk = lambda w: context([(ref(2), out("poster", A)), (own, out("contract", A, d))], outs, ["poster"], C(0, w, *extra), own, d, DEADLINE - HOUR, DEADLINE)
            for w in {repr(x): x for x in marker.subterms(mk(I(0)))}.values():
                runs = [core.mk(mk(w))]; r.append((runs, core.allowed(core.REAL, runs)))
    return r
def cached(n, seed):
    """The test set with the real contract's answers, kept on disk so that later runs start in a second."""
    import pickle, hashlib, os
    h = hashlib.sha256(b"".join((ROOT / q).read_bytes() for q in ("candidates/auto/core.py", "lab/ctx.py", "lab/fuzz.py", "lab/marker.py", "lab/uplc.py", "candidates/n1-tools/check.py"))).hexdigest()[:12]
    f = Path(__file__).parent / f"suite-{n}-{seed}-{h}.pkl"
    if f.exists(): return pickle.loads(f.read_bytes())
    r = core.suite(n, seed) + fakes(); g = f.with_suffix(f".{os.getpid()}"); g.write_bytes(pickle.dumps(r)); os.replace(g, f); return r
def main(a):
    full = "--full" in a; rc = 0
    for p in [x for x in a if not x.startswith("-")]:
        t0 = time.time()
        try: t = cost.load(p); r = cost.score(t)
        except uplc.Fail: print(f"{p}: FAILS a priced award"); rc = 1; continue
        except Exception as e: print(f"{p}: {type(e).__name__} {e}"); rc = 1; continue
        bad = quick(t)
        print(f"{p}: award {r['award']} ({r['award']-12856:+d} vs record) {r['bytes']}B {r['bits']} bits ({r['bits']-1719:+d}) steps {r['steps']:.0f} exec {r['award']-44*r['bytes']} | {'EXACT' if exact(t) else 'HASH-ONLY'} | quick {len(bad)} diffs of {len(S)} [{time.time()-t0:.0f}s]")
        for want, got, runs in bad[:4]: print(f"   real {want} cand {got} runs {len(runs)}: {brief(runs[0])}")
        rc |= bool(bad)
        if full and not bad:
            from concurrent.futures import ThreadPoolExecutor
            jobs = [c for c in (["grid.py", p], ["redeem.py", p], ["marker.py", p], ["fuzz.py", p, "5000", "3"], ["fuzz.py", p, "5000", "4"], ["ledger.py", p, "8000", "5"]) if (ROOT / "lab" / c[0]).exists()]
            jobs = [[str(ROOT / "lab" / c[0]), *c[1:]] for c in jobs] + [[str(ROOT / q), p] for q in ("candidates/r2-value/tokens.py", "candidates/lead-b/datumwinner.py")]
            with ThreadPoolExecutor(4) as ex:
                for o in ex.map(lambda c: subprocess.run([sys.executable, *c], capture_output=True, text=True), jobs):
                    rc |= o.returncode; print("  ", (o.stdout + o.stderr).strip()[-400:], flush=True)
    return rc
if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
