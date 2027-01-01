"""Run of a program on each scored path. python paths.py FILES"""
import sys; sys.path[:0] = ["/Users/xxxx/auto-research/gigsy-escrow-research/candidates/c3/x-c05188/fractions"]
import price as P, uplc
C = P.scored("escrow")
for f in sys.argv[1:]:
    s = open(f).read(); r = [P.price(s, [c]) for c in C]; print(f, uplc.bits(uplc.parse(s)), [round(x[1], 1) for x in r])
