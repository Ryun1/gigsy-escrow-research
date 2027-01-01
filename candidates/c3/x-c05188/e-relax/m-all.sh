#!/bin/bash
cd "$(dirname "$0")"
./m.sh UNSAFE-alone-live 10173.9 ctl --lo 4 --hi 26 --secs 6 --total 50
./m.sh UNSAFE-alone-a 10173.7 a1 --lo 4 --hi 40 --secs 10 --total 55
./m.sh UNSAFE-alone-a 10173.7 a2 --kept 1 --lo 4 --hi 24 --secs 8 --total 55
./m.sh UNSAFE-tag-a 10173.7 t1 --lo 4 --hi 40 --secs 10 --total 55
./m.sh UNSAFE-tag-a 10173.7 t2 --kept 1 --lo 4 --hi 24 --secs 8 --total 55
echo DONE
