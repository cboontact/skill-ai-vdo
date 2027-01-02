import json,sys
B=60/140  # one beat; cuts fall on beats
say=["อ้าว! ปี 2569 ออกจากกลุ่มไปแล้ว!","สวัสดีปีใหม่ 2570 คร้าบ! แฮปปี้นิวเยียร์ 2027!","ปีนี้ ปีแพะทองนะ! แพะ ก็คือ GOAT ไง! เก่งที่สุดตลอดกาลเลย!","ขอให้เงินเข้าไม่หยุดเลยนะ! แอปเด้งจนมือสั่น!","งานพุ่ง! เรียนรุ่ง! ไม่ต้องแก้แล้วแก้อีก!","ความรักก็ชัดเจนสักที! ไม่ต้องเป็นแค่คนคุย!","สุขภาพแข็งแรง! แบตใจเต็มร้อยไปเลย!","ปีนี้ ถึงตาคุณแล้ว! เป็น GOAT ให้สุดไปเลย! สวัสดีปีใหม่ครับ!"]
beats=json.load(open('beats.json')) if len(sys.argv)<2 else [20]*8
lead=[.35,.25,.25,.22,.22,.22,.25,.3]; t=0; sc=[]
for s,n,l in zip(say,beats,lead): sc.append(dict(start=round(t,4),end=round(t+n*B,4),lead=l,say=s)); t+=n*B
S=[x['start'] for x in sc]
X=[['bleat',.06,.5],['zoomout',2.25,.16],['chatpop',2.55,.13,0],['chatpop',2.95,.5,1],['slam',4.48,.6],['cheer',4.55,.5],['popper',4.7,.45],['flip',6.04,.35],['slam',6.74,.5],['hop',7.5,.3],['shine',9.14,.14],['bleat',10.28,.3],['slam',10.66,.5],['shine',11.42,.3],['twirl',12.62,.4],['cheer',12.66,.4],
 ['coins',13.9,1.3,.35],['cash',14.4,.45],['cash',15.0,.4],['cash',15.6,.1],['buzz2',15.95,.12],['buzz2',16.1,.35],['slam',17.6,.4],['flip',18.18,.1],['chatpop',18.6,.3,1],['strike',19.62,.5],['kiss',21.14,.5],['chatpop',22.4,.4,0],['kiss',23.05,.45],['charge',24.45,1.35,.4],['full',25.86,.5],['hop',25.8,.3],['cheer',26.7,.35],
 ['slam',28.02,.4],['rocket',30.0,.4],['slam',30.47,.55],['cheer',30.5,.55],['popper',30.52,.5],['firew',30.6,.5],['firew',31.3,.35],['popper',31.72,.4],['cheer',31.75,.5],['firew',32.1,.4],['firew',32.95,.45],['bleat',33.1,.4],['firew',33.6,.35]]+[['wipe',a-.2,.35] for a in S[1:]]
json.dump(dict(duration=round(t,4),voice='th-TH-NiwatNeural',word_shift=.06,rate='+8%',pitch='+14Hz',takes='sentence',sentence_gap=.18,say_as={'GOAT':'โก๊ต','2569':'สองพันห้าร้อยหกสิบเก้า','2570':'สองพันห้าร้อยเจ็ดสิบ','2027':'ทเวนตี้ ทเวนตี้เซเว่น'},scenes=sc,sfx=X,score=dict(style='club',gain=-5.8)),open('project.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print(t)
