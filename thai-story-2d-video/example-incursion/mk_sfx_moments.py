import json
W=json.load(open('vo/words.json',encoding='utf-8')); S=json.load(open('script.json',encoding='utf-8')); P=json.load(open('project.json',encoding='utf-8')); X=[0]+[s['start'] for s in P['scenes']]
def at(n,x):
    j='';m=[]
    for w in W:
        if w[0]==n: m.append((len(j),w[1])); j+=w[3]
    i=j.index(x); return [b for a,b in m if a<=i][-1]
# one sound for each moment that matters, about four a scene, silence between them; labels and captions make no sound
fx=[['whoosh',X[i]+.02,.3] for i in (2,4,6,9,11,13,16)]
# 1 hook
fx+=[['portal',.15,1.1,.26],['beamx',at(1,'มองทะลุ'),1.2,.12],['heart',at(1,'คุณจะ')+.1,.6],['heart',at(1,'คุณจะ')+.85,.6],['boomx',at(1,'นี่'),.55],['choir',at(1,'นี่')+.1,2.6,.1]]
# 2 film / comic
fx+=[['rew',at(2,'ย้อน')-.1,1.,.2],['page',at(2,'คอมิก')-.3,.35],['ping',at(2,'สปอยล์'),988,.09,.6]]
# 3 origin
fx+=[['page',X[3]+.1,.35],['pen',at(3,'ว่ากัน')+.2,at(3,'สัญลักษณ์')-.6,.12],['gong',at(3,'สัญลักษณ์')-.2,.4,131],['birds',at(3,'สัญลักษณ์'),at(3,'คุ้มครอง'),.04]]
# 4 Agamotto
fx+=[['bass',at(4,'จอมเวท')-.1,.6],['shimmer',at(4,'เทพ')-.2,.9,.07],['growl',at(4,'เสือ')-.05,1.1,.5],['bubbles',at(4,'หนอน')-.15,at(4,'หนอน')+.7,10,.18]]
# 5 three eyes
fx+=[['bass',at(5,'พลัง'),.6],['ping',at(5,'การหยั่ง'),1318,.1,1.4],['choir',at(5,'และดวง'),1.8,.11]]
# 6 truth
fx+=[['beamx',at(6,'พอดวงตา')+.2,1.6,.13],['moan',at(6,'ละลาย'),1.1,.16,300],['boomx',at(6,'ซ่อน')-.3,.5]]
# 7 darkness
fx+=[['growl',X[7]+.3,1.1,.35,55],['beamx',at(7,'กลัว')+.05,1.8,.13],['moan',at(7,'อ่อน')-.1,1.2,.18,260],['whoosh',at(7,'ถอย')-.05,.4]]
# 8 mind, third eye
fx+=[['heart',at(8,'ในใจ'),.6],['heart',at(8,'ในใจ')+.75,.5],['portal',at(8,'กลางหน้า')-.6,.9,.2],['choir',at(8,'กลางหน้า')+.2,2.,.11],['gong',at(8,'ดวงตาที่สาม'),.35,110]]
# 9 past, doors
fx+=[['rew',at(9,'ย้อนดู')-.1,.9,.18],['portal',at(9,'เปิดประตู')-.05,1.1,.26],['warp',at(9,'ส่งคน')+.35,.22],['tick',at(9,'แต่เรื่อง'),at(9,'น้อย')-.15,3,.12]]
# 10 condition
fx+=[['chainx',at(10,'ข้อแม้')-.05,.22],['shimmer',at(10,'ใจบริ')+.1,1.1,.08],['growl',at(10,'ถ้าคิด')+.1,1.,.25,50],['zap',at(10,'ดวงตาจะ'),.22,.6]]
# 11 new owner
fx+=[['shimmer',at(11,'สละ'),.8,.06,-1],['spell',at(11,'เวทมนตร์มืด')-.3,1.2,.16],['gong',at(11,'ชื่อ')-.2,.35,87]]
# 12 the maker returns
fx+=[['boomx',at(12,'อกา')-.1,.65],['growl',at(12,'ทวง'),1.2,.5,60],['heart',at(12,'ด็อกเตอร์')+.2,.6],['choir',at(12,'สละ'),2.4,.13],['boomx',at(12,'ขับไล่')+.3,.65]]
# 13 the film
fx+=[['shimmer',at(13,'มณี'),1.,.08],['bite',at(13,'แอปเปิล')+.1,.4],['bite',at(13,'แอปเปิล')+.45,.35],['rew',at(13,'แอปเปิล')+.95,1.,.22],['boomx',at(13,'ขัง'),.5],['tick',at(13,'วนซ้ำ')-.2,X[14]-.2,4,.13]]
# 14 futures
fx+=[['portal',at(14,'อนาคต')-.2,1.1,.18],['tick',at(14,'สิบสี่')-.1,at(14,'สิบสี่')+.85,10,.09],['choir',at(14,'แค่ทาง')-.1,1.4,.12],['bass',at(14,'ธานอส')+.1,.7],['heart',at(14,'แลกกับ')+.1,.6],['heart',at(14,'แลกกับ')+.85,.5]]
# 15 emptied, still sees
fx+=[['boomx',at(15,'ทำลาย'),.6],['glass',at(15,'ทำลาย'),.2],['beamx',at(15,'ส่อง'),1.3,.12],['growl',at(15,'ซ่อน')-.2,1.,.35,60]]
# 16 choose
fx+=[['shimmer',at(16,'ความจริง'),.8,.07],['tick',at(16,'เวลา')-.2,at(16,'แล้วถ้า')-.1,3,.12],['ping',at(16,'คอมเมนต์')+.05,1318,.09,.8]]
S['sfx']=[[a[0]]+[round(float(x),3) for x in a[1:]] for a in sorted(fx,key=lambda a:a[1])]
S['sfx_gain']=.75
M=[(0,at(1,'นี่'),'mystery'),(at(1,'นี่'),X[2],'tense'),(X[2],X[4],'mystery'),(X[4],at(4,'แต่เขา'),'mystery'),(at(4,'แต่เขา'),X[5],'hopeful'),(X[5],X[7],'mystery'),(X[7],X[8],'tense'),(X[8],X[10],'hopeful'),(X[10],X[12],'mystery'),(X[12],X[13],'tense'),(X[13],at(14,'เขาเลย'),'hopeful'),(at(14,'เขาเลย'),at(15,'แต่สเตรนจ์'),'tense'),(at(15,'แต่สเตรนจ์'),X[16],'mystery'),(X[16],-1,'hopeful')]
S['music']=[dict(zip(('from','to','mood'),m)) for m in M]
json.dump(S,open('script.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print(len(fx),'effects',len(set(a[0] for a in fx)),'kinds; smallest gap',round(min(b[1]-a[1] for a,b in zip(S['sfx'],S['sfx'][1:])),2))
