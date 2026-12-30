from pathlib import Path
OPEN="open (\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))"
S="search (\\ test raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [test h] (case t [s s]) #headList))]))"
F="first [open (\\ a _ a)]"
LOCKED="[open (\\ _ #headList) [search [open (\\ r res (case [#equalsData r own] false (constr 1 res)))] ins]]"
OUTS="(case txr (\\ _ #headList))"
def prog(body,defs=(OPEN,S)):
    main=f"""[open [open (\\ ins txr cr (case cr (\\ red more (case more [open (\\ own opt _ (case opt [open [open (\\ poster dl _ _
 (case [#dropList 6 txr] [open [open (\\ ext none _ g
  (case [#unMapData (case g [search [#equalsData poster]])] (\\ _ rest
   (case (case [#unConstrData red] (\\ tag fields {body})) error unit))))]]))]]))]))))]]"""
    return f"(let ({' '.join(defs)}) {main})"
def w(n,s): Path(f"candidates/y4/{n}.src").write_text(s+"\n")
pay=lambda W="w",n1="tag",n2="tag",e="extra":f"[search [#equalsData [#constrData {n1} [#mkCons {W} [#mkCons {LOCKED} [#mkCons [#constrData {n2} {e}] none]]]]] {OUTS}]"
D="[#unIData [#headList dl]]"
if __name__=="__main__":
    aw=f"(\\ w extra (case [#equalsData poster [{pay()} (case [#unConstrData [first w]] #dropList)]] rest))"
    w("h2",prog(f"(case fields {aw} (case [#lessThanEqualsInteger [#unIData [first ext]] {D}] tag))",(OPEN,F,S)))
    awo=f"[open (\\ cred _ extra (case [#equalsData poster [{pay('[#headList fields]')} (case [#unConstrData cred] #dropList)]] rest))]"
    w("h3",prog(f"(case fields {awo} [open (\\ t _ (case [#lessThanEqualsInteger [#unIData t] {D}] tag)) ext])"))
