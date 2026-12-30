from mk import run
from g3 import B as A, D2
B={**D2,"BODY":A["BODY"].replace("(\\ w extra","(\\ w"),"AWARD":"(case {NOTME} [search {T} ins])","T":A["T"].replace("{OUTS} extra","{OUTS} {TAIL}")}
E2={**B,"NOTME":A["NOTME"]}
E3={**B,"DEFS":"search {SEARCH} open {OPEN} first [open (\\ a _ a)]"}
E4={**B,"DEFS":"open {OPEN} search {SEARCH} first [open (\\ a _ a)]"}
if __name__=="__main__": run(dict(e1=B,e2=E2,e3=E3,e4=E4))
