#!/bin/bash
cd "$(dirname "$0")"; ../../../../.venv/bin/python rows.py $1 2 > rows-$1.txt
