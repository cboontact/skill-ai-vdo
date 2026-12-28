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
print('letter-by-letter reading:', '; '.join(bad) if bad else f'none ({n} long short-words checked)'); sys.exit(1 if bad else 0)
