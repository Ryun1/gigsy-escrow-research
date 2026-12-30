"""Q79: prices the set-engine programs with a copy of the kit's engine that also knows insertCoin and unionValue (rules read from the judge's Scalus:
quantity 0 deletes and skips the key-length check; other quantities need keys of at most 32 bytes and 128 signed bits; absent coin reads as 0)."""
import sys
from pathlib import Path
R=Path(__file__).resolve().parents[2]; sys.path[:0]=[str(R/'lab/r2'),str(R/'lab')]
import engine as E, gen, uplc
def ins(c,t,q,v):
    if c.__class__ is not bytes or t.__class__ is not bytes or q.__class__ is not int or v.__class__ is not E.V: raise E.Bad
    d=E._depth(v); E.pay(E.W[319]+E.W[320]*d,E.W[321]+E.W[322]*d)
    if not -(1<<127)<=q<1<<127 or q and (len(c)>32 or len(t)>32): raise E.Bad
    r=E.V(v); r.pop((c,t),0)
    if q: r[c,t]=q
    return r
E.BI['insertCoin']=ins; E.ARITY['insertCoin']=4; uplc.ARITY['insertCoin']=4
B=(R/'candidates/x0/base-11038.src').read_text().strip()
def end(s,i):
    d=0;k=i
    while True:
        d+=(s[k] in '[(')-(s[k] in '])'); k+=1
        if d==0: return k
def sub(s,a,new):
    assert s.count(a)==1,a
    i=s.index(a);k=end(s,i); return s[:i]+new(s[i:k])+s[k:]
# signers named, searched in each branch instead of before it
a='(case [#unMapData (case g [search [#equalsData poster]])] '
s=sub(B,a,lambda x:'(case g (\\ sg rest (case [#unMapData [#headList rest]] '+x[len(a):-1]+')))')
r='(case [#lessThanEqualsInteger '
s=sub(s,r,lambda x:'[(\\ _ '+x+') [search [#equalsData poster] sg]]')
w='(case [#equalsData (case [#unConstrData (case'
def award(test):
    def f(x):
        key=x[len('(case [#equalsData '):-len(' poster] #chooseList)')]; assert x.endswith(' poster] #chooseList)')
        return test.replace('KEY',key)
    return f
# control: same layout, still equalsData twice
out={'q79-control':sub(s,w,award('(case [#equalsData KEY poster] [(\\ _ #chooseList) [search [#equalsData poster] sg]])'))}
S='[#insertCoin pk wk 0 [#insertCoin pk pk 1 [#unValueData (data a0)]]]'
out['q79-set']=sub(s,w,award('[(\\ pk wk [(\\ _ #chooseList) [search (\\ h [#lookupCoin pk [#unBData h] %s]) sg]]) [#unBData poster] [#unBData KEY]]'%S))
# only the not-poster test: is the winner's key in the set {poster}?
out['q79-notposter']=sub(B,w,award('[(\\ pk (case [#lookupCoin pk [#unBData KEY] [#insertCoin pk pk 1 [#unValueData (data a0)]]] #chooseList)) [#unBData poster]]'))
for n,t in out.items(): (R/'candidates/w4'/(n+'.src')).write_text(t+'\n')
if __name__=='__main__':
    import price
    sys.argv=['price','round2']+[str(R/'candidates/w4'/(n+'.src')) for n in out]; price.main(sys.argv[1:])
