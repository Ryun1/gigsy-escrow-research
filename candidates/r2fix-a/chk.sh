#!/bin/sh
# chk.sh DIR FILE..: compare the files with DIR's reference on every dumped transaction (Rust). DIR like r2fix-e/so-EA. Run from candidates/
d=$1; shift; python3 r2-super/tok.py "$@" > $d/chk.tok; (cd $d && ../../r2fix-a/rs/target/release/superopt check chk.tok)
