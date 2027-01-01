"""the live escrow with its opener O written out (the search helper W stays) and one joined list split: plant/split.tok"""
import sys; sys.path.insert(0, "."); from join import *
L = "".join(l for l in open("escrow-live.src") if not l.startswith("#")); t = named(uplc.parse(L))
assert t[0] == "a" and t[1][0] == "l"; W, body, val = t[1][1], t[1][2], t[2]
z = ("a", ("l", W, red(body)), val); o = [z, *splits(z)]
Path("plant/split.tok").write_text("".join(tok(back(v)) + "\n" for v in o)); print(len(o) - 1, "splits")
