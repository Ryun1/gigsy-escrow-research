from var import *
W=open('../n2-cleanroom/d4.src').read()
S=rep(W,("(case tag (case fields (\\ win","(case fields (\\ win"),("]]) extra)))) (case [#less","]]) (case tag extra)))) (case [#less"),("[#headList dl]]] fields))))","[#headList dl]]] tag))))"))
sc("ds",S)
P=[("[(\\ z (case [#equalsData z lock] z)) (case tl [s s])]","[(\\ z (case [z lock] z)) (case tl [s s])]"),("error lock)","error [#equalsData lock])")]
sc("dp",rep(W,*P)); sc("dsp",rep(S,*P))
# tag used in place of ct machinery
