#!/bin/sh
# how many frozen searches run from this folder (other sessions run the same binary elsewhere)
n=0; for p in $(pgrep -x search); do lsof -a -p $p -d cwd -Fn 2>/dev/null | grep -q '/candidates/y11/' && n=$((n+1)); done; echo $n
