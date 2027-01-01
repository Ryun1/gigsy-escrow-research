"""What one wrong element costs in each contract's own loop: the same search with 0, 1, 2 wrong elements in front."""
import sys; sys.path.insert(0, "/Users/xxxx/auto-research/gigsy-escrow-research/lab")
import uplc as u
B = lambda c, n=28: ("B", bytes([c]) * n); C = lambda t, *f: ("C", (t, list(f))); L = lambda *x: ("L", list(x)); I = lambda n: ("I", n)
ref = lambda n: C(0, B(n, 32), I(0)); adr = lambda n: C(0, C(0, B(n)), C(1)); val = ("M", [(("B", b""), ("M", [(("B", b""), I(10**8))]))])
out = lambda n: C(0, adr(n), val, C(0), C(1)); inp = lambda n: C(0, ref(n), out(n))
O = "(\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))"
loops = {
 "two-of-three (keys, one signer)": ("(\\ d (case [#unConstrData d] (\\ _ f (case f (\\ a r [(case [#unListData [#headList r]] [(\\ s [s s]) (\\ s k ks y (case [#equalsData y k] [(case ks [s s] error) y] (\\ m m)))]) a unit])))))",
   lambda n: C(0, B(9), L(*[B(i) for i in range(n)], B(9)))),
 "escrow, whole element (signers)": ("(\\ d (case [#unConstrData d] (\\ _ f (case f (\\ a r [(\\ t (case [#unListData [#headList r]] [(\\ p [p p]) (\\ s h t_ (case [t h] (case t_ [s s]) #headList))])) [#equalsData a]])))))",
   lambda n: C(0, B(9), L(*[B(i) for i in range(n)], B(9)))),
 "escrow, whole output": ("(\\ d (case [#unConstrData d] (\\ _ f (case f (\\ a r [(\\ t (case [#unListData [#headList r]] [(\\ p [p p]) (\\ s h t_ (case [t h] (case t_ [s s]) #headList))])) [#equalsData a]])))))",
   lambda n: C(0, out(9), L(*[out(i) for i in range(n)], out(9)))),
 "counter, first field (inputs)": ("[(\\ J (\\ d (case [#unConstrData d] (\\ _ f (case f (\\ key r [(\\ z [z z]) (\\ z l (case l [J (\\ a (case [#equalsData key a] (\\ _ [z z]) (\\ _ _ unit)))])) [#unListData [#headList r]]])))))) (\\ k x (case [#unConstrData x] (\\ _ f (case f k))))]",
   lambda n: C(0, ref(9), L(*[inp(i) for i in range(n)], inp(9)))),
}
for name, (src, mk) in loops.items():
    r = []
    for n in range(3):
        v, m, c, s = u.evaluate(u.parse(src), mk(n)); r.append((m * .0577 + c * .0000721, s))
    d = r[2][0] - r[1][0]; print(f"{name}: {d:.1f} lovelace, {r[2][1]-r[1][1]} steps, = {d/5.5:.0f} bits a wrong element (first one {r[1][0]-r[0][0]:.1f})")
