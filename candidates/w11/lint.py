import re,sys
for f in sys.argv[1:]:
    st=[]
    for ln,l in enumerate(open(f),1):
        l=l.split(';')[0]
        for i,c in enumerate(l):
            if c in '([': st.append((c,ln,i))
            elif c in ')]':
                if not st: print(f,'extra',ln,i); break
                o=st.pop()
                if (o[0]=='(')!=(c==')'): print(f,'mismatch',o,'closed at',ln,i,c); sys.exit()
    print(f,'open:',st)
