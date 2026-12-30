from gen import *
V=(D0.parent/"n1-object/v12-exact-lov-first.src").read_text().strip()
WR="[#constrData zero [#mkCons (case signers [find (\\ x x) [f0 datum] true]) nil]]"
S="(case signers [find (\\ x x) [f0 datum] true])"
SELV=V[V.index("[f0 (case (case tag")+4:V.index("\n     [#constrData zero")-1]
ACC=lambda e:"(case [#unConstrData [f0 "+e+"]] (\\ t (case t #headList #listData)))"
def put(n,s): (D0/n).write_text(s+"\n")
assert WR in V and "[f0 "+SELV+"]" in V
# y1: exact without rebuilding the credential: a script winner's hash is read as a list, so it never equals the key
put("y1-exact-taghead.src",V.replace(WR,S).replace("[f0 "+SELV+"]",ACC(SELV)))
# y2/y3: the fusion on v12, exact by wrap and by tag-sensitive head
VK=V.replace("(\\ k v c raw _ [","(\\ k raw _ v c [").replace("(case ins [find f0 [f0 purpose] false])","[(case ins [find f0]) [f0 purpose] false]")
KV="(\\ o (case [funded [lov o]] red [f0 o]))"
SF="(case fields (case "+OUT+" [find "+KV+"]) "+ERR+")"
i=VK.index("(case [#equalsData\n"); j=VK.index("] unit)",i)+7
def tail(t): return VK[:i]+t+VK[j:]
put("y2-exact-fused-wrap.src",tail(fin(opT(R("[f0 [f0 x]]")),"[f0 "+SF+"]","[#constrData zero [#mkCons "+SIG+" nil]]")))
put("y3-exact-fused-taghead.src",tail(fin(opT(R("[f0 x]")),ACC(SF))))
# y4: tag-sensitive head as THE f0 (tag-1 readers get their own path)
F0="f0 (\\ x (case [#unConstrData x] (\\ _ #headList)))"
F0t="f0 (\\ x (case [#unConstrData x] (\\ t (case t #headList #listData))))"
h1="[#headList (case [#unConstrData %s] (\\ _ (\\ l l)))]"
y4=V.replace(F0,F0t).replace(WR,S).replace("[f0 "+SELV+"]","[f0 [f0 "+SELV+"]]")
y4=y4.replace("[f0 purpose]",h1%"purpose").replace("[#unIData [f0 [f0 [f0 range]]]]","[#unIData "+h1%"[f0 [f0 range]]"+"]")
put("UNSAFE-y4-exact-tagged-f0.src",y4)
# y5: script winners take the empty branch of dropList; key winners are compared; key bound first so it is always forced
put("y5-exact-droplist.src",V.replace("(case [#equalsData\n     [f0 "+SELV+"]\n     "+WR+"] unit)","(let (key "+S+") (case (case [#unConstrData [f0 "+SELV+"]] #dropList) (\\ a b (case [#equalsData a key] unit)) unit))"))
