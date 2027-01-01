#!/bin/bash
# at.sh FILE.hex..: both attack files, from this folder
cd "$(dirname "$0")"; P=../../../../.venv/bin/python; nice $P attack.py "$@"; nice $P attack2.py "$@"
