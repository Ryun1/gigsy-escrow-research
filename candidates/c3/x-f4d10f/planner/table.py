"""table.py: the model's price of every move (bits, steps, builtin run, lovelace), and the least price of each template for each single helper."""
import os; from fast import *
def row(n, b, s, r): print(f"| {n} | {b} | {s} | {r:.1f} | {b * 5.5 + s * STEP + r:.0f} |")
def moves():
    print("| Move (the value it starts from not counted) | Bits | Steps | Builtins | Lovelace, once |\n|---|---|---|---|---|")
    row("mention of a name", 12, 1, 0); row("`[#unConstrData x]`", 15, 2, RUN['U']); row("`[#headList x]`, `[#tailList x]`", 19, 3, RUN['hd']); row("`(case x (\\ _ #headList))`: second element, or first field of a pair", 25, 4, RUN['hd'])
    row("`[#dropList 7 x]`", 41, 5, DROP(7)); row("`(case pair (\\ _ [#dropList 7]))`", 47, 6, DROP(7)); row("`(case pair #dropList)`: by the tag", 21, 3, DROP(1)); row("`[#dropList TAG x]`, the tag already named", 35, 5, DROP(1))
    row("`[#sndPair pair]`", 23, 4, RUN['snd']); row("`(case pair (\\ _ y y))`", 26, 4, 0); row("`(case x (\\ a b ..))`: names both", 14, 3, 0); row("name a value, `[(\\ v ..) x]`", 8, 2, 0)
    for n in FN: row(f"name `{TXT[n]}`: once", 8 + FN[n][0], 2 + FN[n][1], 0)
    for h in ["RHU", "HU", "UG", "RHUG", "UR", "RH"]:
        b, s, r, t = helper_body(h, {}); row(f"helper `(\\ x {t})`: once", 12 + b, 3, 0); row(f"its call `[g x]`", 16, 2 + s, r)
    row("opener `(\\ k x (case [#unConstrData x] (\\ _ y (case y k))))`: once", 87, 3, 0); row("its call `[open (\\ a b ..) x]`, a and b named", 28, 15, RUN['U']); row("the same, on a loop's element or the context itself, eta-reduced", 8, 12, RUN['U'])
    row("opener by tag `(\\ k x (case (case [#unConstrData x] #dropList) k))`: once", 82, 3, 0); row("its call, a and b named", 28, 14, RUN['U'] + DROP(1)); row("an opener inside an opener, `[open [open K]]`, extra", 20, 13, RUN['U'])
    row("a waiting tail taken by `[#dropList 6]` at the end, instead of being named (extra)", 21 - 12 + 12, 2, DROP(6)); row("a waiting tail taken by `#headList` at the end (extra)", 11, 1, RUN['hd'])
if __name__ == "__main__":
    if len(sys.argv) < 2: moves(); sys.exit()
    one = [((), (), ()), ((), ('hd',), ()), ((), ('U',), ()), ((), ('drop',), ()), ((), ('tl',), ()), *[((h,), (), ()) for h in CH], ((), (), ('open',)), ((), (), ('openG',))]
    for key in sys.argv[1:]:
        c = contract(key); l = []
        for h, nm, o in one:
            sv = Fast(c.sc, c.seg, helpers=h, named=nm, opens=o); t, bs = sv.go(); x = sv.write(sv.lay(bs), c.tree); s = meas.score(c.name, x)
            if s: l.append((s['award'], s['bits'], round(s['steps']), "+".join([*h, *nm, *o]) or "none"))
        print(key, *[f"{n} {a} ({b}b {s}s);" for a, b, s, n in sorted(l)[:9]])
