import json
W=json.load(open('vo/words.json',encoding='utf-8')); S=json.load(open('script.json',encoding='utf-8')); P=json.load(open('project.json',encoding='utf-8')); X=[0]+[s['start'] for s in P['scenes']]
def at(n,x):
    j='';m=[]
    for w in W:
        if w[0]==n: m.append((len(j),w[1])); j+=w[3]
    i=j.index(x); return [b for a,b in m if a<=i][-1]
fx=[['whoosh',s['start'],.32] for s in P['scenes'][1:]]
fx+=[['bass',.05,.4],['riser',at(1,'อินเคอ'),.1],['bass',at(1,'อินเคอ'),.5],['drop',at(1,'คุณจะทำ'),.25,600]]
h=at(2,'พุ่ง')+.55; fx+=[['riser',h,.12],['bass',h,.7],['bass',at(2,'พังทลาย')+.1,.5]]
fx+=[['ping',at(3,'นับไม่')+k*.09,900+k*90,.045,.2] for k in range(12)]+[['ping',at(3,'คุณอีก'),1174.7,.1,.5],['bubbles',X[4]+.2,X[4]+6,6,.06],['ping',at(4,'เส้นแบ่ง'),784,.07,.4],['riser',at(4,'โลกเป็น'),.1],['bass',at(4,'โลกเป็น'),.45]]
fx+=[['birds',X[5]+.2,X[5]+1.8,.02],['riser',at(5,'สีแดง'),.09],['bass',at(5,'โลกอีก'),.5]]+[['drop',at(5,'และนับ')+k*.5,.22,1100] for k in range(9)]
h=at(6,'ชนกัน'); d=at(6,'ดับสูญ'); fx+=[['drop',X[6]+.3+k*.35,.2,1100+k*60] for k in range(5)]+[['riser',h,.12],['bass',h,.8],['bass',d,.8]]+[['ping',at(6,'ดาวทุก')+k*.25,700-k*70,.06,.5] for k in range(6)]
b=at(7,'ถูกทำลาย')+.3; fx+=[['bass',b,.65],['ping',at(7,'การชน'),1174.7,.09,.6],['bass',at(7,'ชั่วคราว'),.3],['heart',at(7,'คำถาม'),.45],['heart',at(7,'คำถาม')+1.1,.5],['heart',at(7,'คำถาม')+2.2,.55],['heart',at(7,'คำถาม')+3.3,.6]]
fx+=[['drop',X[8]+.3,.25,700],['ping',at(8,'ปีสอง'),988,.08,.4],['bass',at(8,'แบล็ค'),.4],['ping',at(8,'อิลลู'),784,.09,.8]]
fx+=[['ping',at(9,'มณีอิน')+k*.1,1046+k*130,.07,.4] for k in range(6)]+[['riser',at(9,'ผลัก')+.1,.1],['bass',at(9,'ผลัก')+.1,.5]]+[['ping',at(9,'แตก')+k*.06,2600-k*190,.05,.2] for k in range(8)]+[['bass',at(9,'แตก'),.3],['drop',at(9,'สร้างอาวุธ'),.25,420],['bubbles',at(9,'ลบ'),X[10]-.4,9,.06]]
fx+=[['bass',at(10,'บียอน'),.6]]+[['heart',at(10,'ระเบิด')+k*.8,.4] for k in range(3)]+[['bass',at(10,'เพื่อ'),.4]]
fx+=[['ping',X[11]+.15,880,.1,.25],['ping',X[11]+.4,880,.1,.25]]; d,l=at(11,'จักรวาลดับ'),at(11,'จนเหลือ'); fx+=[['drop',d+.3+k*(l-d-.2)/10,.2,900-k*45] for k in range(10)]; h=at(11,'ก็ชน')+.15; fx+=[['riser',h,.14],['bass',h,.95]]
fx+=[['riser',at(12,'ชิง')+.3,.09],['bass',at(12,'ชิง')+.2,.4],['bass',at(12,'แบทเทิล'),.45],['bass',at(12,'พระเจ้า'),.35],['riser',at(12,'สร้างพหุ'),.09]]+[['ping',at(12,'สร้างพหุ')+k*.08,784+k*110,.06,.5] for k in range(10)]
fx+=[['ping',at(13,'ด็อก'),1174.7,.08,.6],['ping',at(13,'การข้าม'),988,.06,.4],['bass',at(13,'ตัวจุด'),.4],['bass',at(14,'อเวนเจอร์ส'),.4],['ping',at(14,'ที่เพิ่ง'),1318.5,.08,.4],['drop',at(14,'ส่วนหนัง'),.25,700]]
fx+=[['ping',at(15,'ร่องรอย'),988,.07,.5],['bass',at(15,'ยังไม่พบ'),.35],['drop',at(16,'กด'),.35,420],['ping',at(16,'กด')+.25,1174.7,.08,.4],['drop',at(16,'คอมเมนต์'),.3,900]]
S['sfx']=[[a[0]]+[round(float(x),3) for x in a[1:]] for a in fx]
S['music']=[dict(zip(('from','to','mood'),m)) for m in[(0,X[5],'mystery'),(X[5],X[8],'tense'),(X[8],X[10],'mystery'),(X[10],at(12,'ก่อน'),'tense'),(at(12,'ก่อน'),-1,'hopeful')]]
json.dump(S,open('script.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print(len(fx),'effects',S['music'])
