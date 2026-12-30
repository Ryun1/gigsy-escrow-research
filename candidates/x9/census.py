"""which builtins survive as a branch / continuation / hit, bare or with one argument supplied"""
import sys; sys.path.insert(0,'candidates/x9')
from tacit import *
key2=C(0,h28(1)); d=I(7); m=[(d,d)]
W1={'i':mk(0),'b':mk(b'\1'),'o':mk(False),'u':mk(UNIT),'l':mk([d]),'d':mk(key2),'p':mk(P(d,d))}
W1['s']=mk('x'); W1['v']=0
shapes={'(tag, fields) unConstrData':[(1,[key2,d]),(0,[key2]),(1,[])],'(Data, list) list / open':[(key2,[d]),(key2,[]),(d,[d,d])],'(Data, Data) map entry':[(key2,key2),(key2,d)],'(pair, pairs) map':[(P(d,d),()),(P(d,d),(P(d,d),))],
 '(list) leftover, hit':[([key2],),([],),([d,d],)],'(pairs) leftover':[((),),((P(d,d),),)],'(Data) leftover, hit':[(key2,),(d,)]}
def res(f,args):
    for a in args: f=ap(f,mk(a))
    if not f: return 'fail'
    o=OBJ[f]
    if o.__class__ is Fn: return f"waits for {len(SIG[o.t[1]])-len(o.t)+2}"
    return {'l':'list','d':'Data','o':str(o),'i':'int','p':'pair','s':'str','b':'bytes'}.get(ty(o),ty(o)) if ty(o)!='l' else f'list{len(o)}'
for n,l in shapes.items():
    print('##',n)
    for b in SIG:
        r=[res(fn('B',b),a) for a in l]
        if set(r)!={'fail'}: print('  bare',b,r)
        s=SIG[b]
        if len(s)>1:
            for x in ([W1[s[0]]] if s[0]!='*' else [W1['d']]):
                g=ap(fn('B',b),x); r=[res(g,a) for a in l]
                if set(r)!={'fail'}: print(f'  [{b} {s[0]}]',r)
