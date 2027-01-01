"""facts.py NAME..: how often each ledger fact, and each judge-only habit, holds in the judge's own transactions (lab/c3/work/NAME.json)."""
import json, sys
from pathlib import Path
R = Path(__file__).resolve().parents[4]; sys.path[:0] = [str(R / "lab/r2"), str(R / "lab")]
from engine import uncbor
from collections import Counter
ok, bad = Counter(), Counter(); first = {}
def t(name, v, name_of=""):
    (ok if v else bad)[name] += 1
    if not v: first.setdefault(name, name_of)
def val(v, ada, tag):
    ks = [c.v for c, _ in v.v]
    t(f"{tag}: policies strictly ascending", all(a < b for a, b in zip(ks, ks[1:])))
    t(f"{tag}: ADA first" if ada else f"{tag}: no ADA", (ks[:1] == [b""]) if ada else b"" not in ks)
    for c, m in v.v:
        ns = [n.v for n, _ in m.v]; t(f"{tag}: names strictly ascending, not empty", bool(ns) and all(a < b for a, b in zip(ns, ns[1:])))
        t(f"{tag}: no zero amounts", all(q.v != 0 for _, q in m.v)); t(f"{tag}: amounts above 0", all(q.v > 0 for _, q in m.v))
        t("HABIT one name a policy", len(ns) == 1); t("HABIT every token is called 'token'", c.v == b"" or ns == [b"token"])
def out(o, tag):
    a, v, d, s = o.v[1]; t("output has 4 fields, tag 0", o.v[0] == 0 and len(o.v[1]) == 4); val(v, True, tag); t("address: 2 fields, tag 0", a.v[0] == 0 and len(a.v[1]) == 2)
    t("credential hash is 28 bytes", len(a.v[1][0].v[1][0].v) == 28); t("datum is [] / [32 byte hash] / [data] by tag 0 / 1 / 2", [len(d.v[1])] == [[0, 1, 1][d.v[0]]] and (d.v[0] != 1 or d.v[1][0].k == "B"))
    t(f"HABIT {tag} never has a reference script", s.v[0] == 1); t("HABIT no pointer addresses", a.v[1][1].v[0] == 1 or a.v[1][1].v[1][0].v[0] == 0)
for n in sys.argv[1:]:
    for r in json.loads((R / f"lab/c3/work/{n}.json").read_text())["rows"]:
        for c in r["runs"]:
            tx, red, info = uncbor(bytes.fromhex(c)).v[1]; f = tx.v[1]; ins = f[0].v; ref = lambda i: (i.v[1][0].v[1][0].v, i.v[1][0].v[1][1].v)
            t("tx: tag 0, 16 fields", tx.v[0] == 0 and len(f) == 16); rs = [ref(i) for i in ins]; t("inputs strictly ascending by reference", all(a < b for a, b in zip(rs, rs[1:])))
            sg = [s.v for s in f[8].v]; t("signers strictly ascending", all(a < b for a, b in zip(sg, sg[1:])))
            t("the redeemers map holds our purpose with our redeemer", any(p.key == (info if info.v[0] != 1 else type(info)("C", (1, info.v[1][:1]))).key and q.key == red.key for p, q in f[9].v))
            t("reference inputs aren't spent", not {ref(i) for i in f[1].v} & set(rs))
            lo, hi = f[7].v[1]; t("lower bound: closed; none is tag 0, a time is tag 1", lo.v[1][1].v[0] == 1 and lo.v[1][0].v[0] in (0, 1)); t("upper bound: open when it's a time, closed when it isn't", (hi.v[1][1].v[0], hi.v[1][0].v[0]) in ((0, 1), (1, 2)))
            val(f[4], False, "mint")
            for i in ins: out(i.v[1][1], "input")
            for i in f[1].v: out(i.v[1][1], "looked at")
            for o in f[2].v: out(o, "output")
            t("HABIT no certificates, votes, proposals, treasury or donation", not f[5].v and not f[12].v and not f[13].v and f[14].v[0] == f[15].v[0] == 1)
            t("HABIT inputs all come from different transactions", len({a for a, _ in rs}) == len(rs)); t("HABIT withdrawals are of 0", all(q.v == 0 for _, q in f[6].v))
            if info.v[0] == 1:
                own = [i for i in ins if i.v[1][0].key == info.v[1][0].key]; t("our own input is there, once", len(own) == 1); o = own[0].v[1][1].v[1]; opt = info.v[1][1]
                t("TRAP our input's datum is inline and is the datum we're given", o[2].v[0] == 2 and opt.v[0] == 0 and o[2].v[1][0].key == opt.v[1][0].key); t("our input's address is a script's", o[0].v[1][0].v[0] == 1)
                if opt.v[0] == 0 and len(f[9].v) == 1:
                    scr = [i for i in ins if i.v[1][1].v[1][0].v[1][0].v[0] == 1]
                    t("TRAP with one redeemer, ours is the only input at a script address", len(scr) == 1); t("TRAP with one redeemer, ours is the first input at a script address", scr[0] is own[0])
                    t("TRAP with one redeemer, ours is the only script input with an inline datum", sum(i.v[1][1].v[1][2].v[0] == 2 for i in scr) <= 1)
                    t("TRAP with one redeemer, no other script's in the transaction (mint)", not f[4].v)
            t("info's shape: mint 1, spend 2, withdraw 1", len(info.v[1]) == {0: 1, 1: 2, 2: 1}[info.v[0]])
for k in sorted(set(ok) | set(bad)): print(f"{'always' if not bad[k] else 'BROKEN'}  {ok[k]:7d} / {ok[k] + bad[k]:7d}  {k}")
