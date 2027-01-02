"""Stops the build when a short word without a written vowel (คน ลง จบ ...) was read out letter by letter (คอ-นอ).
Such a reading has two loud beats with a dip between them; the proper reading has one.   read_check.py [WORK_DIR]"""
import json, re, sys, wave, numpy as np
from scipy.signal import butter, sosfiltfilt
d = sys.argv[1] if len(sys.argv) > 1 else '.'; w = wave.open(d + '/vo/raw.wav'); SR = w.getframerate(); a = np.frombuffer(w.readframes(w.getnframes()), '<i2').astype(float)
def beats(x):  # below 900 Hz only: the hiss of ช ฝ ส is not a syllable
    x = sosfiltfilt(butter(4, 900 / (SR / 2), output='sos'), x); h = int(.01 * SR); e = np.array([np.sqrt((x[i:i + 2 * h] ** 2).mean()) for i in range(0, len(x) - 2 * h, h)]); e = np.convolve(e, np.ones(3) / 3, 'same'); e /= e.max(); best = 0
    for i in range(3, len(e) - 3): best = max(best, min(e[9:i].max(initial=0), e[i + 1:].max()) - e[i])  # the first 90 ms are the opening consonant
    return best
bad = []; n = 0
for s, t0, t1, t in (x for x in json.load(open(d + '/vo/words.json', encoding='utf-8')) if len(x) == 4):
    if re.fullmatch('[ก-ฮ]{2}', t) and t[0] not in 'ฝฟ' and 'อ' not in t and t1 - t0 > .3:
        n += 1; v = beats(a[int(t0 * SR):int(t1 * SR)])
        if '-v' in sys.argv: print(s, t, round(t1 - t0, 2), round(v, 2))
        if v > .06: bad.append(f'scene {s} "{t}" at {t0:.1f}s')
W = [x for x in json.load(open(d + '/vo/words.json', encoding='utf-8')) if len(x) == 4]
# a consonant that the voice took as a word of its own is read as a letter: ดู|ม = "ดู มอ" (clip 34)
for k, (s, t0, t1, t) in enumerate(W):
    if t == 'อ' and W[k + 1:k + 2] and W[k + 1][3][:2] == 'มต': continue  # อมตะ is spoken อำ|มะ|ตะ, only its spelling is cut here
    if W[k + 1:k + 2] and re.match('[\u0e30-\u0e3a]', W[k + 1][3]): continue  # เม|ร|ิกา: only the spelling is cut, the next part starts with a vowel sign
    if re.fullmatch('[ก-ฮ]', t) and t not in 'ณธ': bad.append(f'scene {s} "{t}" read alone at {t0:.1f}s: respell the whole name')
# a rest inside a phrase: จอห์นนี เบลซ was cut by .9 s because its space stood between two say_as borders
try: C = [re.sub(r'\s', '', x['say']) for x in json.load(open(d + '/script.json', encoding='utf-8'))['scenes']]
except (OSError, KeyError): C = []
for s, c in enumerate(C, 1):
    q = [x for x in W if x[0] == s]; i = 0
    for x, y in zip(q, q[1:]):
        i = c.find(x[3], i) + len(x[3])
        if y[1] - x[2] > .3 and c[i:i + 1] not in tuple(',.!?"') + ('',): bad.append(f'scene {s} rest of {y[1] - x[2]:.1f}s between "{x[3]}" and "{y[3]}"')
print('letter-by-letter reading:', '; '.join(bad) if bad else f'none ({n} long short-words checked)'); sys.exit(1 if bad else 0)
