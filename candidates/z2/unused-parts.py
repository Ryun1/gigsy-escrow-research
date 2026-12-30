"""parts.py NAME.t: bits of each named piece of a template, excluding the pieces inside it"""
import re,sys
sys.path.insert(0,'lab'); import uplc
d={};k=None
for line in open(sys.argv[1]):
    if line.startswith(';'): continue
    m=re.match(r'([A-Z][A-Z0-9_]*) = (.*)',line)
    if m: k=m[1]; d[k]=m[2]
    elif line.strip(): d[k]+=' '+line.strip()
W={'headList':15,'tailList':15,'dropList':15,'mkCons':15}
def bits(s):
    s2=re.sub(r'\{\w+\}',' ',s); n=0; ts=uplc.tokens(s2); st=[]; i=0
    # approximate: count by token kinds
    for m in re.finditer(r'\(\\ ([^()\[\]]+?) (?=[\(\[]|\S+\)|$|\s)',s2): pass
    return len(ts)
for k in d: print(k,len(d[k]))
