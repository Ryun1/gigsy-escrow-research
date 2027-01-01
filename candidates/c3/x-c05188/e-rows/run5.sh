#!/bin/bash
cd "$(dirname "$0")"; ../../../../.venv/bin/python solve.py name=twenty room=95 cut=130 > s-twenty.txt; cd ../../../..; candidates/c3/tools-b87ff1/check.sh escrow candidates/c3/x-c05188/e-rows/built/twenty-*.src > candidates/c3/x-c05188/e-rows/check-twenty.txt
