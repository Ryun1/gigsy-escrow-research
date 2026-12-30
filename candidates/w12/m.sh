#!/bin/sh
# m.sh ARGS..: the tool through the shared slots, from work/
cd "$(dirname "$0")/work" && exec ../../../.venv/bin/python ../../w0/slot.py ../${BIN:-macro.1} "$@"
