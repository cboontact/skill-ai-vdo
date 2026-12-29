#!/bin/bash
# setup.sh WORKDIR [PREVIOUS_WORKDIR]   copies the scripts and the example (or yesterday's clip) into WORKDIR and finds or makes a Python venv
set -e; H="$(cd "$(dirname "$0")" && pwd)"; SRC="${2:-$H/../example-chomthong}"; SRC="$(cd "$SRC" && pwd)"; mkdir -p "$1"; cd "$1"; mkdir -p vo subs audio frames test seg
cp "$H"/*.py "$H"/*.ttf "$H"/build.sh "$H"/split_check.js .; for f in weather.json script.json scene.js cover.js mk_sfx.py; do [ -e $f ] || cp "$SRC/$f" .; done
if [ ! -e venv.path ]; then
  for v in venv ../_work/venv ../../_work/venv "$HOME/.claude/venvs/thai-video"; do for b in Scripts/python.exe bin/python; do [ -e "$v/$b" ] && { (cd "$v" && echo "$(pwd -W 2>/dev/null || pwd)/$b") > venv.path; break 2; }; done; done
fi
if [ ! -e venv.path ]; then v="$HOME/.claude/venvs/thai-video"; "$(command -v python || command -v python3)" -m venv "$v"; b=Scripts/python.exe; [ -e "$v/$b" ] || b=bin/python; (cd "$v" && echo "$(pwd -W 2>/dev/null || pwd)/$b") > venv.path; "$(cat venv.path)" -m pip install -q edge-tts pillow numpy scipy imageio-ffmpeg playwright; fi
echo "ready: $(pwd), python $(cat venv.path)"
