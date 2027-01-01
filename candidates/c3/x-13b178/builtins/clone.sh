#!/bin/bash
# clone.sh DIR URL PATHS..: shallow sparse clone, read only
d=$1; u=$2; shift 2
[ -d $d ] || git clone -q --depth 1 --filter=blob:none --sparse $u $d
( cd $d && git sparse-checkout set "$@" ); du -sh $d; git -C $d log -1 --format='%h %cs'
