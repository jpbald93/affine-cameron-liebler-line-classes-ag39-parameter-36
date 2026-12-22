#!/bin/sh
# run_check.sh WORKDIR MODE JOBS class...
WORK=$1; MODE=$2; JOBS=$3; shift 3
cd "$WORK/../unzipped/acl36-step3/code" || exit 1
export WORK
for c in "$@"; do printf '%s\n' "$c"; done | xargs -P "$JOBS" -I {} python3 campaign.py check --mode "$MODE" --classes {}
