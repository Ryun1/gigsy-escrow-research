#!/bin/sh
C="cases/q7.txt"; R="./refill8 $C"
$R base-11038.tok --sharp cases/all.sharp --link pairs/a-s.tok --need 7 --caps 41,38,34 --secs 1 --cpu 60 --total 500 > pairs/a-s.log 2>&1
$R c10.tok --sharp cases/all.sharp --link pairs/a-c.tok --need 5 --caps 41,38,34 --secs 1 --cpu 60 --total 500 > pairs/a-c.log 2>&1
