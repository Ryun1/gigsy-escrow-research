"""shared descent: open red or range twice (chosen by the tag), take (tag, fields) of what is there, then end by branch"""
SH="(let (search (\\ test raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [test h] (case t [s s]) #headList))])) open (\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))) [open [open (\\ ins txr cr (case cr (\\ red more (case more [open (\\ own opt _ (case opt [open [open (\\ poster dl _ _ (case [#dropList 6 txr] (\\ range g (case [%B range] error unit))))]]))]))))]])"
M="(case [#unMapData (case g [search [#equalsData poster]])] (\\ _ %R))"
def S(c,w): return f"[search [#equalsData [#constrData {c} [#mkCons {w} [#mkCons [open (\\ _ #headList) [search [open (\\ r res (case [#equalsData r own] false (constr 1 res)))] ins]] [#unListData (data 82d87980d87a80)]]]]] (case txr (\\ _ #headList))]"
def CMP(s): return f"[#lessThanEqualsInteger [#unIData {s}] [#unIData [#headList dl]]]"
def close(s): return s
D=lambda G:f"(case [#unConstrData red] (\\ tag fields [open [open (\\ c {G})] (case tag red range)]))"
v={
 # a: both endings pick up (tag, fields) as waiting arguments
 "a":D(f"(case [#unConstrData c] (case tag (\\ kt ys _ (case [#equalsData poster [{S('kt','[#headList fields]')} ys]] #chooseList)) (\\ _ ys _ _ _ _ (case {CMP('[#headList ys]')} fields))))"),
 # b: y10's joint test: 'not the poster' for both, then the credential tag or the deadline
 "b":D(f"(case [#unConstrData c] (\\ kt ys (case [#equalsData poster [#headList ys]] (case (case tag kt {CMP('[#headList ys]')}) (case fields (\\ w _ _ [(\\ _ #chooseList) {S('tag','w')}]) (\\ _ _ _ fields))))))"),
 # c: three openings, the key and the start arrive under one name; the credential's tag has to be read again
 "c":f"(case [#unConstrData red] (\\ tag fields [open [open [open (\\ y _ _ (case tag (\\ e (case [#equalsData poster y] [{S('(case [#unConstrData (case [#unConstrData [#headList fields]] (@ _ #headList))] (@ kt _ kt))','[#headList fields]')} fields] )) (\\ _ _ _ (case {CMP('y')} fields))))]]] (case tag red range)]))".replace("@","\\")}
import sys
for k in "ab": open(f"candidates/y1/UNSAFE-sd-{k}.src","w").write(SH.replace("%B",M.replace("%R",v[k]))+"\n")
