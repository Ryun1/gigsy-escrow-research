import sys
sys.path[:0]=['candidates/n2-product','lab']
import uplc,cost
from gen import firstpad
B=open('candidates/r2-super/found/12816-1739-hand.src').read()
def r(s,*ab):
    for a,b in zip(ab[::2],ab[1::2]):
        assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
    return s
V={}
FX=("search (\\ g raw _ [(\\ w (case [#unListData raw] [w w])) (\\ s h t (case [g h] (case t [s s]) unit))])",
    "fx (\\ q raw (case [#unListData raw] [q q])) search (\\ g [fx (\\ s h t (case [g h] (case t [s s]) (\\ _ unit)))])",
    "[(\\ w (case [#unListData ins] [w w])) (\\ s [u (\\ ref r","[fx (\\ s [u (\\ ref r")
def close(s): return r(s,"error cred)))]]))])]","error cred)))]]))]) ins]")
V['fx']=close(r(B,*FX))
PUSH=lambda s,hit,new:r(s,hit,new,"(\\ creator dl _ _","(\\ creator dl nil _","(\\ w rest ","(\\ w ","creator rest","creator nil",
 "(case (case [#tailList txr]","(case [#tailList txr]","(case r lov)]))]]) rest))))","(case r lov)]))]]))))","(case sg [search [#equalsData creator]])","[(case sg [search [#equalsData creator]]) unit]")
V['fxpush']=PUSH(V['fx'],"(\\ _ unit)","(\\ _ i i)")
if __name__=="__main__":
    for n,s in V.items():
        f=f'candidates/n2-product/x-{n}.src'; open(f,'w').write(s); t=uplc.parse(s); print(n,cost.score(t),'pad',firstpad(t))
