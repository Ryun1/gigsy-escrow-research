from h1 import *
def t(s): # value test picks the datum
    a="(case [#equalsData v val] error (case [#subtractInteger"; assert a in s and "[#headList D]" in s
    s=s.replace(a,"(case [#subtractInteger").replace("[#headList D]","(case D [#ifThenElse [#equalsData v val]])")
    i=s.index("[G unit])))") if "[G unit])))" in s else s.index("[W o unit])))"); j=s.index("unit])))",i)
    return s[:j]+"unit]))"+s[j+8:]
U1=t(lay()); U1o=t(lay(k1="o"))
if __name__=='__main__': price("U1",U1); price("U1o",U1o)
