"""parts.py: bits of the parts of a program here: opening, K, S and the rest (the logic)"""
import sys; from pathlib import Path
H=Path(__file__).resolve().parent; sys.path[:0]=[str(H.parents[3]/'lab')]
import uplc, gen
for f in sys.argv[1:]:
    s=Path(f).read_text(); tot=uplc.bits(uplc.parse(s))
    b=lambda e:uplc.bits(uplc.parse('(\\ tx r '+e+')'),0)-8
    k,g=s.count(gen.K),s.count(gen.S); front=uplc.bits(uplc.parse(gen.top('error')))-4
    print(f'{Path(f).name:22} {tot}: opening {front}, keys {k}x{b(gen.K)}, signers {g}x{b(gen.S)}, logic {tot-front-k*b(gen.K)-g*b(gen.S)}')
