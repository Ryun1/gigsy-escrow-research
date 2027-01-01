"""parts.py: step 1. Each piece of d6b's payment replaced by the value it has in the scored award, as a constant: what goes is the piece's own bits and run, less the one step (6.92) a constant takes."""
import sys; sys.path[:0]=['/Users/xxxx/auto-research/gigsy-escrow-research/candidates/c3/x-c05188/fractions']
import price as p, uplc, engine
D=engine.D
src=(p.H.parent/'e-pairs/d6b.src').read_text(); ctx=p.scored('escrow')
IT=r"[O (\ r res (case [#equalsData r own] false (constr 1 res)))]"; OUT=r"[W "+IT+" ins]"; V=r"[O (\ _ #headList) "+OUT+"]"
ND="[#constrData kt ex]"; EXP=r"[#constrData kt [#mkCons w [#mkCons "+V+" [#mkCons "+ND+" closed]]]]"
C=r"(case [#unConstrData w] (\ _ #headList))"; OUTS=r"(case tx (\ _ #headList))"
def swap(t,v):
    if t==("con","data","MARK"): return ("con","data",v)
    if isinstance(t,tuple): return tuple(swap(x,v) for x in t)
    if isinstance(t,list): return [swap(x,v) for x in t]
    return t
def run(t,r):
    f=engine.comp(t); s=0
    for c in ctx[r]:
        x=engine.run(f,c); assert x is not None; m,u=engine.units(x); s+=.0577*m+.0000721*u
    return s
def fld(d,*ks):
    for k in ks: d=d.v[1][k] if d.k=='C' else d.v[k]
    return d
a=ctx[0][0]; F=lambda d,*k: d if not k else F((d.v[1] if d.k=='C' else d.v)[k[0]],*k[1:])
own=F(a,2,0); inp=next(i for i in F(a,0,0).v if F(i,0)==own); w=F(a,1,0)
v=F(inp,1,1); nd=D('C',(0,[])); exp=D('C',(0,[w,v,nd,D('C',(1,[]))]))
rows=[('own output, by its search',OUT,F(inp,1)),('own value (the search and the second field)',V,v),('"no datum", proves nothing after the winner',ND,nd),
 ('expected output, all of the above',EXP,exp),('winner\'s credential from the address',C,F(w,0)),('list of outputs',OUTS,F(a,0,2))]
base=uplc.parse(src); b0=p.real(base); r0=run(base,0)
if __name__=='__main__':
    print(f"{'d6b':45s} {b0+24} bits, award {r0:.1f}, refund {run(base,1):.1f}")
    for n,s,val in rows:
        assert src.count(s)==1,n; t=swap(uplc.parse(src.replace(s,"(data MARK)")),val)
        print(f"{n:45s} {p.real(base)-p.real(uplc.parse(src.replace(s,'unit')))+14:4d} bits, {r0-run(t,0)+6.92:7.1f}")
    # the comparison with the outputs and the way to the key
    pay=r"[W [#equalsData "+EXP+"] "+OUTS+"]"; t=uplc.parse(src.replace(pay,"#headList")); print(f"{'payment whole (search, expected, outputs)':45s} {b0-p.real(t)+19:4d} bits, {r0-run(t,0)+6.92:7.1f}")
