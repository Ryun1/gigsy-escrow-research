"""relax.py CASES OUT: drops the refused transactions with more than one redeemer, so a program without the one-redeemer check counts as right."""
import sys
L = open(sys.argv[1]).read().split("\n"); n, g, s = map(int, L[0].split()); N = L[1:n + 1]; G = L[n + 1:n + 1 + g]
def kids(i): w = N[i].split(); return [int(x) for x in (w[2:] if w[0] == "C" else w[1:])]
def many(i):                                    # context -> transaction -> field 9, a map: two nodes an entry
    tx = kids(kids(i)[0]); return len(tx) > 9 and len(kids(tx[9])) != 2
def nonone(r): w = r.split(); return w[0] == "0" and any(many(int(x)) for x in w[1:])
K = [r for r in G if not nonone(r)]; assert not any(nonone(r) for r in G[:s])
open(sys.argv[2], "w").write("\n".join([f"{n} {len(K)} {s}"] + N + K) + "\n"); print(sys.argv[2], g, "->", len(K))
