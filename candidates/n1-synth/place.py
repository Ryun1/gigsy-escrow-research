"""Every place the `ada` let can go, for the tag-split self-award check and friends."""
import sys; from pathlib import Path
R=Path(__file__).resolve().parents[2]; sys.path[:0]=[str(R/'lab'),str(R/'candidates/auto')]
import cost, uplc
D=R/'candidates/n1-synth'
def rep(s,a,b): assert s.count(a)==1,(s.count(a),a); return s.replace(a,b)
def end(s,i):
    d=0
    for j in range(i,len(s)):
        d+=(s[j] in '([')-(s[j] in ')]')
        if d==0: return j+1
def strip(s): i=s.index("(let (ada [#lookupCoin $ $] )"); e=end(s,i); return s[:i]+s[i+len("(let (ada [#lookupCoin $ $] )"):e-1]+s[e:]
def wrap(s,mark):
    i=s.index(mark); e=end(s,i); return s[:i]+"(let (ada [#lookupCoin $ $]) "+s[i:e]+")"+s[e:]
MARKS=["(case (case [#unConstrData ctx]","(case rem","(case more","(case [#unConstrData red]","(case [#unConstrData tx]","(case [#dropList 7 ins]","(let (datum","(let (funded"]
def placements(s):
    b=strip(s)
    for m in MARKS:
        if b.count(m): yield m,wrap(b,m)
    # among the outer lets: split (let (f0 .. f1 .. find ..) into nested lets
    i=b.index("(let (f0"); 
    yield "before f0",wrap(b,"(let (f0")
    j=b.index("f1 (\\ x [#headList"); yield "before f1",rep(b,"f1 (\\ x [#headList","ada [#lookupCoin $ $] f1 (\\ x [#headList")
    yield "before find",rep(b,"find (\\ k v","ada [#lookupCoin $ $] find (\\ k v")
def show(name,s,keep={}):
    best=None
    for m,t in placements(s):
        r=cost.score(uplc.parse(t)); 
        if best is None or r['award']<best[0]: best=(r['award'],r['bits'],r['bytes'],m,t)
    p=D/f'{name}.src'; p.write_text(best[4]+"\n"); print(name,best[:4],'steps',round(r['steps']),'exec',r['award']-44*r['bytes']); return best
if __name__=='__main__':
    import runpy
    s=open(R/'candidates/lead-b/zero-best.src').read().strip()
    SIG="(case signers [find (\\ x x) [f0 datum] true])"
    A="[#equalsData [f0 (case (case tag"
    def tagsplit(s,b0="#headList",b1="#listData",swap=False):
        i=s.index(A); s=s[:i]+"[#equalsData (case [#unConstrData [f0 (case (case tag"+s[i+len(A):]
        return rep(s,"purpose))] [#constrData z [#mkCons "+SIG+" nil]]]",f"purpose))]] (\\ t (case t {b0} {b1}))) "+SIG+"]")
    t=tagsplit(s); show('t-tagsplit',t)
    show('t-base',s)
    # marker and refund stand-in changes made legal by the tag split
    show('t-tag-datum',rep(t,"]]] red [f0 o]","]]] datum [f0 o]"))
    show('t-tag-range',rep(t,"[f0 o]))] purpose)","[f0 o]))] range)"))
    # f0 outside the output test: the marker must still have a first field that is not an address
    u=rep(t,"(case [funded [ada [#unValueData [f1 o]]]] red [f0 o])","[f0 (case [funded [ada [#unValueData [f1 o]]]] datum o)]"); show('t-tag-f0out',u)
    d=rep(t,"]]] red [f0 o]","]]] datum [f0 o]")
    def ff(s,rng=True):
        s=rep(s,"[#equalsData [f0 [f0 [f1 h]]] [f0 [f0 z]]]","[#equalsData [g [f1 h]] [g z]]")
        if rng: s=rep(s,"[f0 [f0 [f0 range]]]","[g [f0 range]]")
        return s
    for pos,(a,b) in {'pre':("find (\\ k v","g (\\ x [f0 [f0 x]]) find (\\ k v"),'pre1':("f1 (\\ x [#head","g (\\ x [f0 [f0 x]]) f1 (\\ x [#head")}.items():
        for n,q in (('base',s),('tagd',d)): show(f't-ff-{n}-{pos}',rep(ff(q),a,b))
    # the time bound and own credential through a shared "first of first" only where refunds pay for it
    from itertools import product
