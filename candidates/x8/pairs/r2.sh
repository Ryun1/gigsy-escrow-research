#!/bin/sh
R="./refill9 cases/q7.txt"; S="--sharp cases/all.sharp"
$R base-11038.tok $S --link pairs/a-s.tok --need 0 --caps 41,38,34 --secs 1 --cpu 150 --total 500 > pairs/a-s2.log 2>&1
$R c10.tok $S --link pairs/a-c.tok --need 0 --caps 41,38,34 --secs 1 --cpu 150 --total 500 > pairs/a-c2.log 2>&1
