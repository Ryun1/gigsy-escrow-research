#!/bin/bash
# the eight live programs, then older ones it wasn't built on (controls)
cd /Users/xxxx/auto-research/gigsy-escrow-research/candidates/c3 || exit 1; T=x-13b178/bench/t.sh; cd ../..; T=candidates/c3/$T; C=candidates/c3
case $1 in
live) for x in secret=secret/best-2234 owner=owner/batch-gap/3307c time-lock=time-lock/best-4996 two-of-three=two-of-three/batch-gap/5001c shop=shop/best-5935 swap=swap/best-6230 counter=counter/best-7721 escrow=escrow/best-10289; do $T ${x%%=*} $C/${x#*=}.src live --secs $2 --slack 30 --show 40; done;;
ctl) for x in time-lock=time-lock/best-5168 counter=counter/best-7937 counter=counter/best-7905 counter=counter/best-7859 counter=counter/best-7775 counter=counter/best-7756 counter=counter/best-7734 two-of-three=two-of-three/batch-gap/best-5116 two-of-three=two-of-three/best-5116 two-of-three=two-of-three/best-5089 two-of-three=two-of-three/best-5087 swap=swap/best-6822 swap=swap/best-6321 escrow=escrow/best-10318 escrow=escrow/best-10301 owner=owner/batch-gap/3370 owner=owner/best-3350; do f=$C/${x#*=}.src; [ -f $f ] && $T ${x%%=*} $f ctl-$(basename $f .src) --secs $2 --show 8; done;;
esac
