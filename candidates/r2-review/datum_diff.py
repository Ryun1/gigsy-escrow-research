"""Targeted cases, compact against readable, one award and one refund each. Run from the repo root."""
import sys; sys.path[:0]=['candidates/round2','lab']
from price import *
OWN=ref(5); T={n:cost.load(f'candidates/round2/{n}.hex') for n in ('hand4','ref')}
A=lambda c,st=None:C(0,c,st or C(1)); K=lambda b:C(0,h28(b)); S=lambda b:C(1,h28(b))
def ctx_(red=I(0),d=datum(),od='same',who=A(K(2)),pv=None,lo=None,sg=(1,),rm=None,odat=C(0),oscr=C(1),pr=None,outs=None,first=True,rd=()):
    v=value(100*ADA); me=(OWN,C(0,A(S(0x5c)),v,C(2,d) if od=='same' else od,C(1))); coin=(ref(9 if first else 1),out("poster",77*ADA))
    ins=[me,coin] if first else [coin,me]
    o=C(0,who,pv or v,odat,oscr); outs=[o] if outs is None else outs
    return C(0,C(0,L(*[C(0,a,b) for a,b in ins]),L(*rd),L(*outs),I(2*10**5),M(),L(),M(),rng(lo,None),L(*[h28(s) for s in sg]),M(*(rm or [(C(1,OWN),red)])),M(),B(b"\x09"*32),M(),L(),C(1),C(1)),red,pr or C(1,OWN,C(0,d)))
def r(t,c):
    try: x=uplc.evaluate(t,c); return 'ALLOW' if x[0]==('unit',()) else 'odd '+str(x[0])
    except uplc.Fail: return 'refuse'
def show(n,c):
    a,b=(r(T[k],c) for k in ('hand4','ref')); print(f"{'DIFF ' if a!=b else '     '}{n:58} compact {a:7} readable {b}")
D=dict(normal=datum(),constr1=C(1,h28(1),I(DEADLINE)),extra_field=C(0,h28(1),I(DEADLINE),I(0)),no_deadline=C(0,h28(1)),deadline_bytes=C(0,h28(1),h28(1)),deadline_negative=C(0,h28(1),I(-1)),swapped=C(0,I(DEADLINE),h28(1)),
  as_list=L(h28(1),I(DEADLINE)),creator_as_credential=C(0,K(1),I(DEADLINE)),empty=C(0),creator_int=C(0,I(1),I(DEADLINE)))
for n,d in D.items(): show(f"award  datum {n}",ctx_(d=d)); show(f"refund datum {n}",ctx_(I(999),d=d,lo=DEADLINE+1000,outs=[]))
show("award  no datum",ctx_(pr=C(1,OWN,C(1)))); show("refund no datum",ctx_(I(999),pr=C(1,OWN,C(1)),lo=DEADLINE+1))
for p in (-1,-2**70,1,2,2**40,2**70): show(f"award, position {p}, lock first",ctx_(I(p))); show(f"award, position {p}, lock second",ctx_(I(p),first=False)); show(f"  late refund, position {p}, lock second",ctx_(I(p),first=False,lo=DEADLINE+1,outs=[]))
for n,rd in dict(constr=C(0,I(0)),bytes=B(b""),list=L(I(0)),map=M()).items(): show("redeemer "+n,ctx_(rd))
PTR=C(0,C(1,I(1),I(2),I(3)))
for n,w in {"pointer stake part":A(K(2),PTR),"stake part is the poster's payment key":A(K(2),C(0,C(0,K(1)))),"poster key, pointer stake":A(K(1),PTR),"Script(poster key hash), the real Round 1 break":A(S(1)),"own script":A(S(0x5c)),"another script":A(S(0x77))}.items(): show("pays "+n,ctx_(who=w))
show("payout with inline datum and a reference script",ctx_(odat=C(2,datum()),oscr=C(0,h28(7))))
show("one lovelace over",ctx_(pv=value(100*ADA+1))); show("one lovelace under",ctx_(pv=value(100*ADA-1))); show("no outputs",ctx_(outs=[]))
show("signers: other first",ctx_(sg=(0,1))); show("signers: poster first, other second",ctx_(sg=(1,2))); show("signers: none",ctx_(sg=()))
for n,p in {"mint":C(0,h28(0x5c)),"withdraw":C(2,S(0x5c)),"certify delegate":C(3,I(0),C(2,S(0x5c),C(2,C(0)))),"certify hot key":C(3,I(0),C(9,S(0x5c),K(1))),"vote":C(4,C(1,S(0x5c))),"propose":C(5,I(0),C(0,I(1),S(0x5c),C(6)))}.items():
    show("run as "+n,ctx_(pr=p)); show("run as "+n+", late refund",ctx_(I(9),pr=p,lo=DEADLINE+1))
