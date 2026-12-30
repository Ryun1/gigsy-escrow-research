#!/bin/sh
# candidates/y0/run.sh check|full|judge FILE..  from the repo root. Waits for one of two slots, so agents don't swamp the machine. "price" needs no slot.
exec nice -n 15 .venv/bin/python candidates/y0/slot.py "$@"
