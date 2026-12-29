#!/bin/bash
# b.sh scene.py test 1.5,3.0   |   b.sh scene.py render [STRIDE OFFSET]      own Blender profile, so the user's settings stay untouched
export BLENDER_USER_RESOURCES="$(pwd -W 2>/dev/null || pwd)/blres"; s=$1; shift
B="${BLENDER:-$(ls -d /Applications/Blender.app/Contents/MacOS/Blender "/c/Program Files/Blender Foundation/"*/blender.exe 2>/dev/null | tail -1)}"
"$B" -b --factory-startup -P $s -- "$@" 2>&1 | grep --line-buffered -vE "CUEW|HIPEW|^$|Saved|Fra:|Blender [0-9]|INFO"
