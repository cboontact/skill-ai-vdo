#!/bin/bash
# setup.sh WORKDIR [PREVIOUS_WORKDIR]   scripts + example (or an earlier clip's scenes) -> WORKDIR; finds or makes a Python venv. Never overwrites script or scenes.
set -e; H="$(cd "$(dirname "$0")" && pwd)"; SRC="${2:-$H/../example-incursion}"; SRC="$(cd "$SRC" && pwd)"; mkdir -p "$1"; cd "$1"; mkdir -p vo subs audio frames test seg
cp "$H"/*.py "$H"/*.ttf "$H"/*.js "$H"/*.sh .; rm -f setup.sh; [ -e mk_script.py ] || sed 's/fps=60/fps=30/' "$SRC/mk_script.py" > mk_script.py; for f in mk_sfx.py scenes.js cover.js caption.txt; do [ -e $f ] || cp "$SRC/$f" . ; done; [ ! -e "$SRC/lib2.js" ] || cp "$SRC/lib2.js" .; [ -e weather.json ] || echo '{}' > weather.json
if [ ! -e venv.path ]; then
  for v in venv ../_work/venv ../../_work/venv "$HOME/.claude/venvs/thai-video"; do for b in Scripts/python.exe bin/python; do [ -e "$v/$b" ] && { (cd "$v" && echo "$(pwd -W 2>/dev/null || pwd)/$b") > venv.path; break 2; }; done; done
fi
if [ ! -e venv.path ]; then v="$HOME/.claude/venvs/thai-video"; "$(command -v python || command -v python3)" -m venv "$v"; b=Scripts/python.exe; [ -e "$v/$b" ] || b=bin/python; (cd "$v" && echo "$(pwd -W 2>/dev/null || pwd)/$b") > venv.path; "$(cat venv.path)" -m pip install -q edge-tts pillow numpy scipy imageio-ffmpeg playwright faster-whisper; fi
echo "ready: $(pwd), python $(cat venv.path)"
