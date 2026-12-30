"""Runs candidates on the judge's Scalus (candidates/r2-internals/vm.mjs) over the priced awards and token locks; compares result and budget with my lab copy."""
import subprocess, sys
from resweep import *
import ctx, cbor_min
def enc(d):
    k, v = d
    return cbor_min.h(len(v), 5)+b"".join(enc(a)+enc(b) for a, b in v) if k == "M" else b"\x9f"+b"".join(map(enc, v))+b"\xff" if k == "L" and v else b"\x80" if k == "L" else bytes([0xd8, 121+v[0]])+enc(("L", v[1])) if k == "C" else cbor_min.enc(d)
from ctx import *
own = ref(5); A = 100*ADA; P = b"\xab"*28
tok = [context([(own, out("contract", A, datum(), t)), (ref(9), out("poster", A))], [out("builder", a, None, o)], ["poster"], AWARD("builder"), own, datum()) for t in (None, [(P, b"t", 5)], [(P, b"t", 5), (b"\xcd"*28, b"u", 9)]) for o in (None, [(P, b"t", 4)]) for a in (A-1, A)]
C_ = ctx.AWARDS + ctx.REFUNDS + tok
for p in sys.argv[1:]:
    t = cost.load(p); hx = uplc.encode(t); o = subprocess.run(["node", str(R/"candidates/r2-internals/vm.mjs")], input="".join(f"{i} {hx} {enc(c).hex()}\n" for i, c in enumerate(C_)), capture_output=True, text=True)
    import json; rows = [json.loads(l) for l in o.stdout.splitlines()]; same = ok = bud = 0
    if len(rows) != len(C_): print(o.stderr[-400:]); continue
    for c, r_ in zip(C_, rows):
        try: v, m, x, _ = uplc.evaluate(t, c); g = v == ("unit", ())
        except uplc.Fail: g = False
        same += g == r_[1]; ok += bool(r_[1]); bud += (not g) or (m, x) == (r_[2], r_[3])
        if g and (m, x) != (r_[2], r_[3]) and bud < 3: print("budget", m, x, r_[2:4])
    print(f"{Path(p).name}: judge VM agrees on {same}/{len(C_)} results ({ok} allowed), budget equal on {bud}/{len(C_)}; bytes {len(hx)//2}")
