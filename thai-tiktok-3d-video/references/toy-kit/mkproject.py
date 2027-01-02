"""mkproject.py   writes project.json: script, scene lengths in beats (so cuts fall on the beat), sound effects.  Run it, then narrate.py build, words.py, and run it again when effect times change."""
import json
BPM=120; B=60/BPM
SCENES=[  # what is said, length in beats, silence before the voice
 ("สุขสันต์วันเกิดนะ!",6,.35),
 ("ขอให้ยิ้มเก่งเหมือนเดิม! รวยกว่าเดิม!",8,.25),
 ("แล้วเจอกันตอนตัดเค้กครับ!",8,.25)]
t=0; sc=[]
for say,n,lead in SCENES: sc.append(dict(start=round(t,4),end=round(t+n*B,4),lead=lead,say=say)); t+=n*B
SFX=[['ping',.1,1200,.1],['whoosh',2.8,.15],['whoosh',6.8,.15]]   # names come from audio.py and from the clip's own score.py
json.dump(dict(duration=round(t,4),bpm=BPM,voice='th-TH-NiwatNeural',word_shift=.06,rate='+8%',pitch='+14Hz',takes='sentence',sentence_gap=.18,say_as={},scenes=sc,sfx=SFX,score=dict(style='synth',gain=-4.6)),open('project.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print(t,'s')
