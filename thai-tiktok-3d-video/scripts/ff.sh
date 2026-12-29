#!/bin/bash
"$(ls venv/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg*.exe venv/lib/python*/site-packages/imageio_ffmpeg/binaries/ffmpeg* 2>/dev/null | head -1)" "$@"
