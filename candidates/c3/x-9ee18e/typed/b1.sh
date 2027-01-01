#!/bin/bash
cd "$(dirname "$0")"; export X=bin/v8
./run.sh n1-ES 5063.2 140 --cmin 8
./run.sh g668-PSE 5002.6 60 --cmin 12
./run.sh g668-PSR 5002.6 90 --cmin 12
