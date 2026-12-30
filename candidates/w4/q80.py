"""Q80: writes the descent variants from base-11038 and s2 by exact text replacement."""
from pathlib import Path
R=Path(__file__).resolve().parents[2]; W=R/'candidates/w4'
B=(R/'candidates/x0/base-11038.src').read_text().strip(); S=(R/'candidates/y6/s2.src').read_text().strip()
OPEN='open (\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))'
RNG='[open [open [open (\\ s _ _ _ '; RES='[open (\\ _ #headList)'
CTX='[open [open (\\ ins txr cr '; DAT='[open [open (\\ poster dl _ _ '; RB='[open [open (\\ bnd closed _ g '
def end(s,i):
    d=0;k=i
    while True:
        d+=(s[k] in '[(')-(s[k] in '])'); k+=1
        if d==0: return k
def close(s,start,new):
    """replace the chain of opens at `start` by new(body)"""
    assert s.count(start)==1,start
    i=s.index(start); k=end(s,i); body=s[i:k]
    for _ in range(start.count('[open ')): body=body[len('[open '):-1]
    return s[:i]+new(body)+s[k:]
def many(s,starts,new):
    for x in starts: s=close(s,x,new)
    return s
def out(n,s): (W/n).write_text(s+'\n')
name=lambda n:(lambda x:'['+n+' '+x+']')
one=lambda x:'(\\ z (case [#unConstrData z] (\\ _ q (case q %s))))'%x
# a: a helper that goes down exactly two levels, beside open
TWO=' two (\\ k [open [open k]])'
out('a-two.src',many(close(B,RNG,lambda x:'[two [open '+x+']]'),(CTX,DAT),name('two')).replace(OPEN,OPEN+TWO))
out('a-two-s2.src',many(S,(CTX,DAT,RB),name('two')).replace(OPEN,OPEN+TWO))
# b: recursive, stops at the first record with tag 1 (finite bound, spend purpose); "no start" fails for want of a branch
KN='[(\\ p [p p]) (\\ s x (case [#unConstrData x] (\\ tag fs (case tag (case fs [s s]) (case fs k)))))]'
down=' down (\\ k %s)'%KN
b0=close(close(B,RNG,name('down')),'[open (\\ own opt',name('down'))
b=b0.replace(OPEN,OPEN+down); out('b-tagstop.src',b)
out('b-range-inline.src',close(B,RNG,lambda x:KN.replace('(case fs k)','(case fs '+x+')')))
# c: the only opener goes two levels; one-level uses are written out
O2='open2 (\\ k x (case [#unConstrData x] (\\ _ fs (case fs (\\ h (case [#unConstrData h] (\\ _ gs (case gs k))))))))'
c=close(B,RNG,lambda x:'[open2 '+one(x)+']'); c=many(c,(CTX,DAT),name('open2'))
c=c.replace(RES,'[open2 (\\ _ _ #headList)'); c=many(c,('[open (\\ own opt','[open (\\ r res'),one)
assert '[open ' not in c; out('c-open2only.src',c.replace(OPEN,O2))
# d: fuel. deep n k x goes down n more levels, n an integer
F='deep (\\ n k [(\\ p [p p n]) (\\ s n x (case [#unConstrData x] (\\ _ fs (case n (case fs k) (case fs [s s 0]) (case fs [s s 1])))))])'
d=many(close(B,RNG,name('deep 2')),(CTX,DAT),name('deep 1')).replace('[open ','[deep 0 '); out('d-fuel.src',d.replace(OPEN,F))
# e: goes down until it meets something that isn't a record. A record as the datum's first field shifts one more tail onto the spine, so unit gets applied and it fails: exact (nested.py)
E_=' leaf (\\ k [(\\ p [p p]) (\\ s x [#chooseData x (\\ x (case [#unConstrData x] (\\ _ fs (case fs [s s])))) k k k k x])])'
out('e-leaf-all.src',many(B,(RNG,CTX,DAT),name('leaf')).replace(OPEN,OPEN+E_))
out('e-leaf-ctx-range.src',many(B,(RNG,CTX),name('leaf')).replace(OPEN,OPEN+E_))
# f: the knot shared between the search and b's descent
out('f-shared-knot.src','(let (dup (\\ p [p p])) '+b.replace('(\\ p [p p])','dup')+')')
# g: an opener that insists on tag 0, so opening the winner twice proves a key; records with other tags are written out
Z='open (\\ k x (case [#unConstrData x] (\\ t fs (case t (case fs k)))))'
g=close(B,'[open (\\ own opt',one); g=close(g,DAT,lambda x:'[open '+one(x)+']'); g=close(g,RNG,lambda x:'[open [open '+one(x)+']]')
a='(case [#unConstrData (case [#unConstrData w] (\\ _ #headList))] (\\ kt '
i=g.index(a); k=end(g,i); pay=g[i+len(a):k-2]
g=g[:i]+'[open [open (\\ key _ _ [(\\ _ key) '+pay.replace('constrData kt','constrData tag')+'])] w]'+g[k:]
out('g-tag0-opener.src',g.replace(OPEN,Z))
