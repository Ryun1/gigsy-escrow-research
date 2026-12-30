from pathlib import Path
p=Path("candidates/w20/gen.py"); s=p.read_text()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r("(\\ _ (case [#dropList 7 l]","(\\ _ _ (case [#dropList 7 l]")
r("let(SEARCH+\" \"+ALL","let(SID+\" \"+ALL",2)
r("outs))\n    rf","outs)).replace('[#equalsData (case [#unConstrData (case','[#equalsData [#headList (case [#unConstrData (case').replace(' poster] #chooseList','] poster] #chooseList')\n    rf")
#r("[#unMapData (case g [search [#equalsData poster]])]","[#unMapData [#headList (case g [search [#equalsData poster]])]]")
p.write_text(s)
i=s.index("A2T="); t=s[i:].replace('"[#unMapData (case g [search [#equalsData poster]])]"','"[#unMapData [#headList (case g [search [#equalsData poster]])]]"',1); p.write_text(s[:i]+t)
