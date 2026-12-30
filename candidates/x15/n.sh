#!/bin/sh
cd /Users/xxxx/auto-research/gigsy-escrow-research; export PYTHONUNBUFFERED=1; exec nice -n 15 .venv/bin/python "$@"
