import sys,re
# complete the closing brackets at the end of a .src file
p=sys.argv[1];s=open(p).read().rstrip()
s=re.sub(r'[\)\]\s]+$','',s)
st=[]
for l in s.split('\n'):
    l=l.split(';')[0]
    for c in l:
        if c in '([': st.append(c)
        elif c in ')]':
            o=st.pop(); assert (o,c) in (('(',')'),('[',']')),l
open(p,'w').write(s+''.join(')' if c=='(' else ']' for c in reversed(st))+'\n')
