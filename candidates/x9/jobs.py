import sys; sys.path.insert(0,'candidates/x9')
from tacit import *
h=h28; ST=C(0,C(0,C(0,h(7))))
def V(*xs): return [mk(x) for x in xs]
OPEN=(12,[fn('open')]); FIRST=(12,[fn('first')]); SEARCH=(12,[fn('search')])
def sc(n,**k):
    r={a:(12,b) for a,b in k.items()}
    for a,f in (('open1','open'),('first2','first'),('search3','search')): r[a]=(12,[fn(f)]*n)
    return r
def acc(ok):
    """ok: 1 good, 0 bad. 'strict': bad fails, good doesn't. 'caseable': bad and good can be told apart by one case (list empty/not, bool, small int)"""
    def branch(i):
        o=OBJ[i]
        if not i: return -1
        if o.__class__ in(list,tuple): return 0 if o else 1
        if o.__class__ in(bool,int): return int(o) if 0<=o<3 else -1
        return 9
    def g(v):
        good=[v[i] for i in range(len(v)) if ok[i]]; bad=[v[i] for i in range(len(v)) if not ok[i]]
        if 0 in good: return None
        if not any(bad): return 'strict'
        a={branch(i) for i in good}; b={branch(i) for i in bad}
        if len(a)==1 and not a&b and not a&{-1,9}  and 9 not in b: return 'caseable'
    return g
def val(want):
    w=tuple(mk(x) if x is not None else 0 for x in want)
    return lambda v: 'value' if v==w else None
def cap(want):  # don't care where None
    w=[mk(x) if x is not None else None for x in want]
    return lambda v: 'value' if all(b is None or a==b for a,b in zip(v,w)) else None
J={}
keys=[C(0,key(2),NONE),C(0,key(1),ST),C(0,scr(9),NONE),C(0,scr(1),ST),C(0,key(3),ST)]; po=[h(1)]*5
J['winkey']=(sc(5,w=V(*keys),poster=V(*po)),acc([1,0,0,0,1]))
J['key']=(sc(5,w=V(*keys)),val([h(2),h(1),None,None,h(3)]))
r1=C(1,ref(5)); r2=C(1,ref(6)); a=C(0,keys[0]); b=C(1)
rds=[M((r1,a)),M((r1,a),(r2,b)),M((r2,b)),M((r1,a),(r2,b),(C(0,h(9)),a))]
J['onered']=(sc(4,rd=V(*rds)),acc([1,0,1,0]))
fl=[[keys[0]],[keys[0],b],[],[keys[1]],[keys[1],a,b]]
J['onefield']=(sc(5,fields=V(*fl)),acc([1,0,0,1,0]))
J['onefieldw']=(sc(5,fields=V(*fl)),val([keys[0],None,None,keys[1],None]))
# one redeemer and one field together
J['onered_onefield']=(sc(5,rd=V(rds[0],rds[0],rds[1],rds[2],rds[1]),fields=V(fl[0],fl[1],fl[0],fl[3],fl[4])),acc([1,0,0,1,0]))
J['onered_tail']=(sc(5,rd=V(rds[0],rds[0],rds[1],rds[2],rds[1]),ftail=V([],[a],[],[],[b])),acc([1,0,0,1,0]))
J['onered_tag']=(sc(5,rd=V(rds[0],rds[0],rds[1],rds[2],rds[1]),tag=V(0,1,0,0,2)),acc([1,0,0,1,0]))
J['tag0']=(sc(4,tag=V(0,1,2,7)),acc([1,0,0,0]))
J['tag1']=(sc(4,tag=V(0,1,2,7)),acc([0,1,0,0]))
def rn(lo): return C(0,C(0,lo,C(1)),C(0,C(2),C(1)))
F1=lambda t:C(1,I(t)); rs=[rn(F1(999)),rn(F1(1000)),rn(F1(1001)),rn(C(0)),rn(F1(5000))]; dl=[I(1000)]
J['start']=(sc(5,range=V(*rs)),val([999,1000,1001,None,5000]))
J['startD']=(sc(5,range=V(*rs)),val([I(999),I(1000),I(1001),None,I(5000)]))
J['late']=(sc(5,t=V(I(999),I(1000),I(1001),I(5000),I(3)),dl=V(*[[I(1000)]]*4,[I(2)])),acc([0,0,1,1,1]))
J['late_range']=(sc(5,range=V(*rs),dl=V(*[[I(1000)]]*5)),acc([0,0,1,0,1]))
J['late_tag']=(sc(6,s=V(999,1001,1001,1000,2000,1001),d=V(*[1000]*6),tag=V(1,1,0,1,1,2)),acc([0,1,0,0,1,0]))
O=lambda ad,n,d=UNIT0,s=NONE:C(0,ad,value(n),d,s)
oo=[O(addr('contract'),5,C(2,I(1))),O(addr('contract'),6),O(keys[0],7),O(addr('contract'),8)]
ii=[C(0,ref(5),oo[0]),C(0,ref(6),oo[1]),C(0,ref(7),oo[2]),C(0,ref(8),oo[3])]
own=[ref(5),ref(6),ref(5),ref(6)]
J['ownin']=(sc(4,i=V(*ii),own=V(*own)),cap([None]*4))
J['ownin']=(J['ownin'][0],acc([1,1,0,0]))
J['ownres']=(sc(4,r=V(*[x.v[1][0] for x in ii]),res=V(*[[x] for x in oo]),own=V(*own)),lambda v,w=(mk(oo[0]),mk(oo[1])),f=mk(False):'value' if v[:2]==w and v[2:]==(f,f) else None)
TXR=[[L(I(1)),L(I(20+i)),I(3),M(),L(),M(),rs[i],L(h(1),h(4+i)),rds[i],M()] for i in range(4)]
J['outs']=(sc(4,txr=V(*TXR)),val([L(I(20+i)) for i in range(4)]))
J['range']=(sc(4,txr=V(*TXR)),val([rs[i] for i in range(4)]))
J['from6']=(sc(4,txr=V(*TXR)),val([x[6:] for x in TXR]))
J['sigrest']=(sc(4,g=V(*[x[7:] for x in TXR]),poster=V(h(1),h(1),h(9),h(7))),lambda v,w=(mk(rds[0]),mk(rds[1])):None if v[2] or v[3]!=mk(rds[3]) else 'value' if v[:2]==w else None)
J['signed']=(sc(4,g=V(*[x[7:] for x in TXR]),poster=V(h(1),h(1),h(9),h(7))),acc([1,1,0,1]))
TA=[C(0),C(1)]; mon=[[value(5),C(2,I(1)),NONE],[value(6),C(0),C(0,h(9))],[value(7),C(0),NONE]]; ws=[keys[0],keys[4],keys[3]]
S7=sc(3,w=V(*ws),money=V(*mon),tag=V(0,0,1)); S7['CONST']=(26+56,V(L(*TA))*3)
J['pay']=(S7,val([C(0,ws[0],mon[0][0],*TA),C(0,ws[1],mon[1][0],*TA),C(1,ws[2],mon[2][0],*TA)]))
S8=sc(3,rest=V(*[[m[0],*TA] for m in mon]),w=V(*ws),tag=V(0,0,1)); J['paytail']=(sc(3,money=V(*mon),c=V(TA,TA,TA)),val([[m[0],*TA] for m in mon]))
J['end']=(sc(6,x=V([],[a],1,0,[a,b],2)),lambda v,u=mk(UNIT):'value' if v==(u,0,u,0,0,0) else None)
J['end2']=(sc(6,x=V([],[a],1,0,[a,b],2)),lambda v,u=mk(UNIT):'value2' if v[0]==u and v[2]==u and not v[1] and not v[3] else None)
# redeemer: award gives something holding w, refund something else, the rest fail
rr=[C(0,keys[0]),C(0,keys[1]),C(1),C(0),C(1,keys[0]),C(2),C(0,keys[0],b)]
J['redkind']=(sc(7,red=V(*rr)),lambda v:'told apart' if v[0] and v[1] and v[2] and v[0]!=v[1] and v[2] not in v[:2] and not any(v[3:]) else None)
J['redrefund']=(sc(7,red=V(*rr)),acc([0,0,1,0,0,0,0]))
J['redaward']=(sc(7,red=V(*rr)),acc([1,1,0,0,0,0,0]))
J['redaward_w']=(sc(7,red=V(*rr)),val([keys[0],keys[1],None,None,None,None,None]))
J['field_key']=(sc(6,fields=V([keys[0]],[keys[0],b],[keys[1]],[keys[2]],[keys[4]],[keys[1],b]),poster=V(*[h(1)]*6)),acc([1,0,0,0,1,0]))
J['key_sig']=(sc(5,k=V(h(2),h(1),h(2),h(1),h(3)),poster=V(*[h(1)]*5),sigs=V(L(h(1)),L(h(1)),L(h(2)),L(h(2)),L(h(4),h(1)))),acc([1,0,0,0,1]))
if __name__=='__main__':
    n=sys.argv[1]; m=int(sys.argv[2]) if len(sys.argv)>2 else 60; s=int(sys.argv[3]) if len(sys.argv)>3 else 60
    for x in n.split(','):
        print('==',x,flush=True); search(*J[x],maxb=m,secs=s)
