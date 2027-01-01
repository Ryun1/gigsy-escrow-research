import sys,re
s=open(sys.argv[1]).read(); st=[]; ln=1
for c in re.sub(r";[^\n]*","",s):
    if c=="\n": ln+=1
    if c in "([": st.append((c,ln))
    if c in ")]":
        if not st: print("extra",c,"line",ln); break
        o,l=st.pop()
        if o+c not in("()","[]"): print("mismatch",o,l,c,ln); break
else: print("open:", st, "".join({"(":")","[":"]"}[o] for o,_ in reversed(st)))
