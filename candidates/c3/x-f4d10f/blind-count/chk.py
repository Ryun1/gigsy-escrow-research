# balance trailing brackets by nesting, write back, for the files given
import sys,re
for f in sys.argv[1:]:
    s=open(f).read(); st=[]; out=''
    for l in s.rstrip().split('\n'):
        code=l.split(';')[0]
        for c in code:
            if c in '([': st.append(c)
            elif c in ')]':
                o=st.pop(); assert (o=='(')==(c==')'), (f,l)
    s=s.rstrip()+''.join(')' if c=='(' else ']' for c in reversed(st))+'\n'
    open(f,'w').write(s)
