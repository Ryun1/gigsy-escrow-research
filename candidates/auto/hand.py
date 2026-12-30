import sys; from core import *
def r(s,a,b,n=1):
    assert s.count(a)==n,(a,s.count(a)); return s.replace(a,b)
S=[None]
def sc(name,s,save=True):
    global S
    t=named(uplc.parse(s)); b=bitsof(t); 
    rt=runtime(comp(t))
    if rt is None: print(name,'FAILS award',b); return
    if S[0] is None: S[0]=suite(3000,5)
    d=sum(allowed(comp(t),a)!=w for a,w in S[0])
    print(f"{name}: {b} bits rt {rt:.1f} smooth {5.5*b+rt:.1f} award {award(b,rt):.1f} diffs {d}")
    if save: (Path(__file__).parent/f"{name}.src").write_text(s)
