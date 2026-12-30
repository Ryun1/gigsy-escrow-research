import cProfile,pstats,sys
sys.argv=["evo.py","candidates/x12/d5b.src","/dev/null","15","3"]
cProfile.run(open("candidates/x12/evo.py").read(),"/private/tmp/claude-501/s/892217154466/scratchpad/p.out")
pstats.Stats("/private/tmp/claude-501/s/892217154466/scratchpad/p.out").sort_stats("tottime").print_stats(12)
