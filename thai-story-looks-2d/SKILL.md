---
name: thai-story-looks-2d
description: Makes a finished vertical (9:16) Thai story or explainer clip for TikTok/Reels/Shorts in one of three richer 2D looks - จอเงิน = A cinema light (แสงเงาแบบหนัง, no outlines, moonlight, fog, soft shadow), หมึกเดือด = B ink comic (คอมิกหมึกเข้ม, thick lines, black shadows, halftone dots), นิทานกระดาษ = C cut paper (กระดาษตัดซ้อนชั้น, layered paper with drop shadows) - with realistic body proportions and film-like shots, on the same voice, captions, music, cover and delivery pipeline as thai-story-2d-video. Use it when the user asks for จอเงิน, หมึกเดือด, นิทานกระดาษ, สไตล์ A, B or C, แสงเงา, ภาพแบบหนัง, ลายเส้นคอมิก, กระดาษตัด, a new or better drawing style, or wants to change a clip made this way. For หัวโต (big-head cartoon), ลายเส้นฮีโร่ (comic figures) or แต้มล้านนา (Lanna mural) use thai-story-2d-video.
---

# Thai story clip, three looks from one drawing kit

**The user's verdict on the first full จอเงิน clip (Magneto, 29 Dec 2026): "จอเงินแอบไม่สวยอะ เอาแบบเดิมอีกคลิปนึง".** The same story was then made again in หัวโต. So suggest หัวโต first; use จอเงิน only when the user names it, and then make it brighter and more colourful than clip 23 (see "Colour").

The user, 29 Dec 2026, bored of the cartoon look: "ที่จริงก็ดีทั้ง 3 แบบนะ แต่ขอลองแบบ A" and "เก็บสไตล์การวาดไว้ทุกแบบเลยนะ เก็บสกิลไว้ ค่อยมาเลือกเอาทีละงาน". So four looks are kept, and **the user chooses for each clip**: the cartoon (skill thai-story-2d-video), A, B or C. If the request does not name one, ask once, with `looks.jpg` (rows A, B, C) in the message.

Everything that is not drawing follows **thai-story-2d-video/SKILL.md: read it first**: facts, script, Thai readings, plain Niwat voice at +0%, TikTok-safe text, full screen without a frame, clips that stand alone and do not age, new music and new effects for every clip (`fresh_check.py`), cover, caption, numbered folder.

## Names

The user asked for a name for every look (29 Dec 2026).

| Name the user uses | Also | What it is |
|---|---|---|
| **หัวโต** (Big Head) รุ่น 1, 2, 3 | การ์ตูน, แบบเดิม | flat cartoon with big heads, skill thai-story-2d-video |
| **ลายเส้นฮีโร่** (Hero Line) | ลายเส้นเวน่อม | comic figures of clips 42-59, skill thai-story-2d-video |
| **แต้มล้านนา** (Lanna Mural) | แนวล้านนา, แบบกระซิบรัก | northern Thai temple mural, skill thai-story-2d-video |
| **จอเงิน** (Silver Screen) | A, แสงเงาแบบหนัง | cinema light, LOOK 0 |
| **หมึกเดือด** (Hot Ink) | B, คอมิกหมึกเข้ม | ink comic, LOOK 1 |
| **นิทานกระดาษ** (Paper Tale) | C, กระดาษตัด | cut paper, LOOK 2 |

## Steps that differ

1. `scripts/setup.sh "<project>/work/NN <short Thai topic>" A` (or B, C; a third argument is an earlier work folder). It runs the setup of thai-story-2d-video, takes out the cartoon libraries and puts in `cine.js`. The look is the number in the file `look` (0, 1, 2): changing it redraws the same scenes in another look.
2. Write `scenes.js`: `const S=[...]`, one function of `t` per scene. Best model: `example/scenes_magneto.js` (a whole clip, 16 scenes, about 75 shots); also `scenes_moon.js` (four scenes). All figures: `example/figures.js`, `example/people.js`. Cover: `example/cover_magneto.js`.
3. Stills: `python cst.py NAME scenes.js [A|B|C] 1:0.9 2:3.4 ...` draws up to about 20 moments in 7 seconds to `test/NAME.png`. With captions and the TikTok mock: `build.sh check`.
4. `build.sh voice | listen | cover | all | deliver` as before. There is no `cam.js`: camera and cuts are in the scenes.

## `cine.js`

- **Light first.** `lit(NIGHT|DAY|FIRE|HALL|DUSK, ()=>...)` sets where the light comes from (`x` 1 right, -1 left) and its key, half-tone, shadow and rim colours. Spread one to change it: `{...FIRE,x:1}`.
- **Shapes.** `cp(path, colour, {dx, b, rim, in})` is one lit shape: `dx` = how far light and shadow reach (8 small, 50 large), `b` = softness, `in` = what is painted on it. `st` strokes, `fl` fills, both with optional blur; `limb` tapered arm or leg; `folds`; `soft(blur, fn)`; `shine(x,y,r,c,a)` glow.
- **People.** `head(x,y,s,t,o)`: `eye` 0-1.3, `brow` -1 sad to 1 angry, `mouth` smile frown open, `talk`, `look`, `beard`, `hair` curl short none, `hc skin iris tilt k`. `bust(...)` = close-up with coat and tee. `man3(...)` = whole person, 7.5 heads: `la ra ll rl` = [away from the body, bend], `coat tee pants lh rh rot arm1`, face options in `f`. Draw new costumes and women's figures as new functions in the scene file or here.
- **`cine_people.js` (clip 23):** faces to spread into `head`/`bust`/`man3`: `ERIK` (a child: `kid:1` gives larger eyes, a shorter face and small shoulders; use it for every child, or it looks like a small adult), `ERIC`, `ERICF`, `CHAR`, `DOC` (glasses), `MUM`, `MAG`. More `hair`: side, slick, long (with `back:hairB(colour,length)` behind the head; in `bust` use `behind:`). `man3` also takes `skirt`, `hs` (head size, 1.4 for children), `behind`, `front`. Whole figures: `mag3 magB` (Magneto; `hat:helm(c,c2)`), `kid3 mum3 guard sil3` (dark figure with a rim of light: soldiers, crowds, groups), `headB helmB` (seen from behind), `wchair(x,y,s,()=>seat3(t,{..}))`, `hand3(x,y,s,skin,rot)`, `roll` (roll neck), `scarfF`.
- Things: `coin3(x,y,r,t,turn) gate3(x,y,w,h,bend,t) field3(x,y,r,t,k,c)` (magnetic field) `missile ship3 chessP suitc shoes cloth3 wire flameB`. Places: `camp3 office3(t,wrecked) under3 study3 beach3 house3(t,fire) school3 voidB(c1,c2,c3)`, `ashS`.
- Light for them: `GREY SEAL NOON RAGE SIL`.
- **Made for Moon Knight:** `hero3`, `skull`, `statue`.
- **Places:** `city3 roof3 dunes3(t,night) bed3 muse3 tomb3`, `moon3 stars3 clouds3 beam3 dust3`.
- **Shots:** `shots(t,[[0,fn],[t1,fn],[t2,fn,1]])` cuts with a short dissolve (1 = hard cut); `cam3(zoom,x,y,fn)`; `shake(t,t0)`. Aim at 3-5 shots a scene and mix sizes: face, middle, wide, a detail (a cuffed ankle, an eye lighting up).
- **Titles:** `TL(text,t,from,to,size)`: white with a gold line, no pill. Keep heads below about y 520 while one shows.

## Colour

See "Colour and detail" in thai-story-2d-video. In clip 23 two things came out weaker than in clip 22 (my own view; the user did not ask for a change): Magneto's red and purple costume on red and purple backgrounds sank into them, so put a red figure on deep blue or grey; and `FIRE` and `RAGE` light turned skin very dark, so for faces lift `amb`, e.g. `{...FIRE,amb:'#d8a078'}`. Keep one bright, clean light in most shots.

## Grave history (camps, war, killing)

Clip 23 shows a Nazi camp. Keep it dignified: no swastikas or insignia, uniforms and guards as dark shapes, no bodies, blood or gas. Show loss through things: a scarf falling through light, suitcases and shoes, candles. Say in the post text which part is fiction and that the camps were real.

## Choosing a look

| | Good for | Render |
|---|---|---|
| A cinema light | mystery, horror, space, sad stories | slowest: 7.5 min of drawing for a 2:42 clip, 12 min for the whole build (clip 23); the cartoon draws in about 1 min |
| B ink comic | action, villains, comics | about a third of A |
| C cut paper | myths, legends, history, gentle stories | about a third of A |

Check a new shape in the chosen look: blur does not exist in B and C, so a soft shadow becomes a hard one there.

**Voice.** A version with its own rate and pitch for each sentence was rejected: "เดี๋ยวเร็ว เดี๋ยวช้า นึกว่าคุยสองคน เอาแบบเดิมก่อน". Keep the plain reading.

## Spare looks (1 Jan 2027): stills only, not for use unless asked

Four more looks drawn as stills with Doom and Strange (close-up, full figure, fight). The user turned all four down for the next story ("ไม่เอา แต่เก็บสกิลไว้ก่อน"). Do not offer them again as new; use one only when the user names it. See `spare-looks/spare-looks.jpg`.

| Look | Code | Note |
|---|---|---|
| 1 เงาย้อนแสง | `c.js` `s1`; `fig` `bodyD` `bodyS` `beam` `ring` `fog` `ridge` | black figures with a lit edge; faces hardly show, hard to tell many people apart |
| 2 หนังตะลุง | `c.js` `s2`; `pier` `dots` `kan` `puD` `puS` `cloth` `rod` | pierced leather puppets in profile with one moving arm; little facial expression |
| 3 เกมพิกเซล | `c.js` `s3`; `px` `spr` (letter rows) `PAL` `ptx` | 180x320 canvas scaled by 6, fixed palette; health bars and speech boxes |
| 4 ตุ๊กตาดิน 3 มิติ | `d.glsl` `d.py` | matte clay, WebGL ray marching; `bt` 0 standing, 1 fight; hands are still balls |

Copy the folder into a work folder and run there with the venv python: `c.py 1 2 3` writes `s<look>_<scene>.png` and the sheet `t.png`; `d.py 1080 1920 6 out.png <scene 0-2>` draws the clay look. None has been animated, and none is joined to the clip pipeline yet: make a short moving test before a whole clip.
