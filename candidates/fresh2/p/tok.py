# token census of a .src file in this folder (bits per kind, by the brief's table)
import sys,re,collections
s=open(sys.argv[1]).read()
t=re.findall(r'\(data [0-9a-f]+\)|[()\[\]]|[^\s()\[\]]+',s)
i=0;C=collections.Counter()
def p():
    global i
    x=t[i];i+=1
    if x=='[':
        n=0
        while t[i]!=']': p();n+=1
        i+=1; C['app']+=n-1; return
    if x=='(':
        h=t[i];i+=1
        if h=='\\':
            while t[i] not in '([' and t[i+1]!=')': C['lam']+=1;i+=1
            p()
        elif h=='let':
            i+=1
            while t[i]!=')': i+=1;C['lam']+=1;C['app']+=1;p()
            i+=1;p()
        elif h=='case':
            p();n=0
            while t[i]!=')': p();n+=1
            C['case']+=1;C['branch']+=n
        elif h=='constr':
            i+=1;n=0
            while t[i]!=')': p();n+=1
            C['constr']+=1;C['field']+=n
        i+=1;return
    if x[0]=='#': C['b19' if x=='#chooseList' or x=='#sndPair' else 'b15' if x in('#headList','#tailList','#dropList','#mkCons') else 'b11']+=1
    elif x.startswith('(data'): C['data']+=1
    elif x in('true','false'): C['bool']+=1
    elif x=='unit': C['unit']+=1
    elif x=='error': C['error']+=1
    elif x.isdigit(): C['int']+=1
    else: C['var']+=1; C['v:'+x]+=1
p()
w=dict(app=4,lam=4,case=5,branch=1,constr=13,field=1,b11=11,b15=15,b19=19,data=26,bool=11,unit=10,error=4,int=18,var=12)
print({k:(v,v*w[k]) for k,v in C.items() if k in w}, sum(v*w[k] for k,v in C.items() if k in w))
print({k[2:]:v for k,v in C.items() if k.startswith('v:')})
