"""Each contract as a template: what it reads, and the fixed code round it. tags: records that aren't Constr 0. guard: () = the purpose must be proved by dropping its tag."""
TAGS = {(2,): 1, (0, 7, 0, 0): 1, ('y', 2): 2}
SPEND = ((2,),)
T = {}
T['secret'] = dict(guard=SPEND, src="(\\ c (SEG 1 (ctx c) (case [#equalsByteString [#sha2_256 [#unBData @1]] [#unBData @2.1.0]] error unit)))")
T['owner'] = dict(guard=SPEND, src="""(\\ c (SEG 1 (ctx c) [(\\ f [f f [#unListData @0.8]]) (\\ s l (case l (\\ x (SEG k () (case [#equalsData x @2.1.0] [s s] (\\ _ unit))))))]))""")
T['time-lock'] = dict(guard=(), src="""(\\ c (SEG 1 (ctx c) (case [#lessThanInteger [#unIData @0.7.0.0.0] [#unIData @2.1.0.1]]
  [(\\ f [f f [#unListData @0.8]]) (\\ s l (case l (\\ x (SEG k () (case [#equalsData x @2.1.0.0] [s s] (\\ _ unit))))))])))""")
T['two-of-three'] = dict(guard=SPEND, src="""(\\ c (SEG 1 (ctx c) (case [#unListData @2.1.0] (\\ a r (case r (\\ b q
  [(\\ f [f f [f f (\\ _ unit)] [#unListData @0.8]]) (\\ s k l (case l (\\ x (case [(\\ e (case [e a] (case [e b] [e [@hd q]] true) true)) [#equalsData x]] [s s k] k))))]))))))""")
T['shop'] = dict(guard=(), src="""(\\ c (SEG 1 (ctx c) (case [@tl [#unMapData @0.9]] error [(\\ f [f f [#unListData @0.2]]) (\\ s l (case l (\\ x (case
  (SEG k (x x) (case [#equalsData @x.0 @2.1.0.0] false (SEG m () [#lessThanEqualsInteger [#unIData @2.1.0.1] (case [@hd (case [@hd [#unMapData @x.1]] (\\ _ #unMapData))] (\\ _ #unIData))])))
  [s s] (\\ _ unit)))))])))""")
T['swap'] = dict(guard=(), src="""(\\ c (SEG 1 (ctx c) (case [@tl [#unMapData @0.9]] error [(\\ f [f f [#unListData @0.2]]) (\\ s l (case l (\\ x (case
  (SEG k (x x) (case [#equalsData @x.0 @2.1.0.0] false (SEG m () [#lessThanEqualsInteger [#unIData @2.1.0.3] [#lookupCoin [#unBData @2.1.0.1] [#unBData @2.1.0.2] [#unValueData @x.1]]])))
  [s s] (\\ _ unit)))))])))""")
# own input first, then every output; the ends as in best-10497
T['counter'] = dict(guard=(), src="""(\\ c [(\\ z (SEG 1 (ctx c) (case [@tl [#unMapData @0.9]] (\\ _ _ error) [z (\\ s l (case l (\\ x r (SEG k (x x) (case [#equalsData @x.0 @2.0] [z s r]
  (SEG m () [z (\\ s l (case l (\\ y (SEG n (y y) [z (case [#equalsData @y.0 @x.1.0] s (SEG m () (case [#equalsData @y.1 @x.1.1] error
     (case [#equalsData @y.2 [#constrData 2 [#mkCons [#iData [#addInteger @=1 [#unIData @2.1.0]]] nil]]] error (\\ s l (case l (\\ q (SEG o (q q) (case [#equalsData @q.0 @x.1.0] [z s]))) unit))))))])))) [#unListData @0.2]]))))))
  [#unListData @0.0]]))) (\\ w [w w])])""")
# ---- second generation: the loop is entered through a case on the list itself, (case L [W (\ s x l (case TEST (case l [s s]) HIT))]), 2 bits and 4 steps under the usual one
W = "(\\ f [f f])"
def find(L, test, hit, x="x"): return f"(case {L} [{W} (\\ s {x} l (SEG k ({x} {x}) (case {test} (case l [s s]) {hit})))])"
OLD = dict(T)
T['owner'] = dict(guard=SPEND, src="(\\ c (SEG 1 (ctx c) " + find("[#unListData @0.8]", "[#equalsData x @2.1.0]", "unit") + "))")
LATE = "[#lessThanInteger [#unIData @0.7.0.0.0] [#unIData @2.1.0.1]]"
T['time-lock'] = dict(guard=(), src=f"(\\ c (SEG 1 (ctx c) (case {LATE} " + find("[#unListData @0.8]", "[#equalsData x @2.1.0.0]", "unit") + ")))")
T['time-lock:in'] = dict(guard=(), src="(\\ c (SEG 1 (ctx c) " + find("[#unListData @0.8]", "[#equalsData x @2.1.0.0]", f"(SEG m () (case {LATE} unit))") + "))")
ADA = "(case [@hd (case [@hd [#unMapData @x.1]] (\\ _ #unMapData))] (\\ _ #unIData))"
COIN = "[#lookupCoin [#unBData @2.1.0.1] [#unBData @2.1.0.2] [#unValueData @x.1]]"
def pay(price, much): return find("[#unListData @0.2]", f"(case [#equalsData @x.0 @2.1.0.0] false (SEG m () [#lessThanEqualsInteger [#unIData {price}] {much}]))", "unit")
def pay2(price, much, end): return find("[#unListData @0.2]", f"(case [#equalsData @x.0 @2.1.0.0] false (SEG m () [#lessThanEqualsInteger [#unIData {price}] {much}]))", end)
for n, p, m in (('shop', '@2.1.0.1', ADA), ('swap', '@2.1.0.3', COIN)):
    T[n] = dict(guard=(), src=f"(\\ c (SEG 1 (ctx c) (case [@tl [#unMapData @0.9]] error {pay(p, m)})))")
    T[n + ':in'] = dict(guard=(), src=f"(\\ c (SEG 1 (ctx c) {pay2(p, m, '(SEG m () (case [@tl [#unMapData @0.9]] error unit))')}))")
# ---- third generation: the loop's own element and the context may go straight to an opener; ADA by lookupCoin; what's left can be handed back
T['owner'] = dict(guard=SPEND, src="(SEGL 1 (ctx c) (_) (case [#unListData @0.8] [(\\ f [f f]) (\\ s x l (SEG k () (case [#equalsData x @2.1.0] (case l [s s]) unit)))]))")
LOOPF = "(\\ f [f f])"
def pays(end, price, much, left=None):
    t = f"(case [#equalsData @x.0 @2.1.0.0] false (SEG m () [#lessThanEqualsInteger [#unIData {price}] {much}]))"
    return f"(case [#unListData @0.2] [{LOOPF} (\\ s (SEGL k (x x) (_ l) (case {t} (case l [s s]) {end})))])"
LADA = "[#lookupCoin $ $ [#unValueData @x.1]]"
ONE = "(case [@tl [#unMapData @0.9]] error unit)"
for n, p, m in (('shop', '@2.1.0.1', LADA), ('swap', '@2.1.0.3', COIN)):
    T[n] = dict(guard=(), src=f"(SEGL 1 (ctx c) (_) {pays('(SEG m () ' + ONE + ')', p, m)})")
    T[n + ':left'] = dict(like=n, guard=(), src=f"(SEGL 1 (ctx c) (_) (case [@tl [#unMapData [@hd (SEG 1 () {pays('@>0:9', p, m)})]]] error unit))")
# ---- the escrow, Round 2's layout, every field as a goal. A: award, R: refund, each half the scored transactions
SEARCH = "(\\ test raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [test h] (case t [s s]) #headList))]))"
OUTPUT = "[#constrData kt [#mkCons [#headList fields] [#mkCons [@open (\\ _ #headList) [search [@open (\\ r res (case [#equalsData r @2.0] false (constr 1 res)))] @0.0]] [#mkCons [#constrData tag @/2.1:1] @/0.7.0:1]]]]"
AWARD = f"(SEG a () [@open (\\ c _ (case [#equalsData @2.1.0.0 (case [#unConstrData c] (\\ kt [search [#equalsData {OUTPUT}] @0.2]))] #chooseList))])"
REFUND = "(SEG r () (\\ _ [@open (\\ s _ (case [#lessThanEqualsInteger [#unIData s] [#unIData @2.1.0.1]] tag))]))"
T['escrow'] = dict(guard=(), given=dict(a=.5, r=.5), src=f"""[(\\ search (SEGL 1 (ctx c) (_) (case [(case [#unMapData (case @/0:8 [search [#equalsData @2.1.0.0]])] (\\ _
  (case [#unConstrData @1] (\\ tag fields (case fields {AWARD} {REFUND}))))) @0.7.0.0] error unit))) {SEARCH}]""")
# ---- the counter as a search that hands back its own hit handler at the end of the list (S_sa, ct3)
SRCH = "(\\ key k [(\\ p [p p]) (\\ s l (case l [@open (\\ a b (case [#equalsData a key] [s s] (case b k)))] k))])"
NUM = "[@open (\\ n _ _ [#unIData n])]"
def count(ONE, end, n1="(case d num)", n2="(case @/2:1 num)"):
    b = f"[search @2.0 (SEGL u (o o) (_ _ _) [(\\ sa [sa (\\ v d (case [#equalsData v @o.1] error (case [#subtractInteger {n1} {n2}] error [sa {end}]))) [#unListData @0.2]]) [search @o.0]]) [#unListData @0.0]]"
    return ONE(b)
IN = lambda b: f"(SEGL 1 (ctx c) (_) (case [@tl [#unMapData @0.9]] error {b}))"
LEFT = lambda b: f"(SEGL 1 (ctx c) (_) (case [@tl [#unMapData [@hd (SEG 1 () {b})]]] error unit))"
def cwrap(body, num=True):
    s = f"[(\\ search {body}) {SRCH}]"
    s = f"[(\\ num {s}) {NUM}]" if num else s
    return s
G1 = dict(u=1)
T['counter:in'] = dict(guard=(), given=G1, src=cwrap(count(IN, 'unit')))
T['counter:left'] = dict(guard=(), given=G1, src=cwrap(count(LEFT, '@>0:9')))
N1 = "(case d [@open (\\ n _ _ [#unIData n])])"
T['counter:in2'] = dict(guard=(), given=G1, src=cwrap(count(IN, 'unit', N1, "[#unIData @2.1.0]"), False))
T['counter:left2'] = dict(guard=(), given=G1, src=cwrap(count(LEFT, '@>0:9', N1, "[#unIData @2.1.0]"), False))
# time-lock as in best-4996: the time is read first, and the signers' list that waits behind it goes to headList once it has passed. Self last.
def tlock(sig): return f"(SEGL 1 (ctx c) (_) [(\\ s [(case [#unListData {sig}] s) s]) (\\ x r s (SEG k () (case [#equalsData x @2.1.0.0] [(case r s) s] unit)))])"
T['time-lock:left'] = dict(guard=(), given=dict(k=1), src=tlock("(SEG 1 () (case [#lessThanInteger [#unIData @0.7.0.0.0] [#unIData @2.1.0.1]] @>D0:8))"))
T['time-lock:last'] = dict(guard=(), given=dict(k=1), src=tlock("@0.8").replace("[(case [#unL", f"(case {LATE} [(case [#unL").replace("s) s])", "s) s]))"))
T['owner:once'] = dict(guard=SPEND, given=dict(k=9), src=T['owner']['src'])        # weighed as if nine signers were read, as big batches need
