"""hostile.py FILES: awards with a wrong tag, on transactions filled with everything a tag could land on"""
import sys; sys.path[:0]=["lab/r2","lab","candidates/x10"]
from witness import *
kk=C(0,h28(1)); V=value(A); pay=out(b,A)
def fill(t,**f):
    r=t.runs
    def runs():
        c=r()[0]; tx=list(c.v[1][0].v[1])
        for k,v in f.items(): tx[int(k[1:])]=v
        return [C(0,C(0,*tx),*c.v[1][1:])]
    t.runs=runs; return t
certs=L(C(0,kk,NONE),C(8,h28(1),I(5)),C(2,kk,C(0,h28(1)))); props=L(C(0,I(5),kk,C(6)))
S={}
for w,wn in ((b,"key"),(o,"script")):
  for tag in (0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,200,2**40,2**70):
    for first in (0,1):
      others=[(ref(9),out("poster",50*ADA))] if first else [wal]
      for ex in ((),(H,),(b,)):
        S[f"{wn} tag {tag} lock first {first} extra {len(ex)}{ex==(H,)}"]=fill(aw(w=w,red=C(tag,w,*ex),others=others),i5=certs,i13=props,i14=C(0,I(5)),i15=C(0,I(6)))
# the leftover field stands in the paid output's datum slot, Constr 1 [hash] or Constr 2 [datum] (W27's hole)
for w,wn in ((b,"key"),(o,"script")):
  for n,x in ((1,H),(2,D0)):
    for tag in (0,1,2,3):
      for first in (0,1):
        for ex in ((),(x,)):
          S[f"{wn} tag {tag} lock first {first} extra {len(ex)}, paid with datum slot {n}"]=fill(aw(w=w,red=C(tag,w,*ex),outs=[out(w,A,datum=C(n,x)),change],others=[(ref(9),out("poster",50*ADA))] if first else [wal]),i5=certs,i13=props,i14=C(0,I(5)),i15=C(0,I(6)))
fs=sys.argv[1:]; ps=[engine.Program(f) for f in fs]; bad={f:[] for f in fs}; ok=0
for n,t in S.items():
    r=REF.answer(t.runs()); ok+=r!=REF.answer(aw(red=C(7,b)).runs())
    for f,p in zip(fs,ps):
        if p.answer(t.runs())!=r: bad[f].append(n)
print(len(S),"cases, reference accepts",ok)
for f in fs: print(f,len(bad[f]),"differ",bad[f][:6])
