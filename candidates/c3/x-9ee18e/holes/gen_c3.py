from gen_c import *
live=D["live"]; open("d/UNSAFE-ctl-c-alone.src","w").write(live.replace(f"(case V {PICK})","[#headList V]")+"\n")
open("d/UNSAFE-ctl-c-second.src","w").write(live.replace("[S (\\ _ _ S) ","[S (\\ a b c [S b c]) ")+"\n")
