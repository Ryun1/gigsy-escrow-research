import sys; sys.path[:0]=['lab','candidates/r2-scratch']
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): import exactb
from exactb import B1,p,r
from pathlib import Path
import exact
for k in ('s1-foldr','s2-fix','s3-tail','s4-two-scan','s7-vacuous'):
    s=exact.O[k]; pre=''
    if '[f0 [f0 [f0 (case (case tag' in s: s=s.replace('[f0 [f0 [f0 (case (case tag','[f0 [f0 [f0  (case (case tag'); A='[f0 [f0 [f0  (case (case tag'
    else: A='[f0 [f0 (case (case tag'
    exactb.A=A; t=B1(s); p(k,s); p(k+' exact(list)',t); Path(f'candidates/r2-scratch/{k}-exact.src').write_text(t)
