"""11,022 near miss with its tag hole closed: payment constructor = redeemer's tag, key proved by dropping tag-many credential fields."""
s=open("candidates/r2-bits/opt/UNSAFE-11022-1469.src").read()
C="(case [#unConstrData (case [#unConstrData w23] (\\ u25 #headList))] "
def rep(s,a,b):
    assert s.count(a)==1,(s.count(a),a); return s.replace(a,b)
s=rep(s,C+"(\\ kt26 [search2","[search2")
s=rep(s,"[#constrData kt26 [","[#constrData tag19 [")
s=rep(s,"(case txr4 (\\ u30 #headList))]))","(case txr4 (\\ u30 #headList)) "+C+"#dropList)]")
open("candidates/w8/cross-11022-tag.src","w").write(s)
