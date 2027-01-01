"""table.py: each replacement run for real: the same place written two ways, in bits and lovelace (steps and builtins, v3-costs.json through lab/r2/engine.py)"""
import sys; sys.path[:0]=["lab/r2","lab"]
import re, engine as e, uplc
from engine import D,MEM
I=lambda n:D("I",n); B=lambda b:D("B",b); d=lambda t,*f:D("C",(t,list(f))); l=lambda *x:D("L",list(x)); m=lambda *x:D("M",list(x))
key=B(b'k'*28); addr=d(0,d(0,key),d(1)); ada=m((B(b''),m((B(b''),I(2000000))))); one=m((I(0),I(0))); long=l(*[I(i) for i in range(16)]); rec=d(0,I(5),I(6),I(7)); two=l(I(5),I(6)); wrap=l(I(5))
# (what, old, new, value bound to x as Data); x is wrapped so that both sides read it the same way
R=[("head by one-branch case","[#headList L]","(case L (\\ h _ h))",two),("tail by case","[#tailList L]","(case L (\\ _ t t))",two),("#dropList 1 for #tailList","[#tailList L]","[#dropList 1 L]",two),
("tail kept where a head went (a pick turned round)","[#headList L]","[#tailList L]",two),
("drop one place less","[#dropList 8 L]","[#dropList 7 L]",long),("drop before taking the tail","[#dropList 8 L]","[#dropList 7 [#tailList L]]",long),("branch of case, then one place less","[#dropList 8 L]","(case L (\\ _ [#dropList 7]))",long),
("second element","[#headList [#tailList L]]","(case L (\\ _ #headList))",two),("element n: case for the head","[#headList [#dropList 8 L]]","(case [#dropList 8 L] (\\ h _ h))",long),("element n by an array: see atlas",None,None,None),
("open a tag-0 record","(case (case [#unConstrData x] #dropList) (\\ a _ a))","(case [#unConstrData x] (\\ _ f (case f (\\ a _ a))))",rec),("fields by #sndPair","(case [#unConstrData x] #dropList)","[#sndPair [#unConstrData x]]",rec),("tag by #fstPair","(case [#unConstrData x] (\\ t _ t))","[#fstPair [#unConstrData x]]",rec),
("<= for <, sides swapped, branches swapped","(case [#lessThanInteger 3 5] unit unit)","(case [#lessThanEqualsInteger 5 3] unit unit)",rec),("sides of < swapped","[#lessThanInteger 3 5]","[#lessThanInteger 5 3]",rec),("= for <=","[#lessThanEqualsInteger 3 5]","[#equalsInteger 3 5]",rec),("subtract for <=","[#lessThanEqualsInteger 3 5]","[#subtractInteger 3 5]",rec),("new = old + 1 by adding","(case [#subtractInteger 5 4] error unit)","(case [#equalsInteger 5 [#addInteger 4 1]] error unit)",rec),
("smaller integer constant","7","0",rec),("a bool where an integer picks a branch","(case 0 unit unit)","(case false unit unit)",rec),
("#equalsData sides swapped, unlike sizes","[#equalsData x (data 00)]","[#equalsData (data 00) x]",addr),("keys as bytes for #equalsData, both still Data","[#equalsData x x]","[#equalsByteString [#unBData x] [#unBData x]]",key),("keys as bytes, one side read outside the loop","[#equalsData x x]","[#equalsByteString $ [#unBData x]]",key),
("bytes put back into Data to compare","[#equalsByteString [#unBData x] $]","[#equalsData x [#bData $]]",key),
("#nullList, then case","(case L false true)","[#nullList L]",l()),("one entry: #chooseList for a head","(case L (\\ h _ h))","(case L (case M (\\ _ #chooseList)))",two),("one redeemer by #nullList","(case L (case M (\\ _ #chooseList)))","(case (case M (\\ _ #nullList)) error [#headList L])",two),
("pick by #ifThenElse for a checked head","(case true error [#headList L])","(case L [#ifThenElse true])",two),
("#ifThenElse for case on a bool","(case true unit unit)","[#ifThenElse true unit unit]",rec),("three arguments at once","[#lookupCoin $ $ [#unValueData x]]","(case (constr 0 $ $ [#unValueData x]) #lookupCoin)",ada),("two arguments at once","[#equalsInteger 3 5]","(case (constr 0 3 5) #equalsInteger)",rec),
("the ADA by walking","[#lookupCoin $ $ [#unValueData x]]","(case (case [#unMapData x] (\\ p _ p)) (\\ _ v (case (case [#unMapData v] (\\ p _ p)) (\\ _ n [#unIData n]))))",ada),
("name for a function that's used once, against let","[(\\ y y) x]","(case (constr 0 x) (\\ y y))",rec),("loop: self last, first cell a hit","[(\\ s (case L [s s])) (\\ s h t unit)]","[(\\ s [(case L s) s]) (\\ h t s unit)]",two)]
def run(src,x):
    body=re.sub(r"\bM\b","[#unMapData y]",re.sub(r"\bL\b","[#unListData x]",src)); t=uplc.parse(f"(\\ x y [(\\ _ unit) {body}])"); f=e.comp(t); e.C_[0]=0; r=f(None)(x)(one); c=e.C_[0]; assert r is e.UNIT
    base=uplc.bits(uplc.parse("(\\ x y [(\\ _ unit) unit])")); s=0; o=e.STEP; e.STEP=o+(1<<120); e.C_[0]=0; e.LIMIT[0]=1<<200; e.comp(t)(None)(x)(one); s=e.C_[0]>>120; e.STEP=o
    return uplc.bits(t)-base+10,s,(c>>60)*.0577+(c&MEM-1)*.0000721
import json
for w,a,b,x in R:
    if a is None: continue
    try: p,q=run(a,x),run(b,x); print(f"| {w} | `{a}` | `{b}` | {q[0]-p[0]:+d} | {q[1]-p[1]:+d} | {q[2]-p[2]:+.3f} |")
    except Exception as z: print("| FAIL",w,type(z).__name__,z)
