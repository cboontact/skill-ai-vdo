---
name: thai-story-2d-video
description: Makes a finished vertical (9:16) Thai storytelling or explainer clip for TikTok/Reels/Shorts in flat 2D animation, 1-3 minutes - checks the facts, writes the Thai script, male Thai narration, animated characters and scenes, word-pop subtitles placed clear of TikTok's buttons, background music, cover image, post caption, all in a numbered folder. Use it whenever the user asks for a 2D clip (แอนิเมชัน 2 มิติ, การ์ตูน 2 มิติ), เล่าเรื่อง, สรุปเรื่อง, สรุปเหตุการณ์, "...คืออะไร", ตำนาน, ประวัติศาสตร์, สรุปหนัง/คอมิก, or wants to change a clip or cover made this way. For weather reports use thai-weather-2d-video; for 3D use thai-tiktok-3d-video.
---

# Thai story clip in 2D

1080x1920, 30 fps, up to 3 minutes. The user called the example (Incursion, 2:51, 28 Dec 2026) "เริ่ดมาก": keep its look, voice and layout. A full build of it took 3:47 minutes.

## Steps

1. **Folder.** `scripts/setup.sh "<project>/_work_<topic>" [earlier work folder]`. Without the second argument it starts from `example-incursion`. Needs Microsoft Edge. Run the rest inside that folder.
2. **Facts.** Search first and keep the sources; one page is not enough for a claim that sounds surprising. Say in the clip what is legend, fiction or unproven. Do not cite or name film directors in the clip ("ไม่ต้องอ้างถึงผู้กำกับอีกแล้ว", 28 Dec 2026): tell the story itself; sources go in the small credit and the caption. Warn of spoilers before telling an ending, and tell the user if a story resembles a film now in cinemas.
3. **Script.** `mk_script.py`: one `(say, subs)` pair per scene, optional third value for extra seconds at the end. About 16 scenes make 2:50. Scene 1 is the hook, the last asks a question for the comments. **Do not open with "ถ้า"** (the user, 28 Dec 2026: "ไม่ต้อง ขึ้นต้นด้วย ถ้า ทุกคลิป มันน่าเบื่อ"). Read the first line of the last few clips and open another way each time: a startling fact, a thing on the screen ("หนังสือเล่มนี้…"), a moment of action, a line about a person. The caption's first words too. Then `build.sh voice`. `DIFF` means `subs` does not match `say`.
   Keep it evergreen: no film promotion at the end and no time-bound lines ("ตอนนี้", "กำลังฉาย", "ล่าสุด", "ปีนี้"), in the clip or the caption, so it does not look old later. Go from the ending straight to the comment question. A fact with its year is fine.
4. **Scenes.** Rewrite `scenes.js` (one function of `t` seconds per scene) and `mk_sfx.py` (effects and music sections) for the new story.
5. **Check.** `build.sh check a 1:2 1:8 2:4 ...` (scene:second) draws stills and captions under a mock of the TikTok interface. Look at every scene at two or more moments and fix overlaps before the full build.
6. **Cover.** Rewrite `cover.js`, `build.sh cover`, look at `test/cover_check.png` (profile-grid crop). Make it without being asked. Title within y 240-1680, few large shapes.
7. **Build.** `build.sh all "<title>"` in the background; tell the user it takes some minutes. Look at frames of the finished file, not only the stills.
8. **Deliver.** Write `caption.txt` (short text, 4-5 hashtags, sources), then `build.sh deliver "<title>"`: clip, cover and caption go to `คลิปพร้อมโพสต์/NN <title>/`, numbered after the last one. Send the clip and cover.

## Keep text clear of TikTok's interface

Measured from the user's iPhone. The app covers y < 253 (tabs), x > 900 from y 990 down (buttons) and y > 1595 (name, caption). Tall phones also crop about 52 px off each side, and every phone differs.

- Text: x 80-900, y 262-1560. `V()` (title) and `lab()` (pill) already push themselves below the tabs; a pill at y 435-450 is treated as the second line under a title and lands at 492. Anything drawn with `txt()` or `clock()` is not moved for you.
- Captions sit at centre x 480, y 1320, lines up to 800 px; `cues.py` lists lines that are too wide.
- The picture stays full screen. Do not add a frame or shrink the art to make room: the user rejected that and wants only the text moved.
- The check sheets with the red mock are for your own checking. Show the user clean full-screen frames only: the mock was mistaken for a frame.
- Main art between y 480 and 1190. Paint backgrounds past the edges.

## Voice

th-TH-NiwatNeural, `+0%`, one take per sentence, chosen by the user: do not offer samples again. Never slow it or cut inside a sentence. Comma for a short breath, full stop between sentences, `?` and `!` where meant; numbers written as words. You cannot hear the result: ask the user to listen to unusual names, and if one is wrong, respell it in `say` and `subs` alike.

**Foreign names must be read properly** (the user complained on 28 Dec 2026 that มาร์เวล came out as "มาเวน"). Thai spelling makes the voices say a final ล as N and split rare clusters. List such words in `say_as` in `mk_script.py`: `{word: spelling sent to the voice}`; captions and cues keep the real word. Known: มาร์เวล→มาร์เวลล์ (both voices), ดาร์กโฮลด์→ดาร์กโฮลส์ (Thai-style reading with a real ล), วาร์เน→วาเน, คธอน→คะธอน, สเตรนจ์→สะเตรนจ์ (Niwat), อิลลูมินาติ→"อิลลูมินา ติ" (written plainly the ending is read นาด as in ชาติ; never ตี้, the user rejected it). Before the full build go through every foreign name in the script, try spellings, and compare with `python say_check.py WORD...`. Words that are properly N in Thai (จักรวาล) stay as they are.

**Known spellings for th-TH-NiwatNeural** (`say_as`; copy the ones the script needs, all measured or judged by the user):

| Word | Send | Why |
|---|---|---|
| แม่มดรุ่น…, แม่มดใจร้าย | แม่\u200bมด\u200bรุ่น…, แม่\u200bมด\u200bใจร้าย | the user, 28 Dec 2026: "อ่านว่า แม่ มด รุ่น เดียว ไม่ใช่ แม่ม ดรุ่น เดียว". The voice cuts sentences into words by itself and got it wrong; U+200B marks the border without sound or pause |
| คอมิก | คอหมิก | the user, 28 Dec 2026: "อ่านว่า คอ มิก ไม่ใช่ คอมิ๊ก". Plain คอมิก comes out identical to คอมิ๊ก (rising); คอหมิก falls like คลินิก |
| ดาร์กโฮลด์ | ดาร์กโฮลส์ | the user, 28 Dec 2026: read it the Thai way, "ดาร์ก โฮล", not like English. ดาร์กโฮล itself comes out identical to ดาร์กโฮน; with โฮลส์ the ล is there and no ส is heard. One word: with a space the second part is clipped |
| มาร์เวล | มาร์เวลล์ | final ล, not น |
| อัลตรอน | Altron | plain spelling = อันตรอน |
| อิลลูมินาติ | อิลลูมินา ติ | plain ending is read นาด; never ตี้ |
| สเตรนจ์ | สะเตรนจ์ | |
| วิชานติ | วิชาญ ติ | the user, 28 Dec 2026: วิ-ชาน-ติ, not วิ-ชา-นิต. Plain วิชานติ comes out as วิชานิต. วิชาญติ works inside a sentence, but before a pause ติ goes silent as in ชาติ; the space cures both. `gap.py WORK วิชานติ` must show a silent gap of 50 ms or more at 65-80% of the word |
| วาคานด้า | \u200bวา\u200bคาน\u200bด้า\u200b | the user chose วาคานด้า (the Thai film title), not วากานด้า, 29 Dec 2026; without the marks the voice cuts it วาคาน\|ด้า or ดินแดนวา\|คาน |
| คธอน | คะธอน | |
| วาร์เน | วาเน | |

ดอร์มัมมู, คลีอา, อกาม็อตโต, แวมไพร์, อเวนเจอร์ส, รถชน read properly as written. Other loan words in -มิก/-นิก/-ริก may rise the same way as คอมิก: write them with ห (หมิก, หนิก) when they do.

**Reading check, required before every full build** (the user was upset on 28 Dec 2026 that คน was read คอ-นอ and asked that it never happen again):
1. `narrate.py` drops the closing full stop of each sentence, because "คน." is read as the abbreviation ค.น. Never put a full stop right after a short word anywhere else. `build.sh voice` then runs `read_check.py`, which stops the build if a two-letter word without a vowel sounds like two syllables. Do not bypass it.
   `split_check.js` runs next and compares how the voice cut the text into words (`vo/words.json`) with a Thai dictionary. Read every CUT and LUMP line: a CUT such as แม่ม|ดรุ่น is a sure misreading, a LUMP of two real words (แม่มดใจร้าย) often is. Fix both with `say_as` and `\u200b` between the words, voice again. Only a CUT next to a foreign name may stay.
2. Run `build.sh listen` and compare every line with the script. The transcriber misspells much, but a word that comes back with extra or missing syllables (คน→"ขอหนอ", อิลลูมินาติ→"อิลลูมินา") is a real misreading: respell it with `say_as`, voice again, listen again. Do not change the vowel length or tone of a name to make it clearer. Foreign names are read the way Thai people say them, not with an English accent (the user, 28 Dec 2026, on Darkhold). To tell whether a final sound is there, compare with the word written without it. Say years in full (หนึ่งพันเก้าร้อยเจ็ดสิบสอง).
   A name the transcriber writes in an odd way is not proof of a transcriber mistake. It wrote "วิชานิ", I called that fine, and the user found the voice really said วิ-ชา-นิต. For each such name voice the plain spelling and the suspected misreading in the same sentence: if their loudness curves match, the voice misreads it. Never add a word to "read properly" without that test.
3. In the closing message name the words that could not be settled this way, so the user knows what to listen for.

Female voice, only when the user asks: tested 28 Dec 2026, the native th-TH-PremwadeeNeural drops the connection on every real sentence; en-US-AvaMultilingualNeural and en-US-EmmaMultilingualNeural read Thai and give word times. Use ค่ะ/นะคะ in the script.

`subs` markup: `;` next caption, `/` new line, `|` next word group, `*` yellow, trailing `_` a space. It must contain exactly the words of `say`.

## Drawing

`scene.js` is made from `base.js`, `lib.js`, `lib2.js`, `lib3.js`, `lib4.js`, `lib5.js`, `lib6.js`, `lib7.js`, `lib8.js`, `lib9.js`, `lib9b.js` and `scenes.js`; edit those, never `scene.js`.

- Timing: `at(scene,'word')` is the second a word is spoken; `since(t,t0)` pops something in, `off(t,t0)` fades it out just before t0, `ss()` eases, `mix()` blends, `al(alpha,fn)` and `at0(x,y,scale,fn,rot)` wrap drawing.
- `base.js`: `sky sun cloud ridge tree pine ground rr circ ell poly path txt`.
- `lib.js` (history, legends): `folk` (medieval people), `room arch candle shelf book flask desk chest coin stone houses church shome moon stars smoke bubble pcard cross`.
- `lib2.js` (modern, space, films): `guy` (modern person: `up wide shut glass long shirt hair la ra lh rh`), `sil` (plain hero silhouette: `cape hood eyes rim`), `earth uni crack shatter boom flash space city clock btn bomb gem table warn`.
- `lib3.js` (magic): `wd` (adult witch, auburn hair, crimson coat: same options as `guy`), `wis` (magic swirl), `cir` (magic circle), `heart die comic clap mount town rain`.
- `lib4.js` (villain, castle): `dm` (hooded ruler in iron mask: `face laugh crown robe pow eye la ra lh rh`), `mask VI RE MO FA2 band devil castle flames snow gear portal patch hall`.
- `lib5.js` (robots, romance): `vs` (synthetic man, red face, green suit, yellow cape: `white tear smile shut wide a pow la ra lh rh`), `WB veil` (bride), `VG` (synthetic wife), `ult` (robot villain), `wm` (hero in shades), `titan`, `pieces` (cuts a figure apart), `hm` (suburban house). `wd` takes `smile` too: with `shut` alone she looks sad.
- `lib6.js` (magic): `man` (adult in robe and cloak, many options) with presets `DS` (sorcerer: grey temples, goatee, red cloak; `eye3`), `AO` (old bald master), `VN`, `VP` (vampire); `ML` (sorceress queen), `cth` (horned elder god), `ww` (werewolf), `grf` (griffin), `bk` (spell book, `'V'` light or `'D'` dark, 0 closed to 1 open), `scr`, `soul`, `bat`, `hnd` (hand, fingertips blacken), `ped`, `shield`, `bolt`.
- `lib7.js` (doctor and sorcerer): `DR` (surgeon), `HB` (bearded drifter, bandaged hands), `YS` (young sorcerer), `MD` (green-robed rival), `CL` (white-haired sorceress in purple), `dom` (flame-headed lord, `ann` annoyed), `mless` (rock brute), `slr` (sailor), `hb` (bandaged shaking hand), `cape eyam sanc car brain scal magn chain tape`, and backgrounds `bg dk lt nb`, `fl` (float). `man` also takes `ang` (angry) and `tear`.
- Every other woman made from Wanda's figure with `reco()` (Clea, Morgan le Fay, the variants) needs `'HX=1':'HX=0'`, her own colours, and a different hair or dress shape. After any change to `wd()`, draw all of them with `pose.py` and look: Clea once went out in Wanda's headpiece and red coat (the user saw it). `reco()` now stops when a colour to replace is not found.
- `wd()` in `lib3.js` draws two roles, and the user wants the right one in every shot, never the headpiece throughout. Default: the Scarlet Witch (red two-pointed headpiece, corset, gloves, standing collar) for spells, battles, being in costume or under the book's influence. `plain:1`: Wanda (long auburn hair, red coat, black dress, belt) at home, with her children, in love, grieving, and in film events before she takes the name. `c`/`cd` recolour the coat for another world's Wanda, whose body it stays when she is possessed; `WB` is the bride. Decide role by role from the script before drawing, and change within a shot only behind a `flash`. The headpiece reaches 172 units above the head: keep hearts, pills and bubbles clear of it. The same goes for any character with a civilian and a costumed self. `pose.py WORK OUT.png "JS"` draws a figure large in one still.
- `lib8.js` (many universes): `AC` (teen in a denim jacket), `sdoor(x,y,r,t,fn)` (star-shaped door, `fn` draws what is seen through it), `star5`, `octo` (one-eyed tentacle beast), other versions of the sorcerer `DF` `D8` `SI` (corrupted) `ZB` (undead, `souls`), `note` (music note), `ilhall`+`bench` (six guardians), `ruin` (broken world), `crash2(t,k)` (two worlds colliding). `wd` also takes `c`, `cd` (coat colours) for another version of Wanda.
- `lib9.js` (the all-seeing amulet): `eya(x,y,s,open,t,{c,look,gem,rays,chain,dim})`, `beam` (cone of light), `tring` (ring of time), `kclock`, `TG` (tiger-headed mage) and `worm` (giant caterpillar), both forms of Agamotto, `VD` (Doctor Voodoo) with `staff`, `apple(x,y,s,eaten)`, `stupa` (shrine with painted eyes), `shad` (shadow creature), `mind` (head in profile, `fn` draws the thought), `frame` (old film frame).
- `lib9.js`, second half (Agatha Harkness, clip 13): `AW` (series witch, violet), `AS` (1693), `AN` (Agnes, neighbour), `AGH` (ghost), `AOL` (comic, old teacher), `AY` (comic, young again), `DTH` (Death, half skull), `NSC` (Nicholas Scratch) with `gst`, `NIC` (little son), `BIL` (Billy, `pow:1`), `COV` (hooded witch, `frown:1 shut:1`), `cat`, `beast`, `seven`, `road` (glowing path), `locket`, `flamelet`. `folk` takes `frown` and `shut`.
- `lib9b.js` (Wakanda, clip 14): `wk` (dark-skinned adult; hair `h`: short twist bun bald braids mohawk; `long bare armour fur beard goat claws crown cloak fem ang smile wide shut pow la ra lh rh`) with presets `KT` (T'Challa in civilian black), `KM` (Killmonger), `SU` (Shuri), `DM2` (Dora Milaje), `MB` (M'Baku), `BA` (first king before the suit); `BP` (Black Panther suit: `hot` violet lines, `gold` rival suit, `old` first king), `bast`, `herb`, `ore(x,y,s,t,dead)`, `rshield`, `ham`, `meteor`, `spear`, `thr` (throne), `crate`, `fire`, `gal`, `paw`, `gor`, `cow hut acac bird`; backgrounds `sav` (savanna), `wcity(t,rise,night)` (golden city with train), `falls` (waterfall arena), `veild` (dome of illusion), `flyr` (aircraft).
- Bolts, books and floating objects: keep them off faces and off the label; draw them beside the figure or before it.
- `ear.py 'sentence' ...` speaks spellings side by side and shows their loudness curves.
- `check_final.sh CLIP.mp4` checks the finished MP4 (`smooth.py`, `fin.py`) and draws `test/fin0.png`, `fin1.png`.
- Moods: `mystery` (calm), `tense` (dark), `hopeful` (warm). Change mood where the story turns. Effects are the functions in `audio.py`.

## Movement (the user, 28 Dec 2026: "อยากเพิ่มเฟรมเข้าไปอีก มันเริ่มจะน่าเบื่อแล้ว ภาพ 2D แบบนี้ มันเดิม ๆ ให้ดูไหลลื่นหน่อย")

"เฟรม" here means frames per second and motion, not a border. The user called the result (clip 12, Eye of Agamotto) "เริ่ดแล้ว". Every new clip uses this:

- `fps=30` in `mk_script.py` (`setup.sh` sets it, also in a folder copied from a 60 fps clip). The user, 28 Dec 2026, after clips 08-13 at 60: "ครั้งต่อไปทำ 30 เฟรมก็พอนะ มันทำงานช้า". Use 60 only when asked. All scripts read it; without it they stay at 24. Keep the moving camera and the varied scene changes: they are what made the clips lively.
- `cam.js` next to `sc.js` (model: `example-incursion/cam_eye.js`); `mk.sh` then joins `motion.js` in place of `tail.js`. `CAM[i]=a=>({k:[[time,zoom,x,y,seconds],...],hit:[[time,px],...]})` moves the camera on the spoken words (`a(scene,'word')`) and shakes on impacts; three to eight moves a scene. x,y is the point brought to the centre of the screen (540,860); a larger y lifts the picture, a smaller y lowers it.
- `TR[i]` is how scene i+2 comes in: `eye portal zoom whip lift strips slash`. Never the same one twice running.
- Figures breathe, shift their weight and blink softly by themselves; `sun moon stars city mount cloud houses tree` slide less than the front, and soft lights drift past the lens.
- `lab()` and `V()` stay still while the camera moves. Wrap any other text in `hud(()=>...)`.
- `node camorder.js .` finds camera moves out of order. With two figures on the screen keep the zoom at or under 1.06, or one is cut off; save the big zooms for a single figure. After the build run `python smooth.py CLIP.mp4`: no identical neighbours, and no jump above about 40 except a wanted cut. `u>.5?A:B` on a whole background jumps; cross-fade with `al(u,...)`, or blend the colours: `sky(CM([..],[..],u))`.
- After a change, `python render2d.py scene 6 7 && python finish.py CLIP.mp4 6 7` redoes only those scenes, if no spoken time moved; add the scene after each one, since its first second still shows the end of the changed scene (a 60 fps clip of 2:25 takes about 6 minutes in full).
- With the camera moving, check three to four moments a scene for heads behind labels, figures cut off at the side, and pills running into the captions.

## Music: a different score for each clip

The user, 28 Dec 2026: "รู้สึกว่ามันซ้ำ ๆ กันหมด ขอแตกต่างกันบ้าง". Clips 01-12 all had the same three pieces in D. Set `S['score']='<style>'` in `mk_sfx.py`; `score.py` then plays one steady pulse from first bar to last and the mood of each section decides what is played on it. Without it the old music comes back: do not use that again.

- Used so far: `waltz` (08: music box, electric piano, 3/4, F), `monk` (09: lute, harpsichord, flute, low choir, 6/8, E phrygian), `raga` (10: sitar, tanpura, tabla, 4/4, D), `chase` (11: biting strings, timpani, brass, theremin, 7/8, C minor), `tango` (13: accordion, violin, piano, castanets, 3-3-2, G minor), `savanna` (14: kora, balafon, talking drum, djembe, voices, 12/8, A / F# minor). The `score.py` of thai-tiktok-3d-video has an organ, a synth and a piano score (07).
- For a new clip write a new style function that suits the story, with another metre, key and leading instrument than the last clips; add it to `BAR` and `END`. The instruments in `score.py` can be combined in new ways.
- Check by numbers, since you cannot hear it: `tune_test.py` (each instrument in tune), `musiccmp.py A.wav B.wav ...` on the `audio/music.wav` of several clips (bar length, main notes, brightness), and `audio.py` prints voice over music, 16-18 dB in the speech band. Keep the plucked part under about 2500 Hz brightness.
- `python remix.py OLD.mp4 NEW.mp4` changes the sound of a finished clip.

## Sound effects

**Few and well placed.** On 28 Dec 2026 the user asked for more effects, got 411 in a 2:27 clip (every label, action and scene change had one) and found it annoying ("เยอะไปเลยทำให้ดูแล้วน่ารำคาญไปหน่อย"). It was cut to 74. Incursion, which they loved, has 140 in 2:51, mostly soft pings.

- About 4-6 a scene, 70-140 in a clip. One sound for each moment that matters in the story, quiet between them. Variety comes from the kind of sound, not the number.
- No sound on labels, captions or every scene change. Do not stack three on one moment, and do not repeat harsh ones (`buzz zap glass stamp growl`) within a scene. `example-incursion/mk_sfx_moments.py` is the model.
- To change only the sound of a finished clip: edit `mk_sfx.py`, run it, `mkproject.py` and `audio.py`, then `python remix.py OLD.mp4 NEW.mp4`. The picture is copied, so it takes about a minute.
- Kinds in `audio.py` (arguments: time first; `d` seconds, `g` loudness): `bass whoosh drop heart bubbles ping bed riser birds`, and `shimmer(t,d,g,up)` `spell(t,d,g)` `choir(t,d,g)` `beamx(t,d,g)` `portal(t,d,g)` `warp(t,g)` magic; `rew(t,d,g)` `tick(t0,t1,rate,g)` time; `growl(t,d,g,f)` `moan(t,d,g,f)` creatures; `boomx(t,g)` `zap(t,g,d,pan)` `glass(t,g)` `stamp(t,g)` `gong(t,g,f)` hits; `popp(t,g,f,pan) page pen bite chainx steps buzz` objects.
- `S['sfx_gain']=.75` in `mk_sfx.py` sets their level (.62 without it) and holds them under the voice in the speech band while a word is spoken. `audio.py` prints the result: the 74-effect mix has voice over effects 17 dB; the annoying one had 11.
- You cannot hear them: run `python fxlev.py` after adding a kind. It shows the loudness of each and how much lies above 300 Hz; a phone speaker plays little below that, so a deep effect needs some middle too. One that is 10 dB over the others usually has its arguments swapped.

## Rights

Do not retell a protected story scene by scene, and do not copy film or comic costumes, emblems, logos, posters or an actor's face. A named character still has to be recognisable: the user rejected a generic stand-in for Wanda. Draw an original cartoon with the character's general traits (hair, colours, type of clothing, powers), as `wd()` in `lib3.js` does, and look at a large still of it before drawing the scenes. Real people: drawings only, and nothing invented about them.

## Tell the user

You could not listen to it; anything not verified; TikTok's AI-generated label; and, for commercial use, that the voice comes from Microsoft through `edge-tts`, an unofficial client.

## Faster checks

Keep only the scene list in `sc.js` (from `const S=[` without the closing `];`) with the shared draw loop in `tail.js`; `mk.sh a1 1:2 1:5 -- a2 2:3 2:7` joins them into `scenes.js` and draws the sheets two at a time (24 stills in 10 s). A cue such as `at(11,'ทน')` also matches inside แทน: pick a longer cue.
