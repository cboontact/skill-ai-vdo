"""ear.py SENTENCE...   speaks each sentence with Niwat, prints its loudness picture (10 ms a mark) and what an English and a Thai ear write down"""
import sys,asyncio,edge_tts,subprocess,numpy as np,imageio_ffmpeg; from faster_whisper import WhisperModel
FF=imageio_ffmpeg.get_ffmpeg_exe()
async def one(s,sem):
    async with sem:
        for r in range(5):
            a=b''
            try:
                async for x in edge_tts.Communicate(s,'th-TH-NiwatNeural').stream():
                    if x['type']=='audio': a+=x['data']
                if a: break
            except Exception: await asyncio.sleep(1+r)
    return np.frombuffer(subprocess.run([FF,'-v','error','-i','-','-ac','1','-ar','16000','-f','f32le','-'],input=a,capture_output=True).stdout,np.float32)
async def go(): sem=asyncio.Semaphore(5); return await asyncio.gather(*[one(s,sem) for s in sys.argv[1:]])
A=asyncio.run(go()); m=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=6,local_files_only=True)
for s,x in zip(sys.argv[1:],A):
    v=np.array([np.sqrt((x[q:q+160]**2).mean()) for q in range(0,len(x)-160,160)]); v/=v.max(); k=np.nonzero(v>.05)[0]
    print(s,'|',''.join('_' if q<.05 else '.' if q<.2 else 'o' if q<.5 else '#' for q in v[k[0]:k[-1]+1]) if len(s)<60 else '')
    print('   ',*[f"{l}: {' '.join(z.text.strip() for z in m.transcribe(x,language=l,beam_size=3,temperature=0,max_new_tokens=40)[0])}" for l in('en','th')],sep=' / ')
