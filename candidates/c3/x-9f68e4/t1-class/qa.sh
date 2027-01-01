#!/bin/bash
# qa.sh A|B|C|CTL-asc|CTL-gap SECS UNDER ARGS..: the lead "after a hit only the keys behind the matched one" (398a15's asc): what's given and what's open. No signer limit
cd "$(dirname "$0")"; J=$1; S=$2; U=$3; shift 3; T=${T:-D}; H='?16'; E='?12'; Q='[q y]'
HA=${HA:-'(\ m w (case m q))'}; HG='(\ m w [[q [#headList m]] m])'; EA='(\ w m (case m [p h]))'
main='[(\ u unit) [(case SIGNERS [p FF]) unit]]'
case $J in A) ;; Z) H=$HA; E=$EA;; B) main='[(\ u unit) [(case SIGNERS [p FF]) ?10]]';; C) main='?40:p';; written-asc) H=$HA; E=$EA;; written-gap) H=$HG; E=$EA;; end) H=$HA;; hit) E=$EA;; esac
F="(\\ h x n y [(\\ q (case ($T x y) $Q $H)) (case n [h h] $E)])"; O="(\\ h (case KEYS [h h]))"
if [ $J = C ]; then st="[(\\ p [(\\ f $main) $F]) $O]"; st=${st/:p/}; else st="[(\\ p ${main/FF/$F}) $O]"; fi
exec ${X:-core/p15} "$st" --inline --big --par 8 --aref 4 --glue 6 --hglue 1 --kinds h:1,n:2 --first 4 --lam 0 --ts 8 --vk 3 --vs 3 --lets 3 --lits 1 --under $U --secs $S --show 4 "$@"
