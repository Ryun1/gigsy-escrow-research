"""kit.py VARIANT FILE.. [--full]: run lab/r2's kit against a reference compiled by mkref.py, with its config and cache kept here so lab/ is not touched. Not for tagged payouts (C)."""
import sys; from pathlib import Path
H = Path(__file__).resolve().parent; R = H.parents[1]; sys.path.insert(0, str(R / "lab/r2")); import check
v = sys.argv[1]; c = H / f"kit/{v}.py"; s = (R / "lab/r2/configs/round1.py").read_text()
s = s.replace('REFERENCE = "refs/round1.json"', f'REFERENCE = "{H.parent}/r2fix-{v[0].lower()}/ref-{v}.hex"').replace('RECORD = TARGET = "probe"', "RECORD = TARGET = None"); assert v in s
if not c.exists() or c.read_text() != s: c.write_text(s)
old = check.cache_file; check.cache_file = lambda cfg: H / "kit/cache" / old(cfg).name
if __name__ == "__main__": sys.exit(check.main([str(c), *sys.argv[2:]]))
