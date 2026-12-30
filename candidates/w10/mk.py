"""mk.py NAME..: NAME.w -> NAME.src.  '<' opens a ( and '{' opens a [ ; both close by themselves where the enclosing ( [ closes (or at the end of the file)."""
import re, sys
from pathlib import Path
H=Path(__file__).parent
for n in sys.argv[1:]:
    s=(H/f"{n}.w").read_text(); c=[l for l in s.split("\n") if l.startswith(";")]
    ts=re.findall(r"[()\[\]<{]|[^\s()\[\]<{]+", re.sub(r";[^\n]*","",s)); o=[]; st=[]
    for t in ts:
        if t in "([<{":
            st.append(t); o.append({"(":"(","[":"[","<":"(","{":"["}[t])
        elif t in ")]":
            while st[-1] in "<{": o.append({"<":")","{":"]"}[st.pop()])
            p=st.pop(); assert p+t in("()","[]"),(n," ".join(o[-12:])); o.append(t)
        else: o.append(t)
    while st: p=st.pop(); assert p in "<{",(n,"open",p); o.append({"<":")","{":"]"}[p])
    (H/f"{n}.src").write_text("\n".join(c)+"\n"+re.sub(r"([(\[]) ",r"\1"," ".join(o)).replace(" )",")").replace(" ]","]")+"\n")
