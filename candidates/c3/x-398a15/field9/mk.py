"""mk.py: writes every variant of the way to the redeemers in shop, swap and counter, next to this file."""
from pathlib import Path
C=Path(__file__).resolve().parents[2]
B={"shop":(C/"shop/best-5935.src").read_text().strip(),"swap":(C/"swap/best-6230.src").read_text().strip(),"counter":(C/"counter/best-7721.src").read_text().strip()}
MAP="[#unMapData [#headList [#dropList 8 t]]]"; PICK="(\\ _ #chooseList)"; OUT="(case t (\\ _ #headList))"
def sub(s,*ab):
    for a,b in ab: assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
    return s
for n,s in B.items():
    if n=="counter": s=s.replace("ins T q","ins t q").replace("8 T]","8 t]").replace("(case T ","(case t ")
    op="J" if n=="counter" else "o"; val={"shop":"val","swap":"v","counter":"V"}[n]
    G=f"(case {val} (case {MAP} {PICK}))"; assert G in s
    # the body under the lambda that names t
    head={"shop":"(\\ _ t i ","swap":"(\\ _ t i ","counter":"(\\ ins t q "}[n]; i=s.index(head)+len(head); d=0
    for j in range(i,len(s)):
        d+=(s[j] in "([")-(s[j] in ")]")
        if d==0: break
    body=s[i:j+1]
    def w(v,b,h=head): (Path(__file__).parent/f"{n}-{v}.src").write_text(s[:i-len(head)]+h+b+s[j+1:]+"\n")
    w("base",body)
    w("array",f"[(\\ A {sub(body,(OUT,"[A 1]"),('[#headList [#dropList 8 t]]',"[A 8]"))}) [#indexArray [#listToArray t]]]")
    w("array-late",sub(body,('[#headList [#dropList 8 t]]','[#indexArray [#listToArray t] 8]')))
    w("number-helper",f"[(\\ F {sub(body,(OUT,"[F 1]"),('[#headList [#dropList 8 t]]',"[F 8]"))}) (\\ n [#headList [#dropList n t]])]")
    w("one-walk",f"(case [#tailList t] (\\ outs u {sub(body,(OUT,'outs'),('[#dropList 8 t]','[#dropList 6 u]'))}))")
    w("tail-named",f"(case t (\\ _ u {sub(body,(OUT,'[#headList u]'),('[#dropList 8 t]','[#dropList 7 u]'))}))")
    w("rest-refuses",sub(body,(G,f"(case [#dropList 8 t] (\\ m [(case [#unMapData m] {PICK}) [#headList {val}]]))")))
    w("rest-skipped",sub(body,(G,f"(case {val} (case [#dropList 8 t] (\\ m _ (case [#unMapData m] {PICK}))))")))
    k0=f"[{op} (\\ m _ (case [#unMapData m] {PICK})) [#constrData {{}} t]]"
    if n!="counter": w("opener",sub(body,(G,f"(case {val} {k0.format(8)})")))
    w("outs-picked",sub(body,(G,f"[#headList {val}]"),(OUT,f"(case [#tailList t] (case {MAP} {PICK}))")))
