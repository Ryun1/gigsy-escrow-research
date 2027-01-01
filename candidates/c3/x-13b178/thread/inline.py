"""inline.py IN.src OUT.src: writes a name bound to a bare builtin ([(\\ v body) #x]) back in."""
import sys,re
sys.path.insert(0,'/Users/xxxx/auto-research/gigsy-escrow-research/lab')
from uplc import tokens,read
def show(x):
    if isinstance(x,str): return x
    if x[0]=='APP': return '['+' '.join(map(show,x[1:]))+']'
    return '('+' '.join(map(show,x))+')'
def sub(x,n,v): return (v if x==n else x) if isinstance(x,str) else [sub(y,n,v) for y in x]
def go(x):
    if isinstance(x,str): return x
    x=[go(y) for y in x]
    if x[0]=='APP' and isinstance(x[1],list) and x[1][0]=='\\' and isinstance(x[2],str) and x[2][0]=='#':
        l=x[1]; b=sub(l[-1],l[1],x[2]); names=l[2:-1]; f=['\\',*names,b] if names else b
        x=['APP',f,*x[3:]] if len(x)>3 else f
    return x
print(show(go(read(tokens(open(sys.argv[1]).read())))),file=open(sys.argv[2],'w'))
