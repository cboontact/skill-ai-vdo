"""say_check.py WORD [WORD...]   after build.sh voice: cuts each spoken WORD out of vo/raw.wav and writes what an English ear (Whisper small) hears.
Good for final L against N: "Mawel"/"My will" is an L, "My win" is an N. Not a judge of Thai words or tones. Needs faster-whisper."""
import sys,json,wave,numpy as np; from faster_whisper import WhisperModel
SR=16000; K=sys.argv[1:]
w=wave.open('vo/raw.wav'); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768; a=a[::3]
m=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=6)
for n,s,e,t in json.load(open('vo/words.json',encoding='utf-8')):
    if any(k in t or t in k and len(t)>3 for k in K):
        z=np.concatenate([np.zeros(3200,np.float32),a[max(0,int((s-.02)*SR)):int((e+.08)*SR)],np.zeros(8000,np.float32)])
        print(n,t,'|',' '.join(q.text.strip() for q in m.transcribe(z,language='en',beam_size=3,temperature=0,max_new_tokens=16,without_timestamps=True)[0]))
