#!/bin/zsh
# Project-local wrapper for pybricksdev.
#
# It defaults --name to BergBergBerg, but an explicit --name/-n overrides it.
# Usage examples:
#   ./pb run ble drive_selfcheck.py
#   ./pb run ble --name Foobar drive_selfcheck.py

DEFAULT_NAME="BergBergBerg"
PYBRICKSDEV="/Users/xincheng/github/mfll/.venv/bin/pybricksdev"

args=("$@")
has_name=false

for arg in "$@"; do
    if [[ "$arg" == "--name" || "$arg" == "-n" || "$arg" == --name=* || "$arg" == -n=* ]]; then
        has_name=true
        break
    fi
done

if [[ "$has_name" == false ]]; then
    new_args=()
    inserted=false
    for arg in "${args[@]}"; do
        new_args+=("$arg")
        if [[ "$arg" == "run" && "$inserted" == false ]]; then
            new_args+=("--name" "$DEFAULT_NAME")
            inserted=true
        fi
    done
    args=("${new_args[@]}")
fi

exec "$PYBRICKSDEV" "${args[@]}"
