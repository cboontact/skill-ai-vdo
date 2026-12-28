"""voice_check.py FILE.mp3|wav [...]  Transcribe with Whisper and compare with the script in project.json (0 = identical).
Useful for ranking voices and catching misread words. It cannot judge how natural a voice sounds: the user has to listen."""
import sys, re, json, subprocess, numpy as np, imageio_ffmpeg
from faster_whisper import WhisperModel
P = json.load(open('project.json', encoding='utf-8')); cl = lambda s: re.sub(r'[^\u0e00-\u0e7f]', '', s); ref = cl(''.join(s['say'] for s in P['scenes']))
m = WhisperModel('small', device='cpu', compute_type='int8', cpu_threads=6)
def dist(a, b):
    p = list(range(len(b) + 1))
    for i, x in enumerate(a):
        q = [i + 1]
        for j, y in enumerate(b): q.append(min(q[-1] + 1, p[j + 1] + 1, p[j] + (x != y)))
        p = q
    return p[-1]
for f in sys.argv[1:]:
    a = np.frombuffer(subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), '-v', 'error', '-i', f, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
    t = ' '.join(x.text.strip() for x in m.transcribe(a, language='th', beam_size=5, condition_on_previous_text=False)[0]); print(f'{f}: error {dist(ref, cl(t)) / len(ref):.3f}\n  {t}', flush=True)
