"""costs.py: what the given helpers cost to run on the two scored transactions, in 1e-4 lovelace, a path each. Prints `name bits awardrun refundrun` lines for the engine (costs.txt).
O: the opener's body. SC, SO, SI: the search over signers, outputs, inputs, beyond the nodes of the call itself (app, var W, app, builtin; the input test's own nodes are inside SI)."""
import json, sys
from pathlib import Path
R = Path(__file__).resolve().parents[4]; sys.path[:0] = [str(R/"lab"), str(R/"lab/r2"), str(R/"lab/c3")]
import uplc
exec(open(R/"candidates/c3/x-398a15/count-synth/cbor.py").read())
CTX = [uncbor(bytes.fromhex(c)) for r in json.load(open(R/"lab/c3/work/escrow.json"))["rows"] if r["scored"] for c in r["runs"]]
s = STEP = 100*.0577 + 16000*.0000721
def go(src, which):
    _, m, c, _ = uplc.evaluate(uplc.parse(src), CTX[which]); return m*.0577 + c*.0000721
def defs(named):
    h = "H" if named else "#headList"
    return ("H #headList " if named else "") + rf"W (\ test raw (case [#unListData raw] [(\ p [p p]) (\ s h t (case [test h] (case t [s s]) {h}))])) O (\ k x (case [#unConstrData x] (\ _ fs (case fs k))))"
PRE = r"[O [O (\ ins tx cr (case cr (\ red more (case more [O (\ own opt _ (case opt [O [O (\ C dl nil _ %s)]]))]))))] ctx]"
def cost(body, named, i):
    """run cost of an unused term, worked out where the datum has just been opened: an argument no one reads"""
    f = lambda b: go(f"(\\ ctx (let ({defs(named)}) {PRE % b}))", i)
    return f(rf"[(\ _ unit) {body}]") - f("unit") - 2*s
if __name__ == "__main__":
    for named in (0, 1):
        row = {}
        for i in (0, 1):
            row.setdefault("O", []).append(cost(r"[O (\ _ _ unit) ctx]", named, i) - 7*s)     # app app O lam lam unit ctx
            a = cost(r"(case [#dropList 7 tx] [W [#equalsData C]])", named, i); b = cost(r"(case [#dropList 7 tx] (\ a b unit))", named, i)
            row.setdefault("SC", []).append(a - b + 3*s - 5*s)                               # app W app equalsData C against lam lam unit
            si = r"[W [O (\ r res (case [#equalsData r own] false (constr 1 res)))] ins]"
            row.setdefault("SI", []).append(cost(si, named, i) - 3*s)                         # app, ins and own apart; all the rest inside
            if i == 0:
                P = r"[#constrData 0 [#mkCons (case [#unConstrData red] (\ _ #headList)) [#mkCons [O (\ _ #headList) %s] [#mkCons [#constrData 0 nil] [#mkCons [#constrData 1 nil] nil]]]]]" % si
                outs, nx = r"(case tx (\ _ #headList))", "[#dropList 7 tx]"
                row["SO"] = [cost(f"[W [#equalsData {P}] {outs} {nx}]", named, i) - sum(cost(x, named, i) for x in (P, outs, nx)) - 6*s]   # app app app W app equalsData
            else: row["SO"].append(0)
        d = f"(let ({defs(named)}) unit)"; whole = [go(rf"(\ ctx {d})", i) - 2*s for i in (0, 1)]
        # the program is applied to the context: engine's scored run counts that application as uplc.evaluate does, so nothing is added here
        t = lambda x: uplc.bits(uplc.conv(uplc.read(uplc.tokens(x)), ["W", "O", "own"]), 0)
        print(f"named{named} DEFS", uplc.bits(uplc.parse(d), 0) - 10, *(round(x*1e4) for x in whole))
        print(f"named{named} SI", uplc.bits(uplc.conv(uplc.read(uplc.tokens(r"[W [O (\ r res (case [#equalsData r own] false (constr 1 res)))]]")), ["W", "O", "own"]), 0) - 12, *(round(x*1e4) for x in row["SI"]))
        for k in ("O", "SC", "SO"): print(f"named{named} {k}", 0, *(round(x*1e4) for x in row[k]))
    for n in "headList tailList nullList unConstrData unListData unMapData unIData sndPair constrData mkCons chooseList".split():
        c, m = uplc.FLAT[n]; print("bi", n, round((m*.0577 + c*.0000721)*1e4))
    dl = lambda k: round((4*.0577 + (116711 + 1957*k)*.0000721)*1e4)
    print("bi dropList0", dl(0), "each", dl(1) - dl(0)); print("step", round(s*1e4, 2))
    B = lambda x: uplc.bits(uplc.parse(x), 0)
    print("bits nil", B("nil"), "unit", B("unit"), "0", B("0"), "error", B("error"), "const at 0..7", [uplc.bits(uplc.parse("(data 82d87980d87a80)"), i) - i for i in range(8)])
