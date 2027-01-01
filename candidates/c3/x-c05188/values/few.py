"""run.py NAME FILE.src..   price on the judge's own machine (scalus, protocol 11) and wrong answers on the 6,000 dumped transactions; every builtin works.
Extra constant: (raw TAGS BITS): type tags with commas (13 = Value, 7,5,3 = list of unit), then the bits, 'e' for an empty bytestring with its filler.
run.py expr: see probe.py"""
import sys, json, subprocess
from pathlib import Path
H = Path(__file__).resolve().parent; R = H.parents[3]; sys.path.insert(0, str(H.parents[1] / "x-f4d10f/atlas"))
from tool import *
MOREAR = dict(mapData=1, mkPairData=2, mkNilPairData=1, chooseData=6, multiplyInteger=2, divideInteger=2, quotientInteger=2, remainderInteger=2, modInteger=2, appendByteString=2, consByteString=2, sliceByteString=3,
  lengthOfByteString=1, indexByteString=2, sha2_256=1, blake2b_256=1, blake2b_224=1, trace=2, mkNilData=1)
for k, v in MOREAR.items(): uplc.ARITY.setdefault(k, v)
old = uplc.conv
def conv(x, env):
    if isinstance(x, list) and x and x[0] == "raw": return ("con", "raw", (tuple(int(t) for t in x[1].split(",")), x[2]))
    return old(x, env)
uplc.conv = conv
TAG = tohex.TAG
def flat(t):
    o = []
    def put(n, w): o.extend(n >> i & 1 for i in range(w - 1, -1, -1))
    def nat(n):
        while True:
            put((128 if n > 127 else 0) | n & 127, 8); n >>= 7
            if not n: return
    def many(xs):
        for x in xs: put(1, 1); go(x)
        put(0, 1)
    def types(*ts):
        for x in ts: put(1, 1); put(x, 4)
        put(0, 1)
    def blob(b):
        k = 8 - len(o) % 8; put(1, k)
        for i in range(0, len(b), 255): c = b[i:i + 255]; put(len(c), 8); [put(x, 8) for x in c]
        put(0, 8)
    def go(t):
        k = t[0]; put(TAG[k], 4)
        if k == "var": nat(t[1] + 1)
        elif k in ("lam", "force", "delay"): go(t[1])
        elif k == "app": go(t[1]); go(t[2])
        elif k == "builtin": put(tohex.NUM[t[1]], 7)
        elif k == "constr": nat(t[1]); many(t[2])
        elif k == "case": go(t[1]); many(t[2])
        elif k == "con":
            ty, v = t[1], t[2]
            if ty == "raw":
                types(*v[0])
                for part in v[1].split("/"):   # 'e' an empty string, 'x..' a blob in hex, else bits
                    if part[:1] == "x": blob(bytes.fromhex(part[1:]))
                    else:
                        for ch in part: blob(b"") if ch == "e" else put(int(ch), 1)
            elif ty == "int": types(0); nat(2 * v if v >= 0 else -2 * v - 1)
            elif ty == "bytes": types(1); blob(v)
            elif ty == "unit": types(3)
            elif ty == "nil": types(7, 5, 8); put(0, 1)
            elif ty == "bool": types(4); put(int(v), 1)
            else: types(8); blob(bytes.fromhex(v) if isinstance(v, str) else v)
    for n in (1, 1, 0): nat(n)
    go(t); n = len(o); put(1, 8 - len(o) % 8)
    return bytes(int("".join(map(str, o[i:i + 8])), 2) for i in range(0, len(o), 8)), n
def build(src):
    src = "\n".join(l for l in src.splitlines() if not l.startswith("#")); b, n = flat(uplc.parse(src)); return wrap(b), n
def main(name, files):
    d = json.loads((R / f"lab/c3/work/{name}.json").read_text()); rows = [r for i, r in enumerate(d["rows"]) if r["scored"] or i % 20 == 0]; idx = [(i, c) for i, r in enumerate(rows) for c in r["runs"]]
    for f in files:
        h, n = build(Path(f).read_text()); (H / "tmp").mkdir(exist_ok=True)
        # one program, many contexts
        res = many(h, [c for _, c in idx]); ok = [True] * len(rows); run = [0.0] * len(rows)
        for (i, _), x in zip(idx, res): ok[i] &= x["ok"]; run[i] += price(x) if x["ok"] else 0
        wrong = [i for i, r in enumerate(rows) if ok[i] != r["want"]]; sc = [i for i, r in enumerate(rows) if r["scored"]]; size = len(h) // 2
        p = 44 * size + sum(run[i] for i in sc) / len(sc) if all(ok[i] for i in sc) else None
        print(f"{Path(f).name}: {p and round(p, 2)}  {n} bits  run {sum(run[i] for i in sc)/len(sc):.2f}  wrong {len(wrong)} of {len(rows)}" + (f"  opened wrongly {sum(ok[i] for i in wrong)}; {[r for r in {res[k]['why'] for k,(i,_) in enumerate(idx) if i in set(wrong[:50]) and not res[k]['ok']}][:2]}" if wrong else ""))
def many(h, args):
    r = subprocess.run(["node", "--no-warnings", str(H / "vm1.mjs")], input=json.dumps(dict(hex=h, args=args)), capture_output=True, text=True)
    if r.returncode: raise RuntimeError(r.stderr)
    return json.loads(r.stdout)
if __name__ == "__main__": main(sys.argv[1], sys.argv[2:])
