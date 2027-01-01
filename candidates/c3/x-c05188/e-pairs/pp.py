import sys; from gen import *
def split(s): return [round(P.price(s, [c])[1], 1) for c in ctx]
def show(k, s, save=True):
    if save: (H / f"{k}.src").write_text(s + "\n")
    p = P.price(s, ctx); print(f"{k:14} {p and (p[0], round(p[1],1), round(p[2],2))} {split(s) if p else ''}")
if __name__ == "__main__":
    B = H.parent
    for f in ["../escrow/best-10174.src", "e-sign/pick.src", "e-relax/fc4.src", "e-cuts/UNSAFE-no-poster.src"]: show(f, (B / f).read_text(), False)
    for k, s in out.items(): show(k, s, False)
