"""costs.py: what each search helper costs, by running it on the two scored transactions. Prints one line a form for `synth`:
name def_bits def_run(1e-4 lovelace) args hit | finder(info) finder(out) hit(ins) hit(outs) never(t2) ; run costs are averages over the two transactions"""
import json, sys
from pathlib import Path
R = Path(__file__).resolve().parents[4]; sys.path[:0] = [str(R/"lab")]
import uplc
exec(open(R/"candidates/c3/x-398a15/count-synth/cbor.py").read())
rows = [r for r in json.load(open(R/"lab/c3/work/counter.json"))["rows"] if r["scored"]]
CTX = [uncbor(bytes.fromhex(c)) for r in rows for c in r["runs"]]
STEP = 6.9236
def run(src):
    t = uplc.parse(src); out = []
    for c in CTX: _, m, cpu, s = uplc.evaluate(t, c); out.append(m*.0577 + cpu*.0000721)
    return sum(out)/len(out)
J1 = r"(\ k x (case [#unConstrData x] (\ _ f (case f k))))"
JB = uplc.bits(uplc.parse(J1), 0)
# source, argument order (R record, _ junk, K, L), what a hit hands over (V0 Vr | V, r | r0 rr, t)
FORMS = {}
def form(junk, hit, nil="k"):
    """one search helper: does it skip an argument after the record, what a hit hands over (top first), what an empty list gives"""
    raw = "r" in hit and hit[-2:] == ["r", "t"] or hit[-2:] == ["r0", "rr"]
    # hit = the parts above the list's rest. V parts: V or V0 Vr; r parts: r or r0 rr. The last case (outermost) is lowest on the stack
    hv = [h for h in hit if h[0] == "V"]; hr = [h for h in hit if h[0] == "r"]; vfirst = hit[0][0] == "V"
    under = hr == ["r"] and vfirst          # r never named: it waits under everything
    parts = [hv, hr] if vfirst else [hr, hv]; name = {"V": "V", "r": "r"}; body = "k"
    if under: parts = [hv]
    for p in parts:                          # innermost first: it's on top
        n = name[p[0][0]]; body = f"(case {n} {body})" if len(p) == 2 else f"[{body} {n}]"
    miss, bind = (r"(\ _ [z z])", r"\ a") if under else ("[z z]", r"\ a r")
    w = rf"[J (\ key V {'_ ' if junk else ''}k [(\ z [z z]) (\ z l (case l [J ({bind} (case [#equalsData a key] {miss} {body}))] {nil}))])]"
    return w, "R_KL" if junk else "RKL", " ".join(hit + ["t"]), nil
def formx(junk, order):
    """the record's second list opened as well: its first field v has a name, in the hit and at the end"""
    if order == "vr": miss, bind, body = r"(\ _ [z z])", r"\ a", "[k v]"
    elif order == "rv": miss, bind, body = "[z z]", r"\ a r", "[k r v]"
    elif order == "vo": miss, bind, body = "[z z]", r"\ a r", "(case r [k v])"
    else: miss, bind, body = "[z z]", r"\ a r", "[(case r k) v]"
    hit = {"vr": "V0 r t", "rv": "r V0 t", "vo": "V0 r0 rr t", "ov": "r0 rr V0 t"}[order]
    return rf"[J (\ key V {'_ ' if junk else ''}(case V (\ v _ k [(\ z [z z]) (\ z l (case l [J ({bind} (case [#equalsData a key] {miss} {body}))] k))])))]", ("R_KL" if junk else "RKL") + "x", hit, "k"
for j in (0, 1):
    for hv in (["V0", "Vr"], ["V"]):
        for hr in (["r"], ["r0", "rr"]):
            for order in (hv + hr, hr + hv): FORMS[("w_" if j else "w") + "".join({"V0": "v", "Vr": "", "V": "V", "r": "r", "r0": "o", "rr": ""}[x] for x in order)] = form(j, order, "k")
    for order in ("vr", "rv", "vo", "ov"): FORMS[("x_" if j else "x") + order] = formx(j, order)
for j in (0, 1):
    a, jk = ("R_KL" if j else "RKL"), ("_ " if j else "")
    FORMS["y_r" if j else "yr"] = (rf"[J (\ key V {jk}k [(\ z [z z]) (\ z l (case l [J (\ a (case [#equalsData a key] (\ _ [z z]) k))] k))])]", a, "r t", "k")
    FORMS["y_o" if j else "yo"] = (rf"[J (\ key V {jk}k [(\ z [z z]) (\ z l (case l [J (\ a r (case [#equalsData a key] [z z] (case r k)))] k))])]", a, "r0 rr t", "k")
    FORMS["yx_r" if j else "yxr"] = (rf"[J (\ key V {jk}(case V (\ v _ k [(\ z [z z]) (\ z l (case l [J (\ a (case [#equalsData a key] (\ _ [z z]) k))] k))])))]", a + "x", "r t", "k")
def wbits(w): return uplc.bits(uplc.conv(uplc.read(uplc.tokens(w)), ["J"]), 0)
def measure(name):
    w, args, hit, nil = FORMS[name]
    pre = lambda body, W="W": rf"[(\ J [(\ W [J [J (\ ins T q {body})]]) {w}]) {J1}]"
    A = lambda *x: "[" + " ".join(x) + "]"
    pre0 = lambda body: rf"[(\ J [(\ W {body}) {w}]) {J1}]"
    unit = run(pre("unit"))
    s = STEP; res = []
    info = "[#headList [#tailList q]]"; ninfo = run(pre(info)) - unit + s          # cost of the term itself
    def fin(rec): return A("W", rec, *(["unit"] if "_" in args else []))
    extra = lambda: s*(1 + 1) + (2*s if "_" in args else 0)                       # app + var W, junk's app + const
    fi = run(pre(fin(info))) - unit + s - ninfo - extra()
    n = len(hit.split()); K = "(\\ " + " ".join(f"h{i}" for i in range(n)) + " %s)"
    insl = "[#unListData ins]"; nins = run(pre(insl)) - unit + s
    full = lambda body: A(fin(info), K % body, insl)
    h1 = run(pre(full("unit"))) - unit + s - ninfo - extra() - fi - nins - 2*s - s - (n-1)*s - s   # 2 apps, lam K, its other lams, unit
    hs = hit.split(); out = f"[#headList h{hs.index('r')}]" if "r" in hs else f"h{hs.index('r0')}"
    nout = run(pre(full(out))) - run(pre(full("unit"))) + s
    fo = run(pre(full(fin(out)))) - run(pre(full("unit"))) + s - nout - extra()
    outs = "[#unListData (case T (\\ _ #headList))]"; nouts = run(pre(outs)) - unit + s
    base2 = run(pre(full(rf"[(\ G unit) {fin(out)}]")))
    K2 = lambda b: "(\\ " + " ".join(f"g{i}" for i in range(n)) + f" {b})"
    r2 = run(pre(full(rf"[(\ G {A('G', K2('unit'), outs)}) {fin(out)}]")))
    h2 = r2 - base2 + s - 2*s - s - nouts - s - (n-1)*s - s
    r3 = run(pre(full(rf"[(\ G {A('G', K2(f'[G unit g{n-1}]'), outs)}) {fin(out)}]")))
    nv = r3 - r2 + s - 2*s - s - s - s
    J = run(pre("[J (\\ a b unit) " + info + "]")) - unit + s - ninfo - 2*s - s - s - s - s   # 2 apps, var J, lam, lam, unit
    whole = run(pre0("(\\ c unit)"))- 2*s
    return JB, wbits(w), whole, args, hit, J, fi, fo, h1, h2, nv, w
if __name__ == "__main__":
    for f in FORMS: print(f, *measure(f), sep=" | ")
