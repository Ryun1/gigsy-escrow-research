# mk.py X.m .. : expands "@NAME = text" pieces into X.src, starting from @MAIN; checks every piece's brackets
import re,sys
def bal(n,t,f):
    st=[]
    for ch in t:
        if ch in '([': st.append(ch)
        elif ch in ')]':
            if not st or (st.pop()=='(')!=(ch==')'): print(f,'BRACKETS',n,t); return
    if st: print(f,'UNCLOSED',n,t)
for f in sys.argv[1:]:
    d={};k=None
    for l in open(f):
        l=l.split(';')[0].rstrip()
        m=re.match(r'@(\w+) = (.*)',l)
        if m: k=m[1]; d[k]=m[2]
        elif k and l: d[k]+=' '+l.strip()
    for n,t in d.items(): bal(n,t,f)
    x=d['MAIN']
    while '@' in x: x=re.sub(r'@(\w+)',lambda m:d[m[1]],x)
    open(f[:-2]+'.src','w').write(x+'\n')
