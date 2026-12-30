#!/bin/sh
# mk.sh VARIANT FILE..: set up candidates/r2fix-V/so-VARIANT with its cases, reference and seeds, then compare the files. Run from candidates/
U=$1; shift; v=$(echo $U | cut -c1 | tr A-Z a-z); d=r2fix-$v/so-$U; mkdir -p $d/found $d/cases
case $U in *C|C*) c=t;; *B) c=b;; *) c=r;; esac
for f in r2fix-a/cases-$c/*.txt; do ln -sf ../../../$f $d/cases/; done
python3 r2-super/tok.py r2fix-$v/ref-$U.hex > $d/cases/real.tok; python3 r2-super/tok.py "$@" > $d/seeds.tok; cp $d/seeds.tok $d/chk.tok
(cd $d && ../../r2fix-a/rs/target/release/superopt check seeds.tok)
