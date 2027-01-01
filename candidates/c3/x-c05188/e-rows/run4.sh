#!/bin/bash
cd "$(dirname "$0")"; P=../../../../.venv/bin/python; $P forced.py cut=200 > forced.txt; $P clash.py cut=150 > clash.txt
