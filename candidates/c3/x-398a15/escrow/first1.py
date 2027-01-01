import glue4 as g,uplc
g.NAMED=False; g.FIRST=True; g.WHERE="after"
x=(59+5)*5.5+3*g.STEP
for b in (6400,6430,6460,6490,6520):
    v=g.solve(g.AFTER,b-x)
    if v<=b-x: break
print(b,v+x)
c,p=next(g.plans(g.AFTER,v+.01)); open("first1.src","w").write(g.program(p)); print(c+x)
