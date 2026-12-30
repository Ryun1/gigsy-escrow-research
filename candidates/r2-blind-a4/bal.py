"""bal.py FILE..: fix the number of closing parens at the end of a .src"""
import sys,re
for f in sys.argv[1:]:
    s=open(f).read().rstrip().rstrip(")").rstrip()
    c=re.sub(r";[^\n]*","",s); n=c.count("(")-c.count(")")
    open(f,"w").write(s+" "+")"*n+"\n")
