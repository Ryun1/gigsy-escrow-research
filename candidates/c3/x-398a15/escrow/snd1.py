import glue4 as g
g.NAMED=True; g.FIRST=False; g.WHERE="after"
x=27*5.5+3*g.STEP
v=g.solve(g.AFTER,6298.1-x); print(v+x)
for i,(c,p) in enumerate(g.plans(g.AFTER,6298.1-x)):
    if i<2: open(f"snd1-{i}.src","w").write(g.program(p)); print(c+x,p)
