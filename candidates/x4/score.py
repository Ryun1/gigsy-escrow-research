"""Exact counts for each program: variables split into helper / value / traversal, lambdas used and unused, apps, builtins."""
import sys; sys.path.insert(0,'candidates/x4')
from cse import *
from collections import Counter
def run(f):
    raw=uplc.parse(open(f).read()); t=conv(raw); s=list(subs(t)); c=Counter(x[0] for x in s)
    use=Counter(x[1] for x in s if x[0]=='v'); lams=[x for x in s if x[0]=='l']
    dead=sum(use[l[1]]==0 for l in lams); once=sum(use[l[1]]==1 for l in lams); helpers=set(); u=t
    while u[0]=='a' and u[1][0]=='l': helpers.add(u[1][1]); u=u[1][2]
    H=sum(use[h] for h in helpers); body=Counter(x[1] for x in subs(u) if x[0]=='v' and x[1] not in helpers)
    trav=sum(1 for x in subs(u) if x[0]=='c' and x[1][0]=='v')
    b=Counter(x[1][0] for x in s if x[0]=='x')
    print(f"{f.split('/')[-1][:-4]:18} bits {size(t):5} vars {c['v']:3} (helper calls {H}, in helpers {c['v']-H-sum(body.values())}, body {sum(body.values())} of which case-on-variable {trav}) lams {c['l']} (unused {dead}, once {once}) apps {c['a']} builtins {b['builtin']} cases {c['c']}")
for f in sys.argv[1:]: run(f)
