"""music_swap.py VIDEO.mp4 MIX.wav OUT.mp4   puts a new sound mix under a finished clip; the picture is copied untouched"""
import sys,re,subprocess,os,imageio_ffmpeg
FF=imageio_ffmpeg.get_ffmpeg_exe(); v,m,o=sys.argv[1:]; w=m.replace('.wav','_final.wav')
def ff(*a): r=subprocess.run([FF,'-hide_banner','-y',*a],capture_output=True); t=r.stderr.decode('utf-8','replace'); assert r.returncode==0,t[-500:]; return t
def loud(f): t=ff('-i',f,'-vn','-af','ebur128=peak=true','-f','null','-'); return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',t)[-1]),float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS',t)[-1])
for lim in (.70,.60,.50,.42):  # AAC can overshoot on low notes, so lower the ceiling until the encoded peak is safe
    g=-14-loud(m)[0]
    for _ in range(3):
        ff('-i',m,'-af',f'volume={g:.2f}dB,alimiter=limit={lim}:attack=3:release=80:level=false','-ar','48000',w); L=loud(w)
        if abs(L[0]+14)<.2: break
        g+=-14-L[0]
    ff('-i',v,'-i',w,'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart','-map_metadata','-1',o)
    if loud(o)[1]<-1: break
bad=ff('-v','error','-i',o,'-f','null','-'); n=re.findall(r'frame=\s*(\d+)',ff('-i',o,'-map','0:v','-c','copy','-f','null','-'))[-1]; print(o,n,'frames',loud(o),'errors:',bad.strip() or 'none')
