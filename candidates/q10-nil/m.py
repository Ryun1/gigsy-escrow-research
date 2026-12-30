"""m.py: shared measuring helper: exact bits, award cost, quick differential suite."""
import sys; sys.path.insert(0,'candidates/auto')
from core import *
S=suite(500,5)+suite(300,77)
def m(name,src,verbose=True,save=True):
    t=named(uplc.parse(src)); f=comp(t); rt=runtime(f); b=bitsof(t)
    if rt is None:
        bad=[i for i,c in enumerate(AW) if run(f,c) is None]; print(f"{name}: FAILS priced awards {bad} bits {b}"); return None
    d=[i for i,(c,w) in enumerate(S) if allowed(f,c)!=w]; loose=sum(1 for i in d if not S[i][1])
    a=award(b,rt)
    if verbose: print(f"{name}: award {a:.0f} bits {b} rt {rt:.0f} smooth {5.5*b+rt:.0f} diffs {len(d)} (too loose {loose})")
    if save: Path(f"candidates/q10-nil/{name}.src").write_text(src+"\n")
    return a,b,rt,len(d)
