"""finish.py OUT.mp4 [SCENE ...]   frames/ + subs/ + audio/mix.wav -> finished 1080x1920 video, then checks it.
Scene segments are kept in seg/ and rebuilt every time, or only the scenes named after OUT; frames/ is never touched."""
import json, subprocess, sys, os, re, time, imageio_ffmpeg
from concurrent.futures import ThreadPoolExecutor
P = json.load(open('project.json', encoding='utf-8')); FF = imageio_ffmpeg.get_ffmpeg_exe(); out = sys.argv[1]; D = P['duration']; os.makedirs('seg', exist_ok=True); os.makedirs('test', exist_ok=True)
def ff(*a): r = subprocess.run([FF, '-hide_banner', '-y', *a], capture_output=True); return r.returncode, r.stderr.decode('utf-8', 'replace')
def loud(f): t = ff('-i', f, '-vn', '-af', 'ebur128=peak=true', '-f', 'null', '-')[1]; return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', t)[-1]), float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', t)[-1])
miss = [f for f in range(round(D * 24)) if not os.path.exists(f'frames/{f:05d}.png')]
if miss: raise SystemExit(f'{len(miss)} frames missing, first {miss[:5]}: finish rendering first')
gain = -14 - loud('audio/mix.wav')[0]
for _ in range(3):  # the limiter lowers loudness a little, so correct and repeat
    ff('-i', 'audio/mix.wav', '-af', f'volume={gain:.2f}dB,alimiter=limit=0.70:attack=3:release=80:level=false', '-ar', '48000', 'audio/final.wav'); L = loud('audio/final.wav')
    if abs(L[0] + 14) < .2: break
    gain += -14 - L[0]
ONLY = [int(x) for x in sys.argv[2:]]
def seg(i):
    s = P['scenes'][i]
    if ONLY and i + 1 not in ONLY and os.path.exists(f'seg/{i + 1}.mp4'): return 0
    return subprocess.run([sys.executable, 'post.py', 'seg', str(round(s['start'] * 24)), str(round(s['end'] * 24)), f'seg/{i + 1}.mp4', str(max(2, os.cpu_count() // 3))]).returncode
t = time.time()
with ThreadPoolExecutor(2) as ex: assert not any(ex.map(seg, range(len(P['scenes']))))
open('seg/list.txt', 'w').write(''.join(f"file '{i + 1}.mp4'\n" for i in range(len(P['scenes']))))
rc, err = ff('-f', 'concat', '-safe', '0', '-i', 'seg/list.txt', '-i', 'audio/final.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'faster', '-b:v', '9M', '-maxrate', '13M', '-bufsize', '18M', '-pix_fmt', 'yuv420p',
             '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-g', '48', '-c:a', 'aac', '-b:a', '256k', '-t', str(D), '-movflags', '+faststart', '-map_metadata', '-1', out)
if rc: raise SystemExit(err[-800:])
bad = ff('-v', 'error', '-i', out, '-f', 'null', '-')[1]; n = re.findall(r'frame=\s*(\d+)', ff('-i', out, '-map', '0:v', '-c', 'copy', '-f', 'null', '-')[1])[-1]
black = re.findall(r'black_start:[\d.]+', ff('-i', out, '-vf', 'scale=180:-1,blackdetect=d=0.3:pix_th=0.05', '-an', '-f', 'null', '-')[1])
ff('-i', out, '-vf', f'fps=24/{D},scale=250:-1,tile=12x2', '-frames:v', '1', 'test/final_sheet.png')
L = loud(out)
if L[1] > -1: print(f'WARNING: sound peaks at {L[1]} dBFS after encoding, it can crackle: lower the bass effects in project.json')
print(f'{out}: {n} frames of {round(D * 24)}, loudness {L}, decode errors: {bad.strip() or "none"}, black: {black or "none"}, {time.time() - t:.0f}s. Now look at test/final_sheet.png')
