#!/bin/bash
# night.sh: what's left of both sweeps, one process at a time (control.sh and audit.sh are run by hand)
cd "$(dirname "$0")" || exit 1; ./sweep.sh; ../synth/sweep.sh; date > night.done
