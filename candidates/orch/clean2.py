"""clean2.py: hand variants of the shared-search version: list each idea alone against the base."""
import sys,itertools; sys.path.insert(0,'lab'); sys.path.insert(0,'candidates/orch'); import uplc,cost,clean
o=dict(style="search",seq=0,order=("open","first","value","search"),e1=0,e2=0,e3=0,e4=0,e5=0)
B=clean.build(o)
def P(s):
    r=cost.score(uplc.parse(s)); return round(r['bytes']*44+r['mem']*.0577+r['cpu']*.0000721),r['bits'],round(r['steps'],1)
subs={
 # search ends by returning unit; signer list opened by data instead of a branch
 "sig via headList":("(case sg [search [#equalsData poster]])","[search [#equalsData poster] [#headList sg] sg]"),
 "txouts via case":("(case [#tailList txr] [search","(case (case txr (\\ _ x x)) [search"),
 "search eta":("(\\ g raw _ [(\\ w (case [#unListData raw] [w w])) (\\ s h t (case [g h] (case t [s s]) unit))])","(\\ g raw _ [(\\ w (case [#unListData raw] [w w])) (\\ s h t (case (case h g) (case t [s s]) unit))])"),
 "result false":("(case t [s s]) unit))])","(case t [s s]) unit))])"),
 "tail inside open":("(\\ s [open (\\ r res (case res [open [open (\\ lock _ money _ tl","(\\ s [open (\\ r res (case res [open [open (\\ lock _ money _ tl"),
}
print('base',P(B))
for k,(a,b) in subs.items():
    if B.count(a)!=1: print(k,'count',B.count(a)); continue
    try: print(k,P(B.replace(a,b)))
    except Exception as e: print(k,repr(e)[:80])
