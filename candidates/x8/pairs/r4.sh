#!/bin/sh
R="./refill10 cases/q7.txt"; S="--sharp cases/all.sharp"
$R base-11038.tok $S --link pairs/b-s.tok --need 0 --caps 47,37,30 --secs 2 --cpu 120 --total 400 > pairs/b-s.log 2>&1
$R base-11038.tok $S --multi 0 --hits 30 --branch 0,0,1,1,0,0,0,2 --up 2 --region 44 --spare 14 --secs 0.2 --total 550 > pairs/c-s.log 2>&1
