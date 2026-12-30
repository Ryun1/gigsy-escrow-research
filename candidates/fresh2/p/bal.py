import sys
s=open(sys.argv[1]).read();st=[];ln=1
for ch in s:
    if ch=='\n': ln+=1
    if ch in '([': st.append((ch,ln))
    if ch in ')]':
        o,l=st.pop()
        if (o,ch) not in (('(',')'),('[',']')): print('mismatch',o,'line',l,'closed',ch,'line',ln); break
print('left',st)
