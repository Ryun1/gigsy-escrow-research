"""Floors for Q88: the datum and script slots are NOT checked at all. Inexact on purpose."""
import sys; sys.path.insert(0,"candidates/w8")
from q88 import *
f1=f"[open (\\ a r (case r (\\ v _ (case [#equalsData a w] false [#equalsData v {VAL}]))))]"
f2=f"(\\ o [#equalsData o [#constrData kt [#mkCons w [#mkCons {VAL} [#dropList 2 {FLDS}]]]]])"
(D/"UNSAFE-q88-floor-parts.src").write_text(full(viadrop(f1))+"\n")
(D/"UNSAFE-q88-floor-parts-nokey.src").write_text(full(f"[{S0(f1,OUTS)} (case {CRED} (\\ _ f f))]")+"\n")
(D/"UNSAFE-q88-floor-mask.src").write_text(full(viakt(f2))+"\n")
