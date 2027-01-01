#!/bin/bash
cd "$(dirname "$0")"; P=../../../../.venv/bin/python
$P solve.py old room=45 cut=130 > old.txt; $P solve.py room=45 cut=130 table > now.txt
