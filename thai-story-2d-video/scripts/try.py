"""try.py SENTENCE ...   ('·' = \\u200b, word border without sound) speaks each spelling with Niwat: how the voice splits it, the loudness of the first clause (10 ms a mark), what a Thai ear writes down.
Two spellings whose loudness lines match sound the same: compare a name with the spelling of the wanted reading and of the feared misreading."""
import sys,asyncio,edge_tts,subprocess,numpy as np,imageio_ffmpeg; from faster_whisper import WhisperModel
FF=imageio_ffmpeg.get_ffmpeg_exe(); T=sys.argv[1:]
async def one(s,sem):
    async with sem:
        for r in range(5):
            a=b'';w=[]
            try:
                async for x in edge_tts.Communicate(s.replace('·','\u200b'),'th-TH-NiwatNeural',boundary='WordBoundary').stream():
                    if x['type']=='audio': a+=x['data']
                    elif x['type']=='WordBoundary': w.append((x['text'],x['offset']/1e7,(x['offset']+x['duration'])/1e7))
                if a: break
            except Exception: await asyncio.sleep(1+r)
    return np.frombuffer(subprocess.run([FF,'-v','error','-i','-','-ac','1','-ar','16000','-f','f32le','-'],input=a,capture_output=True).stdout,np.float32),w
async def go(): sem=asyncio.Semaphore(4); return await asyncio.gather(*[one(s,sem) for s in T])
A=asyncio.run(go()); m=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=6,local_files_only=True)
def pitch(y):  # Hz each 40 ms
    o=[]
    for q in range(0,len(y)-640,640):
        s=y[q:q+640]-y[q:q+640].mean(); c=np.correlate(s,s,'full')[639:]; k=np.argmax(c[53:230])+53; o.append(f'{16000/k:.0f}' if c[k]>.45*c[0] and c[0]>.02 else '-')
    return ' '.join(o)
for s,(x,w) in zip(T,A):
    print(s); print('  ',' | '.join(f'{a} {c-b:.2f}' for a,b,c in w)); i=next((k for k in range(1,len(w)) if w[k][1]-w[k-1][2]>.12),len(w)); y=x[int(w[0][1]*16000):int(w[i-1][2]*16000)]
    v=np.array([np.sqrt((y[q:q+160]**2).mean()) for q in range(0,len(y)-160,160)]); v/=v.max(); print('  ',f'{len(y)/16000:.2f}s',''.join('_' if q<.05 else '.' if q<.2 else 'o' if q<.5 else '#' for q in v)); print('   Hz',pitch(y))
    print('   th:',' '.join(z.text.strip() for z in m.transcribe(x,language='th',beam_size=3,temperature=0,max_new_tokens=60)[0]))
