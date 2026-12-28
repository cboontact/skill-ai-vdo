#!/bin/bash
# check_final.sh CLIP.mp4   run in the work folder: smooth.py, file checks and 32 frames of the finished clip at once
cd "$(dirname "$0")"; PY="$(cat venv.path)"; export PYTHONUTF8=1; "$PY" smooth.py "$1" & "$PY" fin.py "$1" & wait
