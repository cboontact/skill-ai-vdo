#!/bin/bash
# setup.sh PROJECT_WORK_DIR [humans]  copies the scripts and installs what they need. "humans" also gets MPFB and its CC0 assets (~300 MB).
set -e; H="$(cd "$(dirname "$0")" && pwd)"; mkdir -p "$1"; cd "$1"; mkdir -p vo subs audio frames test seg dl blres
for f in "$H"/*.py "$H"/*.ttf "$H"/b.sh "$H"/ff.sh "$H"/split_check.js; do [ -e "$(basename "$f")" ] || cp "$f" .; done
PY=venv/Scripts/python; [ -d venv ] || "$(command -v python || command -v python3)" -m venv venv; [ -e $PY ] || PY=venv/bin/python
$PY -m pip install -q edge-tts pillow numpy scipy imageio-ffmpeg playwright faster-whisper
if [ "$2" = humans ]; then
  B="${BLENDER:-$(ls -d /Applications/Blender.app/Contents/MacOS/Blender "/c/Program Files/Blender Foundation/"*/blender.exe 2>/dev/null | tail -1)}"; export BLENDER_USER_RESOURCES="$(pwd -W 2>/dev/null || pwd)/blres"
  "$B" --online-mode --command extension install --sync --enable mpfb | tail -3
  curl -sL -o dl/mh.zip https://files2.makehumancommunity.org/asset_packs/makehuman_system_assets/makehuman_system_assets_cc0.zip
  U=blres/extensions/.user/blender_org/mpfb/data; mkdir -p $U; $PY -m zipfile -e dl/mh.zip $U; ls $U
fi
echo ready
