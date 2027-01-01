#!/bin/bash
# ca.sh FILES: price, bits, run, wrong, and how much run is over what that size allows
cd /Users/xxxx/auto-research/gigsy-escrow-research
candidates/c3/tools-b87ff1/check.sh two-of-three "$@" | awk '{n=$1; sub(".*/","",n); p=b=w="?"; for(i=1;i<=NF;i++){if($i=="approx")p=$(i+1); if($i=="bits")b=$(i-1); if($i=="of")w=$(i-1)}; by=int((b+8)/8)+2; printf "%9.2f %4d bits run %8.2f wrong %-5s %s\n",p,b,p-44*by,w,n}' | sort -n
