# pad.py FILE..: where each empty bytestring lands, and how many bits its padding wastes
import sys; sys.path.insert(0,'lab')
import uplc
F=uplc.FORCES
def go(x,pos,out):
    if isinstance(x,str):
        if x[0]=='#': return pos+11+4*F.get(x[1:],0)
        if x=='$':
            p=pos+10; pad=8-p%8; out.append(pad); return p+pad+8
        if x=='unit': return pos+10
        if x=='error': return pos+4
        if x in ('true','false'): return pos+11
        if x.lstrip('-').isdigit(): return pos+18
        return pos+12
    if x[0]=='APP':
        pos+=4*(len(x)-2)
        for y in x[1:]: pos=go(y,pos,out)
        return pos
    if x[0]=='\\': return go(x[-1],pos+4*(len(x)-2),out)
    if x[0]=='case':
        pos=go(x[1],pos+4,out)
        for y in x[2:]: pos=go(y,pos+1,out)
        return pos+1
    if x[0]=='let':
        b=x[1]; e=x[2]
        for n,v in reversed(list(zip(b[::2],b[1::2]))): e=['APP',['\\',n,e],v]
        return go(e,pos,out)
    raise Exception(x[0])
for f in sys.argv[1:]:
    o=[]; n=go(uplc.read(uplc.tokens(open(f).read())),24,o); print(f.split('/')[-1],'bits',n,'pads',o)
