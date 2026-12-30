from pathlib import Path
p=Path("candidates/w20/gen.py"); s=p.read_text()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r("(\\ _ q (case [#dropList 4 q] [sig (\\ m _ (case [#unMapData m] (\\ _ RET)))]))])","(\\ q (case [#dropList 5 q] [sig (\\ m (case [#unMapData [#headList m]] (\\ _ RET)))]))])")
r("[sig (\\ _ _ [open","[sig (\\ _ [open")
r("(\\ raw (case [#unListData raw] [%s (\\ s h t (case [test h] (case t [s s]) #headList))]))))","(\\ raw _ (case [#unListData raw] [%s (\\ s h t (case [test h] (case t [s s]) #headList))]))))")
r("[search [#equalsData poster] 8]]","[search [#equalsData poster] 8 [#dropList 9 l]]]")
# spread: headList hit; the signer search's own answer is the dead value
r("(case [(case [#unMapData [search [#equalsData poster] %s %s]] (\\ _ %s)) range] error unit)","(case [(case [#unMapData %s] (\\ _ %s)) [search [#equalsData poster] %s ins]] error unit)")
r("%(sigs,reds,split(aw,rf))","%(reds,split(aw,rf),sigs)")
r('(\\ _ [all [all [all (\\ s _ _ %s)]]])"%LT\n    return','(\\ _ _ [all [all [all (\\ s _ _ %s)]] range])"%LT\n    return')
r("let(SID+","let(SEARCH+",2)
i=s.index('body=A("%s"'); j=s.index("# B:")
s=s[:i]+'''body=A("%s","[#headList g]","[#headList m]",OUTS)
body=body.replace("(case [(case [#unMapData","(case [(case [#unMapData")
out("a2-spread-not-tx.src",let(SEARCH+" "+ALL,r"[all (\\ tx red (case [#unConstrData tx] (\\ _ l (case l (\\ ins txr (case [#dropList 6 txr] (\\ range g %s)))))))]"%body.replace("[#unMapData [#headList m]]","[#unMapData (case g [search [#equalsData poster]])]").replace("[search [#equalsData poster] [#headList g] ins]","range").replace("(\\\\ _ _ [all [all [all","(\\\\ _ [all [all [all").replace("]] range])","]]])")))
'''+s[j:]
p.write_text(s)
