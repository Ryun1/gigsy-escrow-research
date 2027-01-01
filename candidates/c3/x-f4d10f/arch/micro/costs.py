"""costs.py: every builtin's price from v3-costs.json through lab/r2/engine.py, in lovelace beyond its steps, for the sizes that occur here"""
import sys; sys.path[:0]=["lab/r2","lab"]
import engine as e
from engine import D,W,P,V,BI,MEM
def c(n,*a):
    e.C_[0]=0
    try: BI[n](*a)
    except e.Bad: return None
    m,x=e.C_[0]>>60,e.C_[0]&MEM-1; return m,x,m*.0577+x*.0000721
I=lambda n:D("I",n); B=lambda b:D("B",b); d=lambda t,*f:D("C",(t,list(f))); L=[I(1),I(2)]; big=B(b'1'*28); addr=d(0,d(0,big),d(1)); v=BI['unValueData'](D("M",[(B(b''),D("M",[(B(b''),I(2000000))]))]))
T=[('headList',L),('tailList',L),('dropList',0,L),('dropList',1,L),('dropList',2,L),('dropList',7,L),('dropList',8,L),('fstPair',P(I(1),I(1))),('sndPair',P(I(1),I(1))),('nullList',L),('chooseList',L,1,2),('ifThenElse',True,1,2),('chooseUnit',e.UNIT,1),('mkCons',I(1),L),
('unConstrData',d(0)),('unMapData',D("M",[])),('unListData',D("L",[])),('unIData',I(1)),('unBData',B(b'')),('iData',1),('bData',b''),('listData',L),('constrData',0,L),('chooseData',I(1),1,2,3,4,5),
('equalsData',big,big),('equalsData',big,addr),('equalsData',addr,addr),('equalsData',I(0),addr),('equalsByteString',b'1'*28,b'1'*28),('equalsByteString',b'1'*32,b'1'*32),('equalsByteString',b'1'*28,b'1'*32),('equalsByteString',b'',b''),
('equalsInteger',1,1),('lessThanInteger',1,2),('lessThanEqualsInteger',1,2),('equalsInteger',0,1<<65),('lessThanInteger',0,1<<65),('lessThanInteger',1<<64,1<<65),('subtractInteger',1,1),('addInteger',1,1),('multiplyInteger',1,1),('lessThanByteString',b'1'*28,b'1'*28),('lessThanEqualsByteString',b'1'*28,b'1'*28),
('quotientInteger',1,1),('divideInteger',1,1),('modInteger',1,1),('remainderInteger',1,1),
('unValueData',D("M",[(B(b''),D("M",[(B(b''),I(2000000))]))])),('unValueData',D("M",[(B(b''),D("M",[(B(b''),I(2000000))])),(big,D("M",[(B(b'tok'),I(1))]))])),('lookupCoin',b'',b'',v),('valueContains',v,v),('valueData',v),
('sha2_256',b'1'*32),('sha2_256',b'1'*3),('blake2b_256',b'1'*3),('lengthOfByteString',b''),('indexByteString',b'a',0),('serialiseData',big),('mkNilData',e.UNIT),('mkPairData',I(1),I(1))]
for t in T:
    r=c(*t); print(f"{t[0]:26}{str([getattr(x,'size',x) if not isinstance(x,(list,tuple)) else 'list' for x in t[1:]])[:46]:48}", r and f"mem {r[0]:5} cpu {r[1]:8}  {r[2]:8.3f}")
print("step",100*.0577+16000*.0000721)
