"""c12: kt = the payment's constructor, tag proved by `case tag #chooseList` after the constant. Four orders of the two comparisons."""
B=open("candidates/y0/mix/h/c11.src").read()
old1="(case tag (case fields (\\ w (case "; assert old1 in B
a=B.replace(old1,"(case fields (\\ w (case ").replace("#chooseList))) (\\ _ [open","(case tag #chooseList))) (\\ _ [open").replace("[#headList dl]]] fields)","[#headList dl]]] tag)")
i=0
for own in(0,1):
    for eq in(0,1):
        s=a.replace("[#equalsData r own]","[#equalsData own r]") if own else a
        if eq:
            m="(case [#equalsData (case [#unConstrData (case"; p=s.index(m)+len("(case [#equalsData "); q=s.index(" poster] (case tag"); s=s[:p]+"poster "+s[p:q]+s[q+7:]
        open(f"candidates/y1/c12-{i}.src","w").write(s); i+=1
