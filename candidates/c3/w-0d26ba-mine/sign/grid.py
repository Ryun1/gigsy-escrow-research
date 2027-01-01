"""owner and secret: every part seen in a rival's entry, swapped into ours, all combinations. Writes owner/*.src, secret/*.src"""
import itertools,pathlib
H=pathlib.Path(__file__).parent
(H/'owner').mkdir(exist_ok=True);(H/'secret').mkdir(exist_ok=True)
CTX={'drop':"(\\ c (case (case [#unConstrData c] #dropList) (\\ tx rest {})))",      # quant, Ennyw, wilco, ours
     'lam':"(\\ c (case [#unConstrData c] (\\ t0 fs (case fs (\\ tx rest {})))))"}   # ramosn
INFO="(case [#unConstrData (case rest (\\ t #headList))] #dropList)"
K="(case [#unConstrData {}] (\\ t #headList))"
SIG="[#unListData [#headList (case [#unConstrData tx] (\\ t [#dropList 8]))]]"
def owner(ctx,dat,tie,loop,eat):
    d="d" if dat=='out' else f"[#headList {INFO}]"
    key=K.format(d); u="(\\ _ unit)" if eat else "unit"
    step={'r':f"(\\ s x r (case [#equalsData x {key}] (case r [s s]) {u}))",            # quant, wilco, ours
          'tail':f"(\\ s x (case [#equalsData x {key}] (\\ r (case r [s s])) (\\ _ {u})))"}[loop]  # ramosn
    body={'around':f"[(\\ g (case {SIG} [g g])) {step}]",'inside':f"(case {SIG} [(\\ g [g g]) {step}])"}[tie]
    if dat=='out': body=f"(case {INFO} (\\ d {'' if eat else 'n '}{body}))"
    return CTX[ctx].format(body)
for a in itertools.product(CTX,('out','in'),('around','inside'),('r','tail'),(0,1)):
    if a[1]=='in' and a[4]: continue
    (H/'owner'/('-'.join(map(str,a))+'.src')).write_text(owner(*a)+'\n')
# secret: way to info, way to option, way to datum, end inside or outside
W="[#sha2_256 [#unBData r]]"
def secret(tag,i,o,h,end):
    C={'any':"(case [#unConstrData c] (\\ _ #tailList))",'case':"(case [#unConstrData c] (\\ t (case t #tailList)))"}[tag]
    I={'head':"[#headList i]",'case':"(case i (\\ a b a))"}[i]
    O={'drop':f"(case [#unConstrData {I}] #dropList)",'case':f"(case [#unConstrData {I}] (\\ t (case t error #tailList)))"}[o]
    D={'head':"[#unBData (case [#unConstrData [#headList %s]] (\\ _ #headList))]"%O,'drop':"[#unBData [#headList (case [#unConstrData [#headList %s]] #dropList)]]"%O,
       'bind':"(case %s (\\ a b [#unBData (case [#unConstrData a] (\\ _ #headList))]))"%O}[h]
    e=f"[#equalsByteString {W} {D}]"
    return f"(\\ c (case {C} (\\ r i (case {e} error unit))))" if end=='in' else f"(\\ c (case (case {C} (\\ r i {e})) error unit))"
for a in itertools.product(('any','case'),('head','case'),('drop','case'),('head','drop','bind'),('in','out')):
    (H/'secret'/('-'.join(a)+'.src')).write_text(secret(*a)+'\n')
# iamwilco's: the option by case around the check, info by case (no padding)
Z="(case [#equalsByteString %s [#unBData (case [#unConstrData o] (\\ _ #headList))]] error unit)"%W
(H/'secret'/'wilco-nopad.src').write_text("(\\ c (case (case [#unConstrData c] (\\ _ #tailList)) (\\ r i (case i (\\ info n (case (case [#unConstrData info] #dropList) (\\ o m "+Z+")))))))\n")
(H/'secret'/'wilco-info-head.src').write_text("(\\ c (case (case [#unConstrData c] (\\ _ #tailList)) (\\ r i (case (case [#unConstrData [#headList i]] #dropList) (\\ o m "+Z+")))))\n")
