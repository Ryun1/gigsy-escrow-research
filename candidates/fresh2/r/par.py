import sys,re
for f in sys.argv[1:]:
    st=[]
    for n,l in enumerate(open(f),1):
        for ch in l.split(';')[0]:
            if ch in '([': st.append((ch,n))
            elif ch in ')]':
                if not st: print(f,'extra',ch,n); break
                o=st.pop()
                if (o[0]=='(')!=(ch==')'): print(f,'mismatch',o,ch,n)
    print(f,'open:',st)
