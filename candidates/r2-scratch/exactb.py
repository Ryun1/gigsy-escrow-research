import sys; sys.path[:0]=['lab','candidates/r2-scratch']
from v import *
from pathlib import Path
A="[f0 [f0 (case (case tag"
def B1(s):
    i=s.index(A); d=0
    for e in range(i,len(s)):
        d+=(s[e] in '([')-(s[e] in ')]')
        if d==0: break
    X=s[i+8:e-1]   # inside [f0 [f0 X]]
    return s[:i]+"(case [#unConstrData [f0 "+X+"]] (\\ kind (case kind #headList #listData)))"+s[e+1:]
if __name__=="__main__":
    p('217',B); b=B1(B); p('217 exact: head or listData',b); Path('candidates/r2-scratch/exact-list.src').write_text(b)
    b2=r(b,"(\\ o (case [funded [ada [#unValueData [f1 o]]]] datum","(\\ o (case [funded [ada [#unValueData [f1 o]]]] red"); p(' same, red marker',b2)
if __name__=="__main__":
    p('r2-ledger exact-red',open('candidates/r2-ledger/exact-red.src').read())
