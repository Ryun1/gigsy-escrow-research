# starts for u1/u3 with p, b at least once each; a (tail) and unit any number of times. slist.py MAXBITS (as written with a named; the tool prices it)
import re,sys
from terms import terms
n=lambda t,v:len(re.findall(r'\b%s\b'%v,t))
for z in range(28,int(sys.argv[1])+1):
    for t in terms(('p','b','a'),z,0,0):
        if n(t,'p') and n(t,'b'): print(z,t,sep='\t')
