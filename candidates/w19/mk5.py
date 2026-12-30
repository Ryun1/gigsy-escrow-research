"""mk5.py: n1's hand variants for Q105. Each has a name, one change (or two) and a file."""
from pathlib import Path
D=Path(__file__).parent
SE="search (\\ test raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [test h] (case t [s s]) #headList))]))"
OP="open (\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))"
VAL="[open (\\ _ #headList) [#headList res]]"; OUTS="(case txr (\\ _ #headList))"; C="[#unListData (data 82d87980d87a80)]"
CRED="(case [#unConstrData w] (\\ _ #headList))"
def ref(end,cmp=None): return f"(\\ _ [open [open [open (\\ s _ _ _ {cmp or '(case [#lessThanEqualsInteger [#unIData s] [#unIData [#headList dl]]] '+end+')'})]]])"
def exp(con,v=VAL,w="w",c=C): return f"[#constrData {con} [#mkCons {w} [#mkCons {v} {c}]]]"
def key_kt(e,outs=OUTS): return f"(case [#unConstrData {CRED}] (\\ kt [search [#equalsData {e}] {outs}]))"
def key_drop(e,outs=OUTS): return f"[search [#equalsData {e}] {outs} (case [#unConstrData {CRED}] #dropList)]"
def aw(key,swap): return "(\\ w (case [#equalsData "+(f"poster {key}" if swap else f"{key} poster")+"] #chooseList))"
def rest(choice): return f"(case [#dropList 6 txr] (\\ range g [(case [#unMapData (case g [search [#equalsData poster]])] (\\ _ (case [#unConstrData red] (\\ tag fields {choice})))) range]))"
def whole(r,test=None): 
    t=test or f"(\\ r res (case [#equalsData r own] false {r}))"
    return f"(let ({SE} {OP}) [open [open (\\ ins txr cr (case cr (\\ red more (case more [open (\\ own opt _ (case opt [open [open (\\ poster dl _ _ [(\\ _ unit) [search [open {t}] ins]])]]))]))))]])"
tagfirst=lambda a: f"(case tag (case fields {a}) {ref('fields')})"
fieldsfirst=lambda a: f"(case fields {a} {ref('tag')})"
F={}
for s in (0,1):
    n="s" if s else ""
    F["a-n1"+n]=whole(rest(tagfirst(aw(key_kt(exp("kt")),s))))
    F["b-c10"+n]=whole(rest(fieldsfirst(aw(key_drop(exp("tag")),s))))
    F["c-both"+n]=whole(rest(fieldsfirst(aw(key_kt(exp("(case kt tag)")),s))))
    F["d-tagouts"+n]=whole(rest(fieldsfirst(aw(key_kt(exp("kt"),f"(case tag {OUTS})"),s))))
    F["e-tagw"+n]=whole(rest(fieldsfirst(aw(key_kt(exp("kt",w="(case tag w)")),s))))
# f: output opened by a list case, its field tail named, the trailing [] thrown away
F["f-vs"]=whole("",f"(\\ r res (case [#equalsData r own] false (case res [open (\\ _ vs _ {rest(fieldsfirst(aw(key_drop(exp('tag',v='[#headList vs]')),0)))})])))")
# g: the test starts at the purpose, the datum is opened inside it
g=rest(fieldsfirst(aw(key_drop(exp("tag")),0)))
F["g-early"]=f"(let ({SE} {OP}) [open [open (\\ ins txr cr (case cr (\\ red more (case more [open (\\ own opt _ [(\\ _ unit) [search [open (\\ r res (case [#equalsData r own] false (case opt [open [open (\\ poster dl _ _ {g})]])))] ins]])]))))]])"
for k,v in F.items(): (D/f"UNSAFE-q-{k}.src").write_text(v+"\n")
# Award-only nests, from c10: the refund never reaches the inputs
def base(choice): return f"(let ({SE} {OP}) [open [open (\\ ins txr cr (case cr (\\ red more (case more [open (\\ own opt _ (case opt [open [open (\\ poster dl _ _ (case {rest(choice)} error unit))]]))]))))]])"
DROP=f"(case [#unConstrData {CRED}] #dropList)"
IN=lambda r: f"[open (\\ r res (case [#equalsData r own] false {r}))]"
PAY=f"[search [#equalsData {exp('tag')}] {OUTS}]"
for s in (0,1):
    h=f"[search {IN('[(\\ _ true) '+PAY+']')} ins {DROP}]"
    (D/f"p-hash{'s'*s}.src").write_text(base(fieldsfirst(aw(h,s)))+"\n")            # the lock search's hit takes the key hash
    cmp=f"[#equalsData poster {PAY[:-1]} {DROP}]]" if s else f"[#equalsData {PAY[:-1]} {DROP}] poster]"
    a=f"(\\ w [(\\ _ #chooseList) [search {IN('(case '+cmp+' true)')} ins]])"
    (D/f"p-inside{'s'*s}.src").write_text(base(fieldsfirst(a))+"\n")                 # the poster test stays inside
# c7 with c10's credential drop: both last-comparison orders
C7="[search [open (\\ r res (case [#equalsData r own] false (case res [open (\\ _ vs _ (constr 1 vs))])))] ins]"
for s in (0,1): (D/f"c7-c10{'s'*s}.src").write_text(base(fieldsfirst(aw(key_drop(exp("tag",v=C7)),s)))+"\n")
