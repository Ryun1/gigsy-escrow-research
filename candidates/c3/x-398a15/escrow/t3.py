import cProfile,pstats,glue
glue.NAMED=False
S=glue.AFTER
def f():
    b=glue.h(S)+50
    for b in (5912,5975,6033,6093): glue.solve(S,b)
cProfile.run("f()","/tmp/escrow-glue.prof"); pstats.Stats("/tmp/escrow-glue.prof").sort_stats("tottime").print_stats(14)
