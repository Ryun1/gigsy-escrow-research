#!/usr/bin/env python3
"""check.py CONFIG FILE.. [--full] [--show N]: price a program, then compare it with the reference contract on generated transactions.
A transaction goes through only when every run of the contract in it passes, and that is what is compared.
Quick (a few seconds) samples every kind of transaction; --full runs them all (about a minute). A quick pass is not a proof, and a price
without EXACT means nothing: use --full before claiming anything. --show N prints up to N examples of each kind of difference (default 1)."""
import hashlib, multiprocessing, os, pickle, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import engine, gen, price
from tx import describe
JOBS, CHUNK = 4, 500
def cache_file(cfg):
    h = hashlib.sha256(sys.version[:4].encode())
    for f in (gen.HERE / "engine.py", gen.HERE / "tx.py", gen.HERE / "gen.py", cfg.PATH, cfg.REFERENCE_PATH): h.update(f.read_bytes())
    (gen.HERE / "cache").mkdir(exist_ok=True); return gen.HERE / f"cache/{cfg.NAME}-{h.hexdigest()[:12]}.pkl"
G = {}
def work(job):
    """cases lo..hi of one suite: the reference's answers where they aren't known, and where each program differs"""
    si, lo, hi = job; s = G["suites"][si]; known = G["known"].get(s.name, b""); want = bytearray(); bad = [[] for _ in G["programs"]]; lost = [0] * len(bad)
    for i in range(lo, hi):
        runs = s.case(i).runs(); w = known[i] if i < len(known) and known[i] < 2 else G["ref"].answer(runs) == 1; want.append(w)
        for k, p in enumerate(G["programs"]):
            if lost[k] > 3: continue                       # it loops: no point in waiting for the rest of this batch
            g = p.answer(runs); lost[k] += g == 3
            if g != w and (w or g == 1) or lost[k] > 3: bad[k].append((i, g))
    return si, lo, bytes(want), bad
def compare(cfg, ref, programs, full, suites=None):
    """-> (suites, {suite: answers}, per program [(suite, case, the program's answer)])"""
    S = suites or gen.suites(cfg); f = cache_file(cfg)
    try: known = pickle.loads(f.read_bytes())
    except (OSError, pickle.UnpicklingError, EOFError): known = {}
    G.update(suites=S, ref=ref, programs=programs, known=known); fresh = False
    jobs = [(si, lo, min(lo + CHUNK, n)) for si, s in enumerate(S) for n in [s.full if full else s.quick] for lo in range(0, n, CHUNK)]
    ans = {s.name: bytearray(known.get(s.name, b"").ljust(s.full, b"\t")) for s in S}; bad = [[] for _ in programs]
    with multiprocessing.get_context("fork").Pool(JOBS) as pool:
        for si, lo, want, b in pool.imap_unordered(work, jobs):
            a = ans[S[si].name]
            if a[lo:lo + len(want)] != want: a[lo:lo + len(want)] = want; fresh = True
            for k, x in enumerate(b): bad[k] += [(si, i, g) for i, g in x]
    if fresh: g = f.with_suffix(f".{os.getpid()}"); g.write_bytes(pickle.dumps({k: bytes(v) for k, v in ans.items()})); os.replace(g, f)
    return S, ans, bad
def main(a):
    full = "--full" in a; show = 1
    if "--show" in a: i = a.index("--show"); show = int(a[i + 1]); a = a[:i] + a[i + 2:]
    a = [x for x in a if x != "--full"]
    if len(a) < 2: sys.exit(__doc__)
    cfg = gen.load_config(a[0]); ref = gen.reference(cfg); aw, rf = price.contexts(cfg); goal = price.target(cfg)
    price.wrong(cfg, ref); cap = engine.score(ref, rf)
    ps = []; rc = 0
    for f in a[1:]:
        try: ps.append((f, engine.Program(f)))
        except Exception as e: print(f"{f}: {type(e).__name__} {e}"); rc = 1
    if not ps: return 1
    t0 = time.time(); S, ans, bad = compare(cfg, ref, [p for _, p in ps], full); n = sum(s.full if full else s.quick for s in S); yes = sum(ans[s.name][:s.full if full else s.quick].count(1) for s in S)
    if yes < n / 50: print(f"warning: the reference allows only {yes} of {n} transactions, so the config may not describe it well")
    for (f, p), b in zip(ps, bad):
        r, q = engine.score(p, aw), engine.score(p, rf); real = [x for x in b if S[x[0]].case(x[1]).legal]; fails = [x for x in real if x[2] != 2]
        verdict = "EXACT" if not b else "NOT EXACT" if fails else "EXACT EXCEPT FOR BUDGET: right answer, but too dear to run on some transactions" if real else "EXACT on everything the chain can produce"
        head = f"award {r['award']}{price.against(r['award'], goal)} {r['bytes']}B {r['bits']} bits ({r['spare']} spare) steps {r['steps']:.0f} exec {r['award'] - 44 * r['bytes']}" if r else f"FAILS a priced award, {p.size}B {p.bits} bits"
        if q and q["award"] > cap["award"]: head += f" | REFUND TOO DEAR ({q['award']}, the reference takes {cap['award']})"; rc = 1
        print(f"{f}: {head} | {verdict} | {'full' if full else 'quick'} {len(b)} diffs of {n} ({yes} allowed) [{time.time() - t0:.0f}s]", flush=True)
        if not r: rc = 1
        if not b: continue
        rc = 1; kinds = {}
        for si, i, g in b: kinds.setdefault(g, []).append((si, i))
        for w, title in ((1, "UNSAFE: allows what the reference refuses"), (0, "refuses what the reference allows"), (3, "runs for more than 60,000 steps and was stopped, so it was not tested on every transaction"), (2, "would allow it as the reference does, but needs more than the chain's execution budget")):
            l = kinds.get(w)
            if not l: continue
            by = {}
            for si, _ in l: by[S[si].name] = by.get(S[si].name, 0) + 1
            print(f"   {len(l)} x {title}   [{', '.join(f'{k} {v}' for k, v in sorted(by.items(), key=lambda x: -x[1]))}]")
            ts = [S[si].case(i) for si, i in l[:: max(1, len(l) // 300)]]; ts.sort(key=lambda t: (not t.legal, len(t.locks), len(t.others) + len(t.outs) + len(t.mint) + len(t.look) + len(t.certs) + len(t.wd)))
            for t in ts[:show]: print(describe(t))
    if full is False and not rc: print("quick test only: run again with --full before relying on it")
    return rc
if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
