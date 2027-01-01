# fix.py FILE..: repairs missing closing brackets in place (a closer that doesn't match closes what's open inside it), and drops spare ones at the end
import sys,re
for f in sys.argv[1:]:
    s=open(f).read(); st=[]; out=[]; n=0
    for c in re.findall(r"[()\[\]]|[^()\[\]]+",s):
        if c in "([": st.append(c); out.append(c)
        elif c in ")]":
            w={")":"(","]":"["}[c]
            if w not in st: n+=1; continue
            while st[-1]!=w: out.append({"(":")","[":"]"}[st.pop()]); n+=1
            st.pop(); out.append(c)
        else: out.append(c)
    while st: out.append({"(":")","[":"]"}[st.pop()]); n+=1
    if n: open(f,"w").write("".join(out)); print(f.split("/")[-1],"brackets mended:",n)
