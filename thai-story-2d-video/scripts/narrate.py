"""Thai narration from project.json.
  narrate.py sample VOICE [VOICE...]   whole script in each voice -> vo/sample_VOICE.mp3 (for the user to compare)
  narrate.py build                     takes for the chosen voice, placed on the timeline -> vo/raw.wav, vo/words.json
Each scene is one continuous take, or one take per sentence with "takes": "sentence" (better for th-TH-NiwatNeural, which rushes past full stops). Only silences the voice made itself are lengthened: cutting inside speech sounds robotic."""
import asyncio, edge_tts, re, json, sys, os, subprocess, wave, hashlib, numpy as np, imageio_ffmpeg
P = json.load(open('project.json', encoding='utf-8')); FF = imageio_ffmpeg.get_ffmpeg_exe(); SR = 48000; os.makedirs('vo', exist_ok=True)
SC = P['scenes']; RATE = P.get('rate', '+0%'); PITCH = P.get('pitch', '+0Hz'); BYSENT = P.get('takes') == 'sentence'; GAP = P.get('sentence_gap', .38)

AS = P.get('say_as', {})  # {word in the script: spelling sent to the voice}, for words it misreads; captions and cues keep the script's word
def spoken(text): return re.sub('|'.join(map(re.escape, sorted(AS, key=len, reverse=True))), lambda m: AS[m[0]], text) if AS else text
def unspoken(text, b):
    """word times of the respelled text -> the script's own words"""
    if not AS: return b
    cl = lambda s: re.sub(r'[\s\u200b.,!?…]', '', s); O = ''; at = []
    for x in re.split('(' + '|'.join(map(re.escape, sorted(AS, key=len, reverse=True))) + ')', text):
        o = cl(x); n = len(cl(AS.get(x, x))); at += [len(O) + (k if x not in AS else round(k * len(o) / n)) for k in range(n)]; O += o
    at.append(len(O)); i = 0; out = []
    for s, d, w in b:
        j = min(len(at) - 1, i + len(cl(w))); y = O[at[i]:at[j]]; i = j
        if y: out.append([s, d, y])
    if ''.join(x[2] for x in out) != O: raise SystemExit('say_as: words do not line up: ' + ''.join(x[2] for x in out) + ' | ' + O)
    return out
NODOT = lambda x: re.sub(r'\s*\.+\s*$', '', x)  # a closing full stop makes the voice read a short last word as an abbreviation: คน. -> ค.น.
def take_path(voice, text): text = 'nodot ' + spoken(text); return f"vo/{voice}_{hashlib.md5((RATE + PITCH.replace('+0Hz', '') + ('|s%s' % GAP if BYSENT else '') + text).encode()).hexdigest()[:8]}"
async def synth(voice, text, sem):
    p = take_path(voice, text)
    if os.path.exists(p + '.json'): return
    parts = re.split(r'(?<=[.?!])\s+', spoken(text).strip()) if BYSENT else [spoken(text)]
    got = await asyncio.gather(*[speak(voice, x, sem) for x in parts])
    if len(parts) == 1: a, b = got[0]; open(p + '.mp3', 'wb').write(a)
    else:  # whole sentences only, joined with silence; never cut inside a sentence
        out = []; b = []; t = 0
        for k, (a, w) in enumerate(got):
            f = f'{p}_{k}.mp3'; open(f, 'wb').write(a); x = pcm(f); os.remove(f); loud = np.nonzero(abs(x) > abs(x).max() * .012)[0]
            i = max(0, loud[0] - int(.03 * SR)); j = min(len(x), loud[-1] + int(.08 * SR)); x = x[i:j].copy(); n = int(.012 * SR); x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n)
            b += [[max(0, q - i / SR) + t, d, y] for q, d, y in w]; out += [x, np.zeros(int(GAP * SR), np.float32)]; t += len(x) / SR + GAP
        subprocess.run([FF, '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-b:a', '160k', p + '.mp3'], input=np.concatenate(out[:-1]).tobytes(), check=True)
    json.dump(unspoken(text, b), open(p + '.json', 'w', encoding='utf-8'), ensure_ascii=False)
async def speak(voice, text, sem):
    text = NODOT(text)
    async with sem:
        for k in range(4):
            a = b''; b = []
            try:
                async for x in edge_tts.Communicate(text, voice, rate=RATE, pitch=PITCH, boundary='WordBoundary').stream():
                    if x['type'] == 'audio': a += x['data']
                    else: b.append([x['offset'] / 1e7, x['duration'] / 1e7, x['text']])
                if a and b: break
            except Exception as e: err = e
            await asyncio.sleep(1.5 * (k + 1))
        else: raise SystemExit(f'{voice}: speech service failed 4 times; try another voice')
    return a, b
async def synth_all(voices):
    sem = asyncio.Semaphore(4); await asyncio.gather(*[synth(v, s['say'], sem) for v in voices for s in SC])
def pcm(path): return np.frombuffer(subprocess.run([FF, '-v', 'error', '-i', path, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)

def build(voice):
    N = int(P['duration'] * SR); out = np.zeros(N, np.float32); W = []; h = 240; bad = 0
    for n, sc in enumerate(SC, 1):
        p = take_path(voice, sc['say']); a = pcm(p + '.mp3'); b = [(s + P.get('word_shift', .07), d, t.strip('.,!?… ')) for s, d, t in json.load(open(p + '.json', encoding='utf-8'))]; b = [x for x in b if x[2]]
        txt = ''.join(x[2] for x in b); pos = np.cumsum([0] + [len(x[2]) for x in b]); st = sc['start'] + sc.get('lead', .35); end = sc['end'] - .15
        e = np.array([np.sqrt((a[k:k + h] ** 2).mean()) for k in range(0, len(a) - h, h)]); q = e < e.max() * .025; last = np.nonzero(~q)[0][-1] * h / SR + .06
        def tat(ci): i = min(int(np.searchsorted(pos, ci, 'right') - 1), len(b) - 1); return b[i][0] + b[i][1] * (ci - pos[i]) / max(1, len(b[i][2]))
        cuts = []; sh = 0; slack = end - st - last
        for ph, tg, cap in sc.get('cues', []):
            ci = txt.find(ph)
            if ci < 0: raise SystemExit(f'scene {n}: cue "{ph}" is not in the spoken text: {txt}')
            w = tat(ci); run = 0; best = (0, None); k1 = min(len(q), int((w + .12) * SR / h))
            for k in range(max(0, int((w - .38) * SR / h)), k1 + 1):
                if k < k1 and q[k]: run += 1
                else:
                    if run > best[0]: best = (run, (k - run / 2) * h / SR)
                    run = 0
            gap = best[0] * h / SR; ex = min(cap, max(0, tg - (st + w + sh)), max(0, slack - sh))
            if gap >= .07 and ex > .02: cuts.append((best[1], ex)); sh += ex
            print(f'  scene {n} "{ph}" spoken {st + w + sh:.2f}s, picture {tg:.2f}s')
        ed = [0] + [c[0] for c in cuts] + [len(a) / SR]; sh = 0
        for k in range(len(ed) - 1):
            g = a[int(ed[k] * SR):int(ed[k + 1] * SR)]; i = int((st + ed[k] + sh) * SR); m = min(len(g), N - i); out[i:i + m] += g[:m]
            W += [[n, round(s + st + sh, 3), round(s + d + st + sh, 3), t] for s, d, t in b if ed[k] <= s + d * .5 < ed[k + 1]]
            if k < len(cuts): sh += cuts[k][1]
        fin = st + last + sh; bad += fin > sc['end']; print(f"scene {n}: speech {st + b[0][0]:.2f}-{fin:.2f}s, scene ends {sc['end']}s", 'TOO LONG: shorten the text or raise rate' if fin > sc['end'] else 'ok')
    json.dump(W, open('vo/words.json', 'w', encoding='utf-8'), ensure_ascii=False)
    with wave.open('vo/raw.wav', 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out / abs(out).max() * .95 * 32767).astype('<i2').tobytes())
    if bad: raise SystemExit(1)

if sys.argv[1] == 'sample':
    asyncio.run(synth_all(sys.argv[2:]))
    for v in sys.argv[2:]:
        x = np.concatenate([np.concatenate([pcm(take_path(v, s['say']) + '.mp3'), np.zeros(SR // 5, np.float32)]) for s in SC])
        subprocess.run([FF, '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-b:a', '128k', f'vo/sample_{v}.mp3'], input=x.tobytes()); print(f'vo/sample_{v}.mp3', round(len(x) / SR, 1), 's')
else: asyncio.run(synth_all([P['voice']])); build(P['voice'])
