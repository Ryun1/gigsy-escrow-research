"""bal.py F.src..: close the brackets left open at the end, and flag mismatches; rewrite in place on one line."""
import sys,re
for f in sys.argv[1:]:
    s=open(f).read(); st=[]; out=[]
    for i,c in enumerate(s):
        if c in "([": st.append(c)
        if c in ")]":
            if not st: sys.exit(f"{f}: extra {c} at ...{s[max(0,i-60):i+1]}")
            o=st.pop()
            if (o=="(")!=(c==")"): sys.exit(f"{f}: mismatch at ...{s[max(0,i-60):i+1]}")
    s=s.rstrip()+"".join({"(":")","[":"]"}[c] for c in reversed(st))
    open(f,"w").write(re.sub(r"\s+"," ",s).strip()+"\n")
