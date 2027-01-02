---
name: thai-tiktok-3d-video
description: Makes a finished vertical (9:16) TikTok/Reels/Shorts explainer video from a Thai script or topic - 3D scenes rendered in Blender or, for space and other formula-made worlds, with a much faster GPU ray tracer; also greeting and trend clips with a dancing 3D toy goat and inflated 3D words (แพะ 3D, ตัวอักษร 3D, คลิปอวยพร, สไตล์ Gen Z) - natural Thai narration, word-pop Thai subtitles, synthesised music and sound effects, colour grade, final MP4. Use it whenever the user asks for a TikTok clip, short vertical video, คลิป TikTok, คลิปสั้น, วิดีโอแนวตั้ง, คลิปให้ความรู้, 3D explainer, or wants to change the voice (เสียงพากย์), subtitles, music or a scene of a clip made this way, even if they do not mention Blender or this skill. For flat 2D story clips use thai-story-2d-video.
---

# Thai TikTok 3D video

Produces a ready-to-post 1080x1920 H.264 MP4 at 24 fps. The scripts read one file, `project.json`, so a new clip means new scenes and a new `project.json`, not new tooling.

## Choose the renderer

- **Space, planets, light, particles, an astronaut, microscopic or abstract worlds:** the WebGL ray tracer. Minutes for a 60-second clip. Read `references/webgl-notes.md` and start from `references/example-blackhole/`; it replaces steps 3 and 4 below.
- **Greetings, holidays, trends, fun clips, big 3D words:** the toy kit, a dancing goat and inflated letters in the same ray tracer. About 3 minutes for a 35-second clip. Read `references/toy-notes.md` and start from `references/toy-kit/`; it replaces steps 3, 5 (subtitles) and 6 below.
- **People, rooms, glassware, detailed props:** Blender, as described below. Over an hour on integrated graphics.

Both write `frames/`, so narration, subtitles, sound and finishing are the same.

## Before starting

- Take the scene list, timings and wording from the user's brief. If only a topic is given, write the script yourself and show it before rendering, because every later step depends on it. For health, legal or money topics, do not add facts or numbers the brief does not contain unless you checked a source.
- Give a time estimate for rendering early. With integrated graphics a 60-second clip (1,440 frames) takes over an hour in Blender, but minutes with the WebGL ray tracer. Offer 2D or a mix of 3D and stills if speed matters. Time one test frame per scene and multiply.
- The narration comes from Microsoft's voices through `edge-tts`, an unofficial client. Say so if the user plans commercial use. Mention TikTok's AI-generated-content label.

## Workflow

Work in `<project>/work/NN <topic>` (one `work` folder, one folder per story inside). `scripts/setup.sh "<project>/work/NN <topic>" [humans]` copies the scripts there and installs packages (`humans` adds MPFB and its CC0 people assets). It needs Blender, Python and Microsoft Edge (Google Chrome on a Mac). Run everything from that folder, using `venv/Scripts/python` (`venv/bin/python` on a Mac).

1. **Write `project.json`.** Start from `references/example-arsenic/project.json`; the fields are explained below.
2. **Voice.** The user's chosen voice is th-TH-NiwatNeural with the settings in the example `project.json`: run `narrate.py build`. Only if another voice is wanted, `narrate.py sample VOICE...` reads the whole script in each candidate, and the user picks: you cannot hear them.
3. **Build scenes.** One Blender script per scene, using `common.py` (see `references/blender-notes.md`, and the example scenes for working code). Check stills with `./b.sh s1.py test 1.5,4,7` and look at them before rendering.
4. **Render.** `./b.sh s1.py render` in the background. It skips frames that exist, so it can be stopped and resumed. Run at most two at once on one GPU.
5. **Sound and subtitles.** `audio.py` and `subs.py` can run at the same time.
6. **Finish.** `post.py test 100= 800=` for graded stills, then `finish.py "../<title>.mp4"` in the background. It sets loudness to -14 LUFS, joins everything and checks the result, including a warning when the encoded sound peaks too high. Scene numbers after the file name rebuild only those scenes. Look at `test/final_sheet.png` yourself.

Changing only the voice, wording, subtitles or music never needs new renders: repeat steps 2, 5 and 6.

## Natural Thai narration

The first version of the example clip was rejected as unnatural, with wrong reading and pausing. Causes and fixes:

- **Do not slow the voice** with a negative rate, and do not cut the audio to insert pauses inside phrases. Both made it sound like separate fragments. `narrate.py` speaks each sentence whole (`"takes": "sentence"`), joins them with `sentence_gap` seconds of silence, and otherwise only lengthens silences the voice already made. Without `takes` each scene is one take.
- **Punctuate `say` for speech.** Thai has no sentence marks, so the voice guesses. Put a comma where a presenter would take a short breath, a full stop between sentences, `?` for questions and `!` for the hook and the call to action. This text is only spoken; `subs` holds what is displayed.
- **Keep words that belong together unbroken** (น้ำบ่อหรือน้ำบาดาล has no comma). `narrate.py build` prints when each cue is spoken; a cue far from its picture usually means a sentence is too long or a pause fell in the wrong place.
- **Spell difficult words as they sound** in `say` if the voice misreads them, and check with `voice_check.py`, which transcribes the audio and compares it with the script. Low error means clear, not natural.
- **Voices.** `pause_check.py` counts pauses that fall on the punctuation and `voice_check.py` finds misread words. On the example script (26 punctuation marks, character error):

  | Voice | | Pauses right | Error |
  |---|---|---|---|
  | en-US-AvaMultilingualNeural | female | 25 | 10% |
  | ko-KR-HyunsuMultilingualNeural | male | 24 | 10% at +5% rate |
  | en-US-AndrewMultilingualNeural | male | 23 | 13% |
  | en-US-BrianMultilingualNeural | male | 19 | 10% |
  | en-AU-WilliamMultilingualNeural | male | 17 | 10% |
  | th-TH-NiwatNeural, one take per sentence | male, native Thai | 26 | 16% |

  The multilingual voices may carry a slight foreign accent. th-TH-PremwadeeNeural often failed on the service. On 28 Dec 2026 the user chose Niwat over Hyunsu for all clips: `rate` `+0%`, `takes` `sentence`, `sentence_gap` 0.38, `word_shift` 0.06. They want a male voice. The error column comes from Whisper, which misspells Thai for native voices too, so do not rank pronunciation by it.
- Use one voice for the whole clip.

## project.json

- `duration`, `voice`, `takes` (`sentence`), `sentence_gap` (0.38), `rate` (`+0%`; up to about `+8%` if a scene is too long), `pitch` (`+0Hz`; fun and greeting clips use `+8%` with `+14Hz`, the same for the whole clip), `word_shift` (seconds the sound trails the reported word times, default 0.07; `pause_check.py` prints it)
- `score`: the music, see "Music" below. The older `music` sections (`mystery`, `hopeful`) still work, but the user is tired of them.
- `sfx`: `[name, time, ...]`. Names and arguments are the functions in `audio.py`: `bass`, `whoosh`, `drop`, `heart`, `ping`, `riser` take a time and gain (`ping` takes time, frequency, gain); `bubbles`, `bed`, `birds` take a start and end time first.
- `scenes`, each with:
  - `start`, `end`: seconds, contiguous, covering the whole duration
  - `lead`: silence before the voice starts, default 0.35 s
  - `say`: spoken text with speech punctuation
  - `cues`: `[first words of a phrase, second its picture appears, longest extra pause]`. The narration waits for the picture where a natural pause allows it. Keep extra pauses at 0.6 s or less.
  - `subs`: caption markup. `;` next caption, `/` new line, `|` next word group, `*` yellow keyword, trailing `_` a space. It has to contain exactly the words in `say`, in order; `subs.py` stops if not.
  - `look`: colour grade, one of `mystery`, `deep`, `earth`, `hologram`, `lab`, `sunny`, `space`
  - `flash`: optional strength of the transition flash, 1 by default, about 0.3 for black scenes

## Music: a different score for each clip

**Background at one steady level.** The user, 29 Dec 2026, after clip 15: "ปรับเสียงพื้นหลังให้สม่ำเสมอ ตอนนี้ เวลาไม่พูดเสียงมันดังขึ้นมา". `audio.py` used to raise the music about 11 dB in every pause; now it stays at one level and evens out loud and quiet sections. It prints `STEADY BED?`: that line must say ok (within 2 dB) before delivery. Never bring back ducking that lets the music swell between sentences. The user heard this level in the Talokan clip (16) and chose it for all later clips ("กำลังดี", 29 Dec 2026): voice about 18 dB over the music in the speech band. Keep that distance and do not ask about it again: `audio.py` prints `voice over music`, and `score.gain` (default -8.5) moves it to 18 dB.

On 28 Dec 2026, after 12 clips with the same music, the user said "รู้สึกซ้ำเยอะละ". Look at what the last clips used and take another style; do not go back to `music`.

- Set `"score": {"style": ...}` in `project.json`. The styles are in `scripts/score.py`: `organ` (growing pipe organ waltz), `synth` (driving 80s synth with drums), `piano` (felt piano and slow strings), `cosmic` (mysterious deep space, no beat; the user chose it for the black hole clip, 07). Used so far: `cosmic` (07), `club` (49, Jersey club with its own effects, in `references/example-goat/score.py`). The thai-story-2d-video skill has more styles in its own `score.py`, in another format.
- Tie it to the story: `hit` at the biggest moment, `hush` where the picture asks a question or goes dark, `end` where the closing part starts. Without them it rises evenly to a peak at 84% of the way to the last scene. `levels` sets the whole curve by hand.
- Keep the level near 0.7 under important lines. At full level the transcription lost a whole sentence.
- To let the user choose, run `audio.py STYLE audio/STYLE.wav` for each candidate, then `music_swap.py FINISHED.mp4 audio/STYLE.wav OUT.mp4`. It copies the picture, so a comparison takes a minute or two. You cannot hear the result: check it with `voice_check.py audio/STYLE.wav` and let the user judge.
- When all four have been used, write a new function in `score.py` with another key, tempo and set of instruments.

## Checks that caught real problems

- Look at stills of every scene for: objects cut off at the top, printed logos on MakeHuman clothing (`recolor` in `humans.py` replaces it with plain fabric), odd smiles, props covering faces, and light sources showing up as hard reflections.
- Keep subjects above y = 1185 of 1920. Captions sit around y 1320.
- Thai text in the picture: use as little as possible and read it in a full-size still, since vowels and tone marks can break.
- You cannot listen to the result. Say so, and ask the user to play it once before posting.

## Keep text clear of TikTok's interface

Measured from the user's iPhone on 28 Dec 2026: the app covers y < 253 (tabs), x > 900 from y 990 down (buttons) and y > 1595 (name, caption), and tall phones crop about 52 px off each side. All text belongs in x 80-900, y 262-1560. Captions sit at centre x 480, y 1320, lines up to 800 px. The picture stays full screen: move only the text, never add a frame or shrink the art. Text placed in the 3D scenes has to follow it too. The zones are drawn in `tiktok_check.py` of the thai-story-2d-video skill.

Finished clips go to `<project>/คลิปพร้อมโพสต์/NN <title>/` with the cover and `แคปชันโพสต์.txt`, numbered after the last one.

**Known spellings for th-TH-NiwatNeural** (`say_as`; copy the ones the script needs, all measured or judged by the user):

| Word | Send | Why |
|---|---|---|
| คอมิก | คอหมิก | the user, 28 Dec 2026: "อ่านว่า คอ มิก ไม่ใช่ คอมิ๊ก". Plain คอมิก comes out identical to คอมิ๊ก (rising); คอหมิก falls like คลินิก |
| ดาร์กโฮลด์ | ดาร์กโฮลส์ | the user, 28 Dec 2026: read it the Thai way, "ดาร์ก โฮล", not like English. ดาร์กโฮล itself comes out identical to ดาร์กโฮน; with โฮลส์ the ล is there and no ส is heard. One word: with a space the second part is clipped |
| มาร์เวล | มาร์เวลล์ | final ล, not น |
| อัลตรอน | Altron | plain spelling = อันตรอน |
| อิลลูมินาติ | อิลลูมินา ติ | plain ending is read นาด; never ตี้ |
| สเตรนจ์ | สะเตรนจ์ | |
| วิชานติ | วิชาญ ติ | the user, 28 Dec 2026: วิ-ชาน-ติ, not วิ-ชา-นิต. Plain วิชานติ comes out as วิชานิต. วิชาญติ works inside a sentence, but before a pause ติ goes silent as in ชาติ; the space cures both. `gap.py` of thai-story-2d-video must show a silent gap of 50 ms or more at 65-80% of the word |
| คธอน | คะธอน | |
| วาร์เน | วาเน | |

ดอร์มัมมู, คลีอา, อกาม็อตโต, แวมไพร์, อเวนเจอร์ส, รถชน read properly as written. Other loan words in -มิก/-นิก/-ริก may rise the same way as คอมิก: write them with ห (หมิก, หนิก) when they do.

**Word splits.** The voice cuts Thai into words by itself and can get it wrong (แม่มดรุ่นเดียว read แม่ม-ดรุ่น). After the voice is made run `node split_check.js` in the work folder and read every CUT and LUMP line; fix with `say_as` and `\u200b` (no sound, no pause) between the words. Only a CUT next to a foreign name may stay.

**Reading check, required before every full build.** For an unusual name, voice the plain spelling and the suspected misreading in the same sentence: if their loudness curves match, the voice misreads it (วิชานติ slipped through because the odd transcript was blamed on the transcriber). A short last word followed by a full stop was read as an abbreviation (คน. → คอ-นอ, ฝน. → ฝอ-นอ); the user was upset and asked that it never happen again. `narrate.py` now drops the closing full stop, and `read_check.py` (run it right after `narrate.py build`) fails if such a word still has two beats: fix the wording, do not skip the check. Then transcribe the narration and compare it with the script line by line; explain or fix every added or missing syllable. `phon.py "แพะ=แพ๊ะ|แพ้,พระ"` measures whether a word sounds like the right spelling or like a feared misreading. Misread names go in `say_as` in `project.json`.
