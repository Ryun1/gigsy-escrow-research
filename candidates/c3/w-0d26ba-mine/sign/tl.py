"""time-lock 4,996 with the rivals' parts: ramosn's opening of a record by two lambdas, the other order of the outer lambda, quant's loop, iamwilco's openers"""
import pathlib; H=pathlib.Path(__file__).parent/'time-lock'
G="(\\ p [#unConstrData (case p (\\ _ #headList))])"
def op(P,names,B,two): return f"(case {P} (\\ t fs (case fs (\\ {names} {B}))))" if two else f"(case (case {P} #dropList) (\\ {names} {B}))"
SIG="[#unListData (case (case [#unConstrData tx] (\\ _ [#dropList 7])) (\\ range (case [#lessThanInteger [#unIData (case [g [g [#unConstrData range]]] (\\ _ #headList))] [#unIData OPENS]] #headList)))]"
LOOPS={'last':"[(\\ s [(case SIG s) s]) (\\ x r s (case [#equalsData x owner] [(case r s) s] unit))]",'quant':"(case SIG [(\\ s [s s]) (\\ s x r (case [#equalsData x owner] (case r [s s]) unit))])",
 'tail':"(case SIG [(\\ s [s s]) (\\ s x (case [#equalsData x owner] (\\ r (case r [s s])) (\\ _ unit)))])"}
DAT="[g (case [g r4] (\\ _ g))]"
for a in (0,1):
  for b in (0,1):
    for l in LOOPS:
      for o in ('in','out'):
        for e in ('head','case'):
          L=LOOPS[l].replace('SIG',SIG).replace('OPENS','[#headList r9]' if e=='head' else 'o')
          if e=='case': L=f"(case r9 (\\ o n {L}))"
          B=op("[#unConstrData c]","tx r4",op(DAT,"owner r9",L,b),a)
          p=f"(\\ c [(\\ g {B}) {G}])" if o=='in' else f"[(\\ g c {B}) {G}]"
          (H/f"ctx{a}-dat{b}-{l}-{o}-{e}.src").write_text(p+'\n')
