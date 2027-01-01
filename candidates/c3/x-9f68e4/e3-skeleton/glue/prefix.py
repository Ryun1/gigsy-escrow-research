"""what the usual steps from the context to the opened datum cost in the planner's own units, and the bound at the context"""
import whole as g
g.NAMED=False
t=r"[O [O (\ v_ins v_txr v_crl (case v_crl (\ v_red v_more (case v_more [O (\ v_own v_optl _ (case v_optl [O [O (\ v_C v_dl v_n1 _ HOLE)]]))]))))]]"
b,c=g.cost(g.tx(t),1); print("prefix",b,"bits",round(c,2),"| early-w from the context",round(c+6316.14,2),"| bound there",round(g.h(g.START),1),"| bound after the datum",round(g.h(g.AFTER),1))
