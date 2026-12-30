#!/bin/sh
# runs one after another; each saves its best programs in found/
while pgrep -x y5lib >/dev/null; do sleep 1; done
nice -n 15 ./target/release/y5lib lib new3.tok 12 40 > libnew.log 2>&1
nice -n 15 ./target/release/y5lib next new3.tok > nextnew.log 2>&1
nice -n 15 ./target/release/y5lib sat new3.tok 60 24 sn > satnew.log 2>&1
cat new3.tok top4.tok > top7.tok
nice -n 15 ./target/release/y5lib walk new3.tok 420 12 21 new > new.log 2>&1
