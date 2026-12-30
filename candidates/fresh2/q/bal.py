# macro + bracket helper: NAME = <one balanced or unbalanced chunk>; `|` inside a chunk closes everything opened since the last `{`
import sys,re
s=open(sys.argv[1]).read()
s=re.sub(r';.*','',s)
out=[];st=[]
C={'(':')','[':']'}
for ch in s:
    if ch in C: st.append(ch); out.append(ch)
    elif ch in ')]':
        o=st.pop(); assert C[o]==ch,(''.join(out)[-80:],ch); out.append(ch)
    elif ch=='{': st.append('{')
    elif ch=='}':
        while st[-1]!='{': out.append(C[st.pop()])
        st.pop()
    else: out.append(ch)
while st: out.append(C[st.pop()])
open(sys.argv[2],'w').write(''.join(out)+'\n')
