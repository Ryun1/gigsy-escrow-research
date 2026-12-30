import sys; sys.path.insert(0,'candidates/x9')
from jobs import *
A='dropList headList tailList nullList unConstrData constrData equalsData mkCons chooseList ifThenElse listData'.split()
X={'key':A[:7]+['mkCons'],'winkey':A[:7],'field_key':A[:7],'late_range':'unConstrData unIData headList dropList lessThanEqualsInteger lessThanInteger'.split(),
 'start':'unConstrData unIData headList dropList'.split(),'ownres':['equalsData','headList','unConstrData','ifThenElse'],'redkind':'unConstrData dropList headList tailList equalsData constrData chooseList'.split(),
 'redrefund':'unConstrData dropList equalsData constrData nullList chooseList tailList'.split(),'onered_onefield':'unMapData tailList headList dropList nullList chooseList mkCons equalsData listData mapData'.split(),
 'onered_tail':'unMapData tailList headList nullList chooseList mkCons dropList ifThenElse'.split(),'pay':'constrData mkCons headList listData'.split(),'late_tag':'lessThanInteger lessThanEqualsInteger subtractInteger equalsInteger ifThenElse dropList constrData'.split(),
 'from6':'dropList tailList headList nullList'.split(),'range':'dropList tailList headList'.split(),'key_sig':['equalsData','unListData','headList','mkCons','listData']}
print('atoms per job as in deep.py; plus the four combinators and constants')
for x in sys.argv[2:]:
    print('==',x,flush=True); sc_,g=J[x]
    if x=='from6' or x=='range': sc_=dict(sc_); sc_['6']=(18,V(*[6]*4))
    search(sc_,g,maxb=125,secs=float(sys.argv[1]),show=2,only=X[x])
