"""bits of pieces, for the hand counts in memo.md"""
import sys; sys.path[:0]=['/Users/xxxx/auto-research/gigsy-escrow-research/lab']
import uplc
def b(s,names='m w y h p k n v V R T dl cre opt q'.split()):
    return uplc.bits(uplc.conv(uplc.read(uplc.tokens(s)),names),0)
for s in sys.argv[1:]: print(b(s),s)
