import sys,json; sys.path.insert(0,'lab'); sys.path.insert(0,'lab/c3'); import uplc
from pathlib import Path
def dec(b,i=0):
    # minimal cbor -> plutus data
    m=b[i]>>5; a=b[i]&31; i+=1
    if a<24: n=a
    elif a==31: n=None
    else:
        w=1<<(a-24); n=int.from_bytes(b[i:i+w],'big'); i+=w
    if m==0: return ('I',n),i
    if m==1: return ('I',-1-n),i
    if m==2:
        if n is None:
            o=b''
            while b[i]!=255: (k,v),i=dec(b,i); o+=v
            return ('B',o),i+1
        return ('B',b[i:i+n]),i+n
    if m in(4,5):
        o=[]
        while (b[i]!=255 if n is None else len(o)<n*(m-3)): v,i=dec(b,i); o.append(v)
        if n is None: i+=1
        return (('L',o) if m==4 else ('M',list(zip(o[::2],o[1::2])))),i
    if m==6:
        v,i=dec(b,i)
        if n==102: return ('C',(v[1][0][1],v[1][1][1])),i
        return ('C',(n-121 if n<1280 else n-1280+7,v[1])),i
    raise 0
rows=[r for r in json.load(open('lab/c3/work/counter.json'))['rows'] if r.get('scored')]
for f in sys.argv[1:]:
    t=uplc.parse(Path(f).read_text()); tot=0
    for r in rows[:1]:
        p={}; v,m,c,s=uplc.evaluate(t,dec(bytes.fromhex(r['runs'][0]))[0],p)
        print(f,v,'steps',s,'exec %.0f'%(m*.0577+c*.0000721),'bits',uplc.bits(t),'size',uplc.size(t)); print({k:round(x) for k,x in sorted(p.items(),key=lambda z:-z[1])})
