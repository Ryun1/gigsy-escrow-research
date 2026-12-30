"""Variants of the record by text substitution: python3 v.py"""
import sys; sys.path[:0]=['lab']
import uplc,cost
B=open('candidates/gigsy-217.src').read()
def p(n,s):
    try: t=uplc.parse(s); r=cost.score(t); ex=r['mem']*.0577+r['cpu']*.0000721; print(f"{n:34} {r['award']} bits {r['bits']} steps {r['steps']:.1f} exec {ex:.0f}  smooth {r['bits']*5.5+ex+16*5.5:.0f}")
    except Exception as e: print(n,'FAIL',type(e).__name__,e)
def r(s,*ab):
    for a,b in zip(ab[::2],ab[1::2]):
        assert a in s,a; s=s.replace(a,b)
    return s
if __name__=="__main__":
    p('record',B)
    HD=r(B,"(let (f0 (\\ x (case [#unConstrData x] (\\ _ #headList))) f1 (\\ x [#headList","(let (hd #headList f0 (\\ x (case [#unConstrData x] (\\ _ hd))) f1 (\\ x [hd")
    p('hd let',HD)
    p('hd as param',r(B,"(let (f0 (\\ x (case [#unConstrData x] (\\ _ #headList))) f1 (\\ x [#headList","(let (hd #headList f0 (\\ x (case [#unConstrData x] (\\ _ hd))) f1 (\\ x [#headList"))
