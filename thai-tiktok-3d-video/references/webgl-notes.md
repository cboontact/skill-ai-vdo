# WebGL ray tracer notes

Second way to make the 3D frames: shaders run on the graphics chip inside Microsoft Edge, or Google Chrome on a Mac (Playwright), without Blender. The black hole clip took 0.2-0.3 s a frame at 1080x1920 with 6 samples on Intel integrated graphics; Blender needed over an hour for the same length.

**Good for:** space, planets, light, glowing particles, an astronaut, abstract or microscopic worlds, anything that can be described with formulas. **Use Blender for:** realistic people, rooms, glassware, detailed props.

## Files in example-blackhole
| File | Holds |
|---|---|
| sh.glsl | the scene: `trace` (light bent by a black hole, `disk`, `sky`), `body`/`mapA`/`suit` (astronaut as distance functions), `earth` |
| res.glsl | bloom, tone mapping |
| story.js | `state(t)` returns all camera, pose and light values for a moment; `overlay(g,t)` draws labels, arrows, particles in 2D on top. `cue(scene, words)` gives the time a phrase is spoken, so pictures follow the voice |
| gl.js | sets up WebGL, adds samples with motion blur, returns a JPEG |
| render.py | `render.py test SCALE SAMPLES t1 t2 ...` stills in test/; `render.py all 1 6 [FROM TO]` frames/, skipping frames that exist |
| mkproject.py | writes project.json (script, pauses, subtitles, effects timed from vo/words.json) |
| cover.py | two covers from the same renderer |

## Order of work
1. Run `setup.sh`, copy the example files into the work folder, rewrite `mkproject.py`.
2. `mkproject.py`, `narrate.py build`, `mkproject.py` again (effect times need the spoken words), then `subs.py` and `audio.py`.
3. Rewrite `state` and `overlay` for the new scenes. Check small stills first (`test 0.35 2 ...`), then a few at full size.
4. `render.py all 1 6` in the background, then `finish.py`. After a fix, delete only the frames that changed and run `finish.py OUT.mp4 3 5` to rebuild scenes 3 and 5.

## Lessons
- The first frame takes 5-60 s while the shader compiles; the rest are fast. `ANGLE=vulkan` is the default on Windows (`metal` on a Mac) because `d3d11` crashed on this large shader. If the printed renderer says SwiftShader, it is running on the processor, not the graphics chip.
- `mode` bits: 1 black hole and sky, 2 astronaut, 4 Earth. `aK` stretches the astronaut, `aCut` dissolves it into light from the feet up, `aTint` shifts its colour, `infall` lets the camera fall through the horizon.
- `win` in res.glsl draws a window frame. The user does not want frames, so leave it at 0.
- White suits and clouds overexpose easily: keep surface colours near 0.55 and lower the lights before touching exposure.
- The sine-based noise shows straight seams on large smooth surfaces; use the integer version (`nb`, `fb`) there.
- Use `"look": "space"`, since these frames are already sharp and have bloom. On a black scene set `"flash": 0.3`, or the transition turns grey.
- The horizon ring is drawn at the edge of the visible shadow, which is larger than the true horizon.
