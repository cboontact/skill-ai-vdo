"""fin.py OUT.mp4   frames/ + audio/mix.wav -> 1080x1920, 30 fps, -14 LUFS; checks the result"""
import sys,re,subprocess,imageio_ffmpeg
FF=imageio_ffmpeg.get_ffmpeg_exe(); o=sys.argv[1]
def ff(*a): r=subprocess.run([FF,'-hide_banner','-y',*a],capture_output=True); t=r.stderr.decode('utf-8','replace'); assert r.returncode==0,t[-600:]; return t
def loud(f): t=ff('-i',f,'-vn','-af','ebur128=peak=true','-f','null','-'); return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',t)[-1]),float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS',t)[-1])
ff('-framerate','30','-i','frames/%05d.jpg','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','medium','-crf','16','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','test/v.mp4')
g=-14-loud('audio/mix.wav')[0]
for lim in (.72,.6,.5):
    for _ in range(3):
        ff('-i','audio/mix.wav','-af',f'volume={g:.2f}dB,alimiter=limit={lim}:attack=3:release=80:level=false','-ar','48000','test/a.wav'); l=loud('test/a.wav')[0]
        if abs(l+14)<.2: break
        g+=-14-l
    ff('-i','test/v.mp4','-i','test/a.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart','-map_metadata','-1',o)
    if loud(o)[1]<-1: break
t=ff('-i',o,'-vf','blackdetect=d=0.05:pix_th=0.03','-an','-f','null','-'); print(o,re.findall(r'frame=\s*(\d+)',t)[-1],'frames',loud(o),'black:',re.findall('black_start:[^ ]+',t) or 'none',re.findall(r'Duration: [\d:.]+',t)[0],'errors:',ff('-v','error','-i',o,'-f','null','-').strip() or 'none')
