"""bal.py FILE..: stop on brackets that don't pair up"""
import sys,re
for f in sys.argv[1:]:
    st=[]
    for i,c in enumerate(re.sub(r";[^\n]*","",open(f).read())):
        if c in "([": st.append(c)
        elif c in ")]":
            if not st or st.pop()+c not in ("()","[]"): sys.exit(f"{f}: mismatch at {i}")
    if st: sys.exit(f"{f}: {len(st)} left open")
