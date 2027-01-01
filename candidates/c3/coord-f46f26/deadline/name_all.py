"""name_all.py: name.py's naming on the live and near programs of the other contracts. Prices only."""
import sys, json, glob; from pathlib import Path
R = Path(__file__).resolve().parents[4]; sys.path[:0] = [str(R/"candidates/c3/coord-f46f26/deadline")]
import name, uplc, engine
for c in ("secret", "owner", "time-lock", "two-of-three", "shop", "swap", "counter"):
    d = json.loads((R/f"lab/c3/work/{c}.json").read_text()); unc = getattr(engine, "uncbor", None) or name.cases.uncbor
    name.SC = [[unc(bytes.fromhex(x)) for x in r["runs"]] for r in d["rows"] if r["scored"]]; A = []
    for f in glob.glob(str(R/f"candidates/c3/{c}/best-*.src")) + glob.glob(str(R/f"candidates/c3/{c}/batch-gap/*.src")):
        A += name.one((" ".join("".join(l for l in open(f) if l[0] not in "#;").split()), Path(f).stem))
    full = lambda p: 44 * (-(-(p[1] + 1) // 8) + 2) + p[0]; A.sort(key=lambda a: full(a[0])); print(c, "| as it is:", [(round(full(a[0]), 2), a[0][1], a[1]) for a in A if a[2] == "as it is"][:1], "| named:", [(round(full(a[0]), 2), a[0][1], a[2], a[1]) for a in A if a[2] != "as it is"][:3])
