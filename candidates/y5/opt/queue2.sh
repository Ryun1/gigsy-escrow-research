#!/bin/sh
n=0; while [ $n -lt 8 ]; do if pgrep -x y5lib >/dev/null; then n=0; else n=$((n+1)); fi; sleep 1; done
R="nice -n 15 ./target/release/y5lib"
$R lib c2.tok 12 40 > libc.log 2>&1
HOLES=4 $R lib c2.tok 6 40 > libc4.log 2>&1
$R next c2.tok > nextc.log 2>&1
$R walk c4.tok 420 12 51 cw > cw.log 2>&1
$R sat c2.tok 240 30 cs > satc.log 2>&1
BW=11 $R walk c4.tok 420 14 61 cb > cb.log 2>&1
