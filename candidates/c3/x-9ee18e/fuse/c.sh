#!/bin/bash
# c.sh NAME..  price; run = price - 44*bytes
cd /Users/xxxx/auto-research/gigsy-escrow-research; F=candidates/c3/x-9ee18e/fuse
fs=(); for n in "$@"; do fs+=($F/$n.src); done
candidates/c3/tools-b87ff1/check.sh two-of-three "${fs[@]}" | awk '{n=$1; sub(".*/","",n); for(i=1;i<=NF;i++){if($i=="approx")p=$(i+1); if($i=="bits")b=$(i-1); if($i=="of")w=$(i-1)}; by=int((b+8)/8)+2; printf "%-26s %9.2f %4d bits run %8.2f wrong %s  over %7.2f\n",n,p,b,p-44*by,w,p-5000}'
