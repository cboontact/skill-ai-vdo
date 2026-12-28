import sys,json,wave,numpy as np; from faster_whisper import WhisperModel
lo,hi=map(int,sys.argv[1:]); w=wave.open('vo/raw.wav'); a=(np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768)[::3]
m=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=3,local_files_only=True)
for i,s in enumerate(json.load(open('project.json',encoding='utf-8'))['scenes'],1):
    if lo<=i<=hi: print(i,' '.join(q.text.strip() for q in m.transcribe(a[int(s['start']*16000):int(s['end']*16000)],language='th',beam_size=2,temperature=0,condition_on_previous_text=False)[0]),flush=True)
