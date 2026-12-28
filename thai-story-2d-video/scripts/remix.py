"""remix.py IN.mp4 OUT.mp4   put a new audio/mix.wav into a finished clip without touching its picture"""
import subprocess,sys,re,imageio_ffmpeg
FF=imageio_ffmpeg.get_ffmpeg_exe(); src,out=sys.argv[1:]
def ff(*a): r=subprocess.run([FF,'-hide_banner','-y',*a],capture_output=True); return r.returncode,r.stderr.decode('utf-8','replace')
def loud(f): t=ff('-i',f,'-vn','-af','ebur128=peak=true','-f','null','-')[1]; return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',t)[-1]),float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS',t)[-1])
g=-14-loud('audio/mix.wav')[0]
for _ in range(3):
    ff('-i','audio/mix.wav','-af',f'volume={g:.2f}dB,alimiter=limit=0.84:attack=3:release=80:level=false','-ar','48000','audio/final.wav'); L=loud('audio/final.wav')
    if abs(L[0]+14)<.2: break
    g+=-14-L[0]
rc,e=ff('-i',src,'-i','audio/final.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart','-map_metadata','-1',out)
if rc: raise SystemExit(e[-800:])
md=lambda f: re.findall(r'MD5=\w+',subprocess.run([FF,'-v','error','-i',f,'-map','0:v','-c','copy','-f','md5','-'],capture_output=True).stdout.decode())
print(out,'loudness',loud(out),'picture unchanged:',md(src)==md(out)!=[])
