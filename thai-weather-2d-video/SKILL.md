---
name: thai-weather-2d-video
description: Makes a finished vertical (9:16) Thai weather-report clip for TikTok/Reels/Shorts in flat 2D animation - checks this morning's real weather and PM2.5, writes the Thai script, male Thai narration, animated presenter and landmarks, word-pop subtitles, music, MP4 and the post caption. Use it whenever the user asks for a weather clip or report (คลิปอากาศ, รายงานอากาศ, สภาพอากาศเช้านี้, พยากรณ์อากาศ, ฝุ่น PM2.5) for จอมทอง, เชียงใหม่, ดอยอินทนนท์ or another place, or for a fast 2D animated clip (แอนิเมชัน 2 มิติ) in the same style. For 3D explainers use thai-tiktok-3d-video.
---

# Thai weather clip in 2D

About a minute of 1080x1920 video, 30 fps, with a moving camera. A full build takes roughly 3 minutes on this PC, so a morning report can go out the same morning. The user liked the look of the first clip (28 Dec 2026): keep that style.

## Steps

1. **Folder.** `scripts/setup.sh "<project>/work/NN อากาศ <date>" [previous work folder]`. Without the second argument it starts from `example-chomthong`. It reuses an existing Python venv or makes one in `~/.claude/venvs/thai-video`. Needs Microsoft Edge on Windows, Google Chrome on a Mac. Where a step says `python`, use the one in `venv.path` (a Mac has no `python` command).
2. **Data.** `python scripts/fetch_weather.py` prints measured values (TMD, Air4Thai) and model estimates (Open-Meteo). Also search the news for this morning's Doi Inthanon summit reading and the TMD northern forecast (https://www.tmd.go.th/weather/region/northern).
3. **Edit `weather.json`** (everything written in the picture) and **`script.json`** (`say` is spoken, `subs` is displayed). Rewrite the sentences to fit the day: a rainy or hot day needs different advice, not just different numbers.
4. **Voice.** Already set to th-TH-NiwatNeural, the user's choice; no samples needed. See below.
5. **Stills.** `build.sh still`, then look at `test/sheet.png`.
6. **Build.** `build.sh all "<title>.mp4"`, then look at `test/final_sheet.png`. Send the clip, with a post caption (short text, 4-5 hashtags, sources).
7. **Cover.** The user also asked for one: fill `cover` in `weather.json` and run `"$(cat venv.path)" cover.py "<title>.png"` with `PYTHONUTF8=1`. Look at `test/cover_check.png`, which shows the 3:4 crop of the profile grid at small size. Keep the `~` on estimated temperatures.

## Honest numbers

- Say what is measured, forecast or estimated, on the card (`*_note`). No weather or PM2.5 station was found in Chom Thong district: its figures are model estimates ("ประมาณ", `~`), and dust comes from the nearest station, named on screen (Hot).
- The TMD station feed was empty until after 07:45 on 29 Dec 2026. Then the airport report does for the city at 07:00: `https://aviationweather.gov/api/data/metar?ids=VTCC&hours=5` (0000Z = 07:00), labelled สนามบินเชียงใหม่.
- If this morning's summit reading is not published yet, give yesterday's and say so in both voice and picture. Never present an old value as today's.
- Open-Meteo runs low for daytime highs here (27 Dec 2026: 27 against 30.9 measured in the city). Prefer the TMD regional range.
- Air4Thai values are 24-hour averages; the Thai limit is 37.5.

## Voice: correct, natural Thai, male

The user asked for a **male** voice that speaks **correct Thai and sounds natural**, and was not fully satisfied with ko-KR-HyunsuMultilingualNeural in the first weather clip. What was found with that script:

| Male voice | Pauses on punctuation, one take per scene | One take per sentence |
|---|---|---|
| th-TH-NiwatNeural (native Thai) | 17 of 25 | 25 of 25 |
| en-US-BrianMultilingualNeural | 20 | 20 |
| en-AU-WilliamMultilingualNeural | 14 | 13 |
| ko-KR-HyunsuMultilingualNeural | 25 | not measured |

- The example is set to Niwat with `"takes": "sentence"`: each sentence is spoken whole and joined with `sentence_gap` seconds of silence. The user heard the samples and chose this as the main voice on 28 Dec 2026. Use it without asking again, at `+0%`. Only if they ask for another voice, make samples with `build.sh voices VOICE...`.
- Never use a negative rate and never cut inside a sentence. The user rejected Niwat when it was slowed and cut up.
- Transcribing with Whisper does not settle pronunciation: it wrote เช้า as ชาว for every voice, the native one included. You cannot hear the result, so ask the user which particular words sound wrong, fix those, and note the fix here.
- Punctuate for speech: comma for a short breath, full stop between sentences, `?` and `!` where meant. No space inside a number or between a number and องศา. Write numbers as `{key}`: they become Thai words from `weather.json`. If a word is misread, spell it as it sounds in `say` and `subs` alike, or choose another word.
- th-TH-PremwadeeNeural (female) fails on the service.

**Known spellings for th-TH-NiwatNeural** (`say_as`; copy the ones the script needs, all measured or judged by the user):

| Word | Send | Why |
|---|---|---|
| คอมิก | คอหมิก | the user, 28 Dec 2026: "อ่านว่า คอ มิก ไม่ใช่ คอมิ๊ก". Plain คอมิก comes out identical to คอมิ๊ก (rising); คอหมิก falls like คลินิก |
| ดาร์กโฮลด์ | ดาร์กโฮลส์ | the user, 28 Dec 2026: read it the Thai way, "ดาร์ก โฮล", not like English. ดาร์กโฮล itself comes out identical to ดาร์กโฮน; with โฮลส์ the ล is there and no ส is heard. One word: with a space the second part is clipped |
| มาร์เวล | มาร์เวลล์ | final ล, not น |
| อัลตรอน | Altron | plain spelling = อันตรอน |
| อิลลูมินาติ | อิลลูมินา ติ | plain ending is read นาด; never ตี้ |
| สเตรนจ์ | สะเตรนจ์ | |
| องศา | \u200bองศา | 29 Dec 2026: หก, สี่, กี่ ran into it (สิบหกองศา heard as สิ-ฟอง-ศา). Keep this in `say_as` for every weather clip |
| วิชานติ | วิชาญ ติ | the user, 28 Dec 2026: วิ-ชาน-ติ, not วิ-ชา-นิต. Plain วิชานติ comes out as วิชานิต. วิชาญติ works inside a sentence, but before a pause ติ goes silent as in ชาติ; the space cures both. `gap.py` of thai-story-2d-video must show a silent gap of 50 ms or more at 65-80% of the word |
| คธอน | คะธอน | |
| วาร์เน | วาเน | |

ดอร์มัมมู, คลีอา, อกาม็อตโต, แวมไพร์, อเวนเจอร์ส, รถชน read properly as written. Other loan words in -มิก/-นิก/-ริก may rise the same way as คอมิก: write them with ห (หมิก, หนิก) when they do.

**Word splits.** The voice cuts Thai into words by itself and can get it wrong (แม่มดรุ่นเดียว read แม่ม-ดรุ่น). After the voice is made run `node split_check.js` in the work folder and read every CUT and LUMP line; fix with `say_as` and `\u200b` (no sound, no pause) between the words. Only a CUT next to a foreign name may stay.

**Reading check, required before every full build.** For an unusual name, voice the plain spelling and the suspected misreading in the same sentence: if their loudness curves match, the voice misreads it (วิชานติ slipped through because the odd transcript was blamed on the transcriber). A short last word followed by a full stop was read as an abbreviation (คน. → คอ-นอ, ฝน. → ฝอ-นอ); the user was upset and asked that it never happen again. `narrate.py` now drops the closing full stop, and `read_check.py` (run it right after `narrate.py build`) fails if such a word still has two beats: fix the wording, do not skip the check. Then transcribe the narration and compare it with the script line by line; explain or fix every added or missing syllable. Misread names go in `say_as` in `project.json`.

## Files

- `script.json`: `voice`, `rate`, `takes`, `sentence_gap`, `word_shift` (last figure from `pause_check.py`), optional `mood` (`hopeful` or `mystery`) and `sfx`; `scenes` with `say`, `subs`, optional `lead` and `tail` in seconds. `subs` markup: `;` next caption, `/` new line, `|` next word group, `*` yellow, trailing `_` a space. It must contain exactly the words of `say`. Keep each line under 800 px, which `subs.py` prints.
- `weather.json`: chips are `{icon, label, cue}`; `cue` is the spoken word that makes the chip appear. Icons: `clear cloudy fog wind norain rain cold hot`. At most two chips in the city scene and three in the main scene. Leave `frost` empty when there is none.
- `scene.js`: one function per scene, drawn on canvas: 1 title with sunrise, 2 Chiang Mai city gate, 3 Chom Thong temple and fields, 4 Doi Inthanon, 5 dust, 6 closing. `at(scene, 'word')` gives the time a word is spoken, so a cue missing from `say` stops with an error: change both together. In scene 3 the jacket goes on at `เสื้อ`, in scene 5 the mask at `ใส่`. `person()` takes `mouth, wave, jacket, mask, shiver, hug, breath`. For rain, heat or another district redraw the sky and landmark of that scene.
- Text and cards go inside `hud(()=>...)`, which stays still while `CAM` moves the picture; `TR` lists the five scene changes (cloud whip iris lift fog). Change the order, the camera, the outfit colours in `person()` and the opening line from one day to the next.
- `mk_sfx.py` places about 20 effects on spoken words: keep its cues in step with `script.json`. `score` names the music in `score.py`; `ranat` (wooden xylophone, G pentatonic) was used on 29 Dec 2026, so pick or write another when the user tires of it.
- `python tiktok_check.py test/tk.png 1:3 2:4` (scene:second) draws the app over stills, for checking only; `python smooth.py CLIP.mp4` finds jumps.
- Keep subjects above y = 1185. Captions sit around y 1320.

**Background at one steady level.** The user, 29 Dec 2026, after clip 15: "ปรับเสียงพื้นหลังให้สม่ำเสมอ ตอนนี้ เวลาไม่พูดเสียงมันดังขึ้นมา". `audio.py` used to raise the music about 11 dB in every pause; now it stays at one level and evens out loud and quiet sections. It prints `STEADY BED?`: that line must say ok (within 2 dB) before delivery. Never bring back ducking that lets the music swell between sentences. The user heard this level in the Talokan clip (16) and chose it for all later clips ("กำลังดี", 29 Dec 2026): voice about 18 dB over the music in the speech band. Keep `M*db(-8.5)` and do not ask about it again.

**New sound and a new look for the day, every time** (the user, 29 Dec 2026). Before the build: write a new style in `score.py`, set `S['score']`, and make a new effects file (`fx_dawn.py` of 30 Dec is in that day's work folder, hooked into `audio.py` with one `exec` line); `python fresh_check.py` must say `SOUND NEW? ok`. Run `python phon.py "word=right|wrong"` on doubtful words. Used: `ranat` (29 Dec), `sueng` (30 Dec). Also change the presenter's clothes, the opening line, the scene changes and the camera.

## Before the user posts

Say that you could not listen to it, mention TikTok's AI-generated label, and that the voices come from Microsoft through `edge-tts`, an unofficial client, if they plan commercial use.

## Keep text clear of TikTok's interface

Measured from the user's iPhone on 28 Dec 2026: the app covers y < 253 (tabs), x > 900 from y 990 down (buttons) and y > 1595 (name, caption), and tall phones crop about 52 px off each side. All text belongs in x 80-900, y 262-1560. Captions sit at centre x 480, y 1320, lines up to 800 px. The picture stays full screen: move only the text, never add a frame or shrink the art. The example `scene.js` follows this since 29 Dec 2026. The zones are drawn in `tiktok_check.py` of the thai-story-2d-video skill.

Finished clips go to `<project>/คลิปพร้อมโพสต์/NN <title>/` with the cover and `แคปชันโพสต์.txt`, numbered after the last one.
