# Toy goat and inflated 3D words

A posable art-toy goat (gold by default), 3D balloon letters for any Thai or English word, flat Gen Z colours, captions that light up with the voice. Same fast WebGL renderer as the black hole: about 0.15 s a frame at 1080x1920 with 6 samples on Intel integrated graphics, 30 fps, so a 35-second clip renders in about 3 minutes. Made for clip 49 (New Year 2570), which the user approved on 1 Jan 2027 ("ใช้ได้เลย").

**Good for:** greetings, holidays, trend and fun clips, or only the 3D words (`toy:false`). The next clip should not be a copy: change colours, walls, poses, words and the music.

## Files
| File | Holds |
|---|---|
| toy-kit/scene.js | **the only file to rewrite**: scenes, colours, words, poses, captions. The starter is a working 11-second birthday greeting |
| toy-kit/mkproject.py | script, scene lengths in beats, effects -> project.json |
| toy-kit/kit.js | engine: poses `PS`, camera, words, props, walls, stickers. Add a pose or wall here when needed |
| toy-kit/sh.glsl | shapes and materials of the goat, letters and props |
| toy-kit/render.py | `test SCALE SAMPLES t1 t2 ...`, `all 1 6 [FROM TO]` (skips frames that exist), `cover NAME.png SECOND` (no captions) |
| toy-kit/words.py, sh.py, strip.py, fin.py | word indexes and times; sheet of the test stills; strip of frames; final MP4 at 30 fps and -14 LUFS |
| example-goat/ | the approved clip itself: `story.js` (older single-file form), script, beats, custom covers, and `score.py` with the music and 20 effects |

## Order of work
1. `setup.sh` the work folder, then copy `toy-kit/*` over it (not the example).
2. Write the script in `mkproject.py`. Run it, then `narrate.py build`, `read_check.py`, `words.py`.
3. Write `scene.js`. `cue(2,'รวย')` is the second at which that word is spoken in scene 2, `S0[2]` the start of the third scene. Check with `render.py test 0.6 6 ...` and `sh.py 7`.
4. `audio.py`. The line `voice over music` should be about 18 dB: set `score.gain`; `STEADY BED?` must say ok.
5. `render.py all 1 6` in the background, `voice_check.py audio/mix.wav` meanwhile, then `fin.py OUT.mp4` and `strip.py 0 FRAMES 22`.

## scene.js
- Poses: `idle wave up hip point cash heart flex dab shock you cool`. The toy moves during the gap between two entries, so write a pose twice to hold it. Snap to the next pose on a stressed word or a beat.
- Walls: `dots rays rows rings grid hearts water night` (`rows`/`rings` take `text`; fireworks show only on `night`).
- Props: `orbit-stars orbit-pearls orbit-gold rain-coins pop-stars rise-hearts cells`.
- `skin:['#FF8FB8',0]` recolours the body; `glasses:'heart'`; `cam.close` pushes in on the face.
- Stickers for `draw(g,t,u)`: `title pill toast bubble stick tape battery conf`.
- The mouth and eyebrows follow the loudness of the voice by themselves; `laugh`, `brow`, `shake` add to it.

## Lessons
- **A flat voice was the first complaint** ("การพากย์เสียงดูไม่มีอารมณ์ร่วมเลย"). The cure the user chose: lines as a friend would shout them (อ้าว!, คร้าบ!, นะ!, ไง!, ไปเลย!), each ending in `!`, with Niwat at `+8%` and `+14Hz` for the whole clip, never varied by sentence. For story clips keep the plain voice.
- The first frame must already show something: an empty wall or a word not yet there looks broken as a thumbnail. Use `still:1` on a word, or start with a close-up.
- Keep toasts and pills off the goat's face (y 1010 and below). A scene with two title lines needs `cam:{ty:1.3,f:2.95}` and low jumps (0.2), or the horns cover the word.
- One 3D word at a time. Words up to about 9 letters stay large; a short one (two letters) looks small, so give it a smaller `w` only if that is wanted.
- White titles over fireworks need the dark outline (last argument of `title`).
- Effects on top of a word made the transcriber mishear it: move them 0.1-0.2 s away or lower them to about 0.15.
- Music and effects are made new for every clip. `example-goat/score.py` shows how to write a style with its own effects (`FX.update`); do not reuse its tune or its set of effects.
