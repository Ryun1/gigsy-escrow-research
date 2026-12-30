#!/bin/sh
# tool.sh price|fast|verify FILE.src..   (paths from the repo root)
cd "$(dirname "$0")/../.." || exit 1; c=$1; shift
case $c in price|fast) exec sh candidates/w0/run.sh $c "$@";; verify) exec sh candidates/y11/verify.sh "$@";; *) echo "price|fast|verify"; exit 2;; esac
