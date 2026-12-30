"""The same ideas inside ramosn's public 13,002 design (credit: ramosn), base text lead-b/ram0.src."""
s=open('candidates/lead-b/ram0.src').read(); H='candidates/n2-branchless/'
def r(s,*ps):
    for a,b in ps:
        assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
    return s
S="[#unIData (case [#unConstrData [cr range]] (\\ _ #headList))]"; DL="[#unIData [#headList dl]]"; LE="[#lessThanEqualsInteger "+S+" "+DL+"]"
F="[find (\\ j [u (\\ q r [j (case [funded [ada [#unValueData [#headList r]]]] creator q)])])]"
old="""(case [#equalsData
     [cr (case (case tag [#tailList txr] [#lessThanEqualsInteger [#unIData (case [#unConstrData [cr range]] (\\ _ #headList))] [#unIData [#headList dl]]])
        (case fields """+F+""" range))]
     (case sg [find (\\ x x) creator true])] unit)"""
SIG="(case sg [find (\\ x x) creator true])"
# d1: award and refund chosen once by tag; refund with a field passes (hole). d2: hole closed
for n,L in (("UNSAFE-ram-d1-direct",LE),("ram-d2-direct-closed","(case fields error "+LE+")")):
    open(H+n+".src","w").write(r(s,(old,"(case [(case tag [#equalsData [cr (case [#tailList txr] (case fields "+F+"))]] (\\ _ "+L+")) "+SIG+"] unit)")))
# d3: fused operator on [cr X], award without a field passes (hole); d4: closed by the fallback
for n,fb in (("UNSAFE-ram-d3-fused","range"),("ram-d4-fused-closed","(case tag error range)")):
    open(H+n+".src","w").write(r(s,(old,"(case [(case tag #equalsData (\\ x _ [#lessThanEqualsInteger [#unIData (case [#unConstrData x] (\\ _ #headList))] "+DL+"])) [cr (case (case tag [#tailList txr] false) (case fields "+F+" "+fb+"))] "+SIG+"] unit)")))
# e1: k-on-datum with a tag-chosen reader
rd="(let (rd (case tag (\\ y [ada [#unValueData y]]) #unIData)) "
K="(\\ j [u (\\ q r [j (case [funded [rd [#headList r]]] creator q)])])"
main="(case [#equalsData [cr (case [#tailList txr] (case fields [find "+K+"] (\\ _ _ (case [funded [rd [#headList dl]]] range))))] "+SIG+"] unit)"
fun="(let (funded [#lessThanEqualsInteger [ada [#unValueData [u (\\ _ #headList) [find u own false ins]]]]])"
newf=rd+"(let (funded [#lessThanEqualsInteger [rd [u (\\ _ (case tag #headList (\\ _ (case [#unConstrData [cr range]] (\\ _ #headList))))) [find u own false ins]]]])"
open(H+"ram-e1-datum.src","w").write(r(s,(old,main+")"),(fun,newf)))
