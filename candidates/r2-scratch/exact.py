"""Exact and hash-only versions of the skeletons, red marker where a marker is used."""
import sys; sys.path[:0]=['lab','candidates/r2-scratch']
import skel,skel2
from skel2 import *
SRC={**{k:skel.S[k] for k in ('s1-foldr','s2-fix','s3-tail','s4-two-scan')},'s7-vacuous':skel2.T['s7-vacuous']}
O={}
for k,s in SRC.items():
    s=fixp(s)
    if k in('s3-tail','s4-two-scan','s7-vacuous'):
        assert '] datum [f0 o])' in s; s=s.replace('] datum [f0 o])','] red [f0 o])')
    O[k]=s
    # exact: drop one f0 on the winner side, wrap the signer as a key credential
    i=min(x for x in (s.find('[f0 [f0 [f0 (case (case tag'),s.find('[f0 [f0 (case (case tag')) if x>0); s=s[:i]+s[i+4:]
    j=s.index(']] '+('[#headList [seek (\\ x x)' if k=='s3-tail' else '(case signers')); s=s[:j]+s[j+1:]
    a=s.index(' '+('[#headList [seek (\\ x x)' if k=='s3-tail' else '(case signers'),j)+1
    d=0
    for e in range(a,len(s)):
        d+= (s[e] in '([')-(s[e] in ')]')
        if d==0: break
    s=s[:a]+'[#constrData zero [#mkCons '+s[a:e+1]+' nil]]'+s[e+1:]
    s=s.replace('(case [#unConstrData tx] (\\ _ ins','(case [#unConstrData tx] (\\ zero ins')
    O[k+'-exact']=s
if __name__=='__main__': run(O)
