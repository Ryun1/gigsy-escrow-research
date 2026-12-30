import sys
for p in sys.argv[1:]:
    s=open(p).read().rstrip(); st=[]; o=""
    for ch in s:
        if ch in "([": st.append(ch)
        elif ch in ")]":
            if not st: break
            st.pop()
        o+=ch
    o+="".join(")" if c=="(" else "]" for c in reversed(st)); open(p,"w").write(o+"\n")
