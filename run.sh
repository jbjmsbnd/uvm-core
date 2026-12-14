#!/usr/bin/env sh
set -eu
if [ ! -x ".venv/Scripts/python.exe" ]; then
    echo "venv not found" >&2
    exit 1
fi
exec .venv/Scripts/python.exe "$@"
