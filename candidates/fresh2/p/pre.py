# my notation helper: "{(" opens a bracket that is auto-closed when the enclosing manual bracket closes (or at EOF)
import sys
def conv(s):
    out=[];st=[];i=0;ln=1
    while i<len(s):
        ch=s[i]
        if ch==';':
            while i<len(s) and s[i]!='\n': i+=1
            continue
        if ch=='\n': ln+=1
        if ch=='{':
            i+=1; st.append((s[i],'auto',ln)); out.append(s[i])
        elif ch=='}':
            while st and st[-1][1]=='auto':
                out.append(')' if st.pop()[0]=='(' else ']')
        elif ch in '([': st.append((ch,'man',ln)); out.append(ch)
        elif ch in ')]':
            while st and st[-1][1]=='auto':
                out.append(')' if st.pop()[0]=='(' else ']')
            o,_,l=st.pop()
            assert (o,ch) in (('(',')'),('[',']')),(o,l,ch,ln)
            out.append(ch)
        else: out.append(ch)
        i+=1
    while st:
        o,k,l=st.pop(); assert k=='auto',('unclosed',o,l); out.append(')' if o=='(' else ']')
    return ''.join(out)
for f in sys.argv[1:]:
    open(f[:-2]+'.src','w').write(conv(open(f).read())+'\n')
