import sys; fs=sys.argv[1:]; sys.argv=["x"]
import tok as TK,core,cost
for f in fs:
    u=cost.load(f); TK.core_names.clear(); TK.names(u); print(" ".join(TK.tok(core.named(u))))
