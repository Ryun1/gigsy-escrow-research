import itertools, sys
X = ["N", "F", "D", "T", "E", "M", "C", "J", "U", "Q", "G", "L", "OS"]
for n in map(int, sys.argv[2]):
    for o in sys.argv[1].split(","):
        for c in itertools.combinations(X, n): print("+".join((o,) + c))
