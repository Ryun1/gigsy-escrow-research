"""Builds the Q73/Q74 variants from base-11038 pieces."""
import pathlib
here=pathlib.Path(__file__).parent
OPEN="open (\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))"
ND="[#unListData (data 82d87980d87a80)]"
REF="(\\ _ [open [open [open (\\ s _ _ _ (case [[#lessThanEqualsInteger [#unIData s] [#unIData [#headList dl]]]] fields))]]])"
REF=REF.replace("[[#lessThan","[#lessThan").replace("dl]]]]","dl]]]")
SEARCH="search (\\ test raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [test h] (case t [s s]) #headList))]))"
CHAIN="search (\\ test [(\\ p [p p]) (\\ s raw (case [#unListData raw] (\\ h t (case [test h] [s s [#listData t]] #headList)) (\\ m (case m [s s]))))])"
INP="[open (\\ r res (case [#equalsData r own] false (constr 1 res)))]"
LOCKED="[open (\\ _ #headList) [search %s ins]]"%INP
CREDP="[#unConstrData (case [#unConstrData w] (\\ _ #headList))]"
def prog(search=SEARCH, signer="(case g [search [#equalsData poster]])", locked=LOCKED, key=None, extra=""):
    exp="[#constrData kt [#mkCons w [#mkCons %s %s]]]"%(locked,ND)
    if key is None: key="(case %s (\\ kt [search [#equalsData EXP] (case txr (\\ _ #headList))]))"%CREDP
    key=key.replace("EXP",exp).replace("CREDP",CREDP)
    return ("(let (%s %s %s) [open [open (\\ ins txr cr (case cr (\\ red more (case more [open (\\ own opt _ (case opt [open [open (\\ poster dl _ _ (case [#dropList 6 txr] (\\ range g (case [(case [#unMapData %s] (\\ _ (case [#unConstrData red] (\\ tag fields (case tag (case fields (\\ w (case [#equalsData %s poster] #chooseList))) %s))))) range] error unit))))]]))]))))]])"
      %(search,OPEN,extra,signer,key,REF))
V={}
V["c-base"]=prog()
# Q73 V1: outputs reached by running off the end of the reference inputs
V["f1-chain"]=prog(search=CHAIN,key="(case CREDP (\\ kt hs [(\\ _ [#headList hs]) (case txr [search [#equalsData EXP]])]))")
# Q73 V1 control: chain loop but outputs still navigated = cost of the loop alone
V["f1-loop-only"]=prog(search=CHAIN)
# Q73 V2: two-level loop, opener as a parameter, a hit gives (tail of the item list, remaining fields)
FLAT=("flat (\\ op x [(\\ p [p p]) (\\ s items (case items (\\ h t (case [#equalsData x h] [s s t] (\\ m (constr 0 t m)))) (\\ m (case m (\\ e [s s [op e]])))))])")
flds="(\\ i (case [#unConstrData i] (\\ _ fs fs)))"
V["f2-twolevel"]=prog(search=FLAT,
  signer="(case (case g (\\ sg [flat #unListData poster [#unListData sg]])) (\\ _ #headList))",
  locked="[open (\\ _ #headList) (case (case ins (\\ i [flat %s own [%s i]])) (\\ o _ [#headList o]))]"%(flds,flds),
  key="(case CREDP (\\ kt hs (case (case txr (\\ rf [flat #unListData EXP [#unListData rf]])) (\\ _ _ [#headList hs]))))")
V["f2-twolevel"]=V["f2-twolevel"].replace("(case ins (\\ i","(case [#unListData ins] (\\ i")
# Q73 V1b: same chain, but the loop runs on opened lists (fewer steps, more bits)
CHAINB="search (\\ test raw [(\\ p [p p]) (\\ s items (case items (\\ h t (case [test h] [s s t] #headList)) (\\ m (case m (\\ r [s s [#unListData r]]))))) [#unListData raw]])"
V["f1b-chain-items"]=prog(search=CHAINB,key="(case CREDP (\\ kt hs [(\\ _ [#headList hs]) (case txr [search [#equalsData EXP]])]))")
# Q73 V3: start one field earlier still, at the inputs (whole field list kept)
V["f3-from-inputs"]=V["f1-chain"].replace("(case txr [search","([search").replace("([search","[search",1) if False else None
V={k:v for k,v in V.items() if v}
# ---------------- Q74: tree membership
K="(\\ _ #headList)"
Y="[(\\ p [p p]) %s]"
def pay(f): return "(case CREDP (\\ kt %s))"%f
OUTS="[#unListData (case txr %s)]"%K
# t1: one soft search (miss = false, hit = a caller's function of the tail), nested in itself for the input
FIND="find (\\ test hit "+Y%"(\\ s items (case items (\\ h t (case [test h] [s s t] [hit t])) false))"+")"
V["t1-soft-nested"]=prog(search=FIND,
  signer="(case g (\\ sg [find [#equalsData poster] %s [#unListData sg]]))"%K,
  locked="[open %s [find (\\ i (case [#unConstrData i] (\\ _ [find [#equalsData own] (\\ t (constr 1 t))]))) %s [#unListData ins]]]"%(K,K),
  key=pay("[find [#equalsData EXP] %s %s]"%(K,OUTS)))
# t2: x is an item of this list or (limit 1) a field of one of its items; hit = constr 1 (what follows x), miss = false
def tree(lim): return ("tree (\\ x "+Y%("(\\ s lim items (case items (\\ h t (case [#equalsData x h] %s (constr 1 t))) false))"%lim)+")")
T2=tree("(case lim [s s lim t] (case (case [#unConstrData h] (\\ _ [s s 0])) [s s lim t] (\\ r (constr 1 r))))")
V["t2-limit"]=prog(search=T2,
  signer="(case g (\\ sg (case [tree poster 0 [#unListData sg]] error %s)))"%K,
  locked="[open %s (case [tree own 1 [#unListData ins]] error #headList)]"%K,
  key=pay("(case [tree EXP 0 %s] error %s)"%(OUTS,K)))
# t3: the same with a continuation for a miss instead of a soft answer; a hit returns what follows x
T3="tree (\\ x "+Y%"(\\ s lim items k (case items (\\ h t (case [#equalsData x h] (case lim [s s lim t k] [(case [#unConstrData h] (\\ _ [s s 0])) (~ [s s lim t k])]) t)) (! k)))"+")"
V["t3-continuation"]=prog(search=T3,
  signer="(case g (\\ sg [%s [tree poster 0 [#unListData sg] (~ error)]]))"%K,
  locked="[open %s [#headList [tree own 1 [#unListData ins] (~ error)]]]"%K,
  key=pay("[%s [tree EXP 0 %s (~ error)]]"%(K,OUTS)))
# UNSAFE t4: one limit for all three (payment may then sit at limit 1 too), signer still at 0
V["UNSAFE-t4-loose-limit"]=None
V={k:v for k,v in V.items() if v}
# impossible floor: outputs and range handed over free (type-wrong, price only) is computed by hand in the memo
if __name__=="__main__":
    for n,s in V.items(): (here/f"{n}.src").write_text(s+"\n")
