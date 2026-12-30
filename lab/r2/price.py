#!/usr/bin/env python3
"""price.py CONFIG FILE..: what each program costs, as the challenge prices it: 44 a byte + 0.0577 a mem + 0.0000721 a cpu, averaged over the
config's priced awards. Files are .src (lab/uplc.py's notation), .hex or plutus.json."""
import json, os, subprocess, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import engine, gen
def target(cfg):
    """(record, target) from the config, or from bin/probe-target, asked at most every ten minutes"""
    r, t = cfg.RECORD, cfg.TARGET
    if "probe" not in (r, t): return r, t
    f = gen.HERE / "cache/probe.json"
    try:
        f.parent.mkdir(exist_ok=True)
        if not f.exists() or time.time() - f.stat().st_mtime > 600:
            o = subprocess.run([str(engine.ROOT / "bin/probe-target")], capture_output=True, text=True, timeout=20, check=True).stdout.split("\n")
            g = f.with_suffix(f".{os.getpid()}"); g.write_text(json.dumps([json.loads(o[0])["record"], int(o[1])])); os.replace(g, f)
        a = json.loads(f.read_text())
    except (OSError, subprocess.SubprocessError, ValueError, KeyError, IndexError): a = [None, None]      # offline: no comparison
    return a[0] if r == "probe" else r, a[1] if t == "probe" else t
def contexts(cfg): return [[t.runs() for t in gen.priced_all(cfg, s)] for s in (cfg.PRICED, cfg.REFUNDS)]
def wrong(cfg, ref):
    """stops with the priced transactions that the reference refuses, if there are any"""
    l = [(n, i, t) for n in ("PRICED", "REFUNDS") for i, s in enumerate(getattr(cfg, n)) for t in [gen.priced(cfg, s)] if ref.answer(t.runs()) != 1]
    if l: sys.exit(f"the config is wrong: the reference refuses {', '.join(f'{n}[{i}]' for n, i, _ in l)}. The first one:\n{gen.describe(l[0][2])}")
def against(n, goal):
    r, t = goal; return (f" ({n - r:+d} vs record" + (f", target {t})" if t else ")")) if r else f" (target {t})" if t else ""
def main(a):
    if len(a) < 2: sys.exit(__doc__)
    cfg = gen.load_config(a[0]); aw, rf = contexts(cfg); goal = target(cfg); ref = gen.reference(cfg); wrong(cfg, ref); r0, r1 = engine.score(ref, aw), engine.score(ref, rf)
    print(f"reference: award {r0['award']}  {r0['bytes']} bytes  {r0['mem']} mem  {r0['cpu']} cpu  {r0['steps']:.1f} steps  refund {r1['award']}"); rc = 0
    for f in a[1:]:
        try: p = engine.Program(f); s = engine.score(p, aw); q = engine.score(p, rf)
        except Exception as e: print(f"{Path(f).name}: {type(e).__name__} {e}"); rc = 1; continue
        if not s: print(f"{Path(f).name}: FAILS a priced award  ({p.size} bytes, {p.bits} bits)"); rc = 1; continue
        print(f"{Path(f).name}: award {s['award']}{against(s['award'], goal)}  {s['bytes']} bytes ({s['bits']} bits, {s['spare']} spare)  {s['mem']} mem  {s['cpu']} cpu  {s['steps']:.1f} steps  refund "
              + ("REFUSED" if not q else f"{q['award']}" + (" TOO DEAR" if q["award"] > r1["award"] else "")))
    return rc
if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
