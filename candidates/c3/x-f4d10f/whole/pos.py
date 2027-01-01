"""pos.py FILE.src..: total bits, and for every bytestring constant the filler bits spent on aligning it (1 is best, 8 worst)"""
import sys; sys.path[:0] = ["/Users/xxxx/auto-research/gigsy-escrow-research/lab"]
import uplc
for f in sys.argv[1:]:
    t = uplc.parse(open(f).read()); out = []; real = uplc.bits
    def b(t, at=24):
        if t[0] == "con" and t[1] == "bytes": out.append(8 - (at + 10) % 8)
        return real(t, at)
    uplc.bits = b; n = b(t); uplc.bits = real; print(f.split("/")[-1], n, "total,", out, "filler,", -(n + 1) % 8, "spare")
