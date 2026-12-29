"""smooth.py CLIP.mp4   finds stuck frames and hard jumps in a finished clip"""
import sys,subprocess,numpy as np,imageio_ffmpeg,json
F=imageio_ffmpeg.get_ffmpeg_exe(); r=subprocess.run([F,'-v','error','-i',sys.argv[1],'-vf','scale=90:160','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout
a=np.frombuffer(r,np.uint8).reshape(-1,160,90).astype(float); d=abs(np.diff(a,axis=0)).mean((1,2)); S=json.load(open('project.json',encoding='utf-8'))['scenes']
print(len(a),'frames; identical neighbours',int((d<.01).sum()),'median change',round(np.median(d),2))
j=[(round((i+1)/json.load(open('project.json',encoding='utf-8')).get('fps',24),2),round(d[i],1)) for i in np.argsort(-d)[:14]]; print('largest jumps',sorted(j)); print('scene starts',[s['start'] for s in S])
