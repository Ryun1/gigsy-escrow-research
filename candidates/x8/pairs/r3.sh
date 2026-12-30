#!/bin/sh
R="./refill10 cases/q7.txt"; S="--sharp cases/all.sharp"
$R base-11038.tok $S --link pairs/d-s.tok --pair --need 0 --prod 50 --secs 5 --cpu 200 --total 500 > pairs/d-s3.log 2>&1
$R c10.tok $S --link pairs/d-c.tok --pair --need 0 --prod 50 --secs 5 --cpu 200 --total 500 > pairs/d-c3.log 2>&1
