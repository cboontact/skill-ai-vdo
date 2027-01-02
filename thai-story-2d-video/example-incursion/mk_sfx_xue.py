import json
W=json.load(open('vo/words.json',encoding='utf-8')); S=json.load(open('script.json',encoding='utf-8')); PJ=json.load(open('project.json',encoding='utf-8')); X=[0]+[s['start'] for s in PJ['scenes']]
def A(n,x):
    j='';m=[]
    for w in W:
        if w[0]==n: m.append((len(j),w[1])); j+=w[3]
    i=j.index(x); return [b for a,b in m if a<=i][-1]
fx=[]; F=lambda *a: fx.append(list(a))
# fx_snow.py: one sound for each moment that matters; titles and labels make none
F('xfros',X[0]+.05,2.6,.24); F('xblos',X[0]+.5,.28,6); F('xseep',A(1,'แต่คน')+.1,2.2,.34)
F('xblos',A(2,'หนึ่ง')-.05,.24,4); F('xflsh',A(2,'ฟัง')+.05,3,.28); F('xvial',A(2,'แต่จริง')+.1,.34); F('xseep',A(2,'ยาพิษ')-.05,1.1,.26)
F('xbrew',X[2]+.2,3.2,.26); F('xgate',A(3,'สำนักที่')-.1,.2); F('xvial',A(3,'ว่ากัน')+.2,.24); F('xthrn',A(3,'อันดับ')-.05,.24)
F('xseep',A(4,'โดนพิษ')-.1,1.3,.28); F('xthrn',A(4,'ผู้นำ')-.05,.22); F('xlurk',A(4,'องค์กร')-.1,2.2,.22)
F('xduel',X[4]+.35,4,.3); F('xpact',A(5,'แล้วสัญญา')+.1,.3); F('xyrs',A(5,'อีกสาม')-.05,.95,16,.24); F('xfros',A(5,'จะกลับ')-.1,1.7,.24)
F('xduel',X[5]+.4,3,.32); F('xfalls',A(6,'บาดเจ็บ')-.05,.32); F('xbolt',A(6,'ลูกธนู')-.02,6,.34); F('xlurk',A(6,'มีคน')-.05,1.8,.3)
F('xumbo',X[6]+.2,.32); F('xcrun',X[6]+.62,.34); F('xpat',A(7,'พุ่ง')+.1,8,.3); F('xfalls',A(7,'สิ้นใจ')+.05,.34); F('xgone',A(7,'สิ้นใจ')+.3,.24); F('xseep',A(7,'แต่พิษ')+.1,2.3,.32)
F('xasks',A(8,'คนที่แก้')-.05,.2); F('xvial',A(8,'คนปรุง')-.1,.26); F('xstone',A(8,'ตายไป')-.12,.36); F('xfros',A(8,'ตายไป')+.2,1.5,.2)
F('xwing',X[8]+.35,11,.42); F('xtorc',A(9,'สาม')-.05,1.4,.3); F('xcart',A(9,'ก็ออก')-.05,2.0,.28); F('xreac',A(9,'เพราะ')+.1,.3); F('xthrn',A(9,'คนนั้น')-.05,.28)
F('xdash',X[9]+.3,1.7,.28); F('xneed',A(10,'หมอ')-.1,3,.15); F('xsoul',A(10,'เธอใช้')+.2,1.6,.3); F('xinto',A(10,'เข้าไปใน')-.05,1.3,.3); F('xseep',A(10,'เพื่อดู')-.05,1.4,.24)
F('xhell',A(11,'เหมือนนรก')-.05,1.0,.36); F('xmoan',A(11,'เต็ม')-.05,2.0,.28); F('xhell',A(11,'เขานึก')+.4,1.2,.24); F('xstab',A(11,'เลยแทง')+.16,.42); F('xwake',A(11,'สะดุ้ง')-.1,.32)
F('xfind',A(12,'เจอวิธี')-.1,.26); F('xligh',A(12,'แต่มัน')+.05,.24); F('xsnuf',A(12,'ชีวิตแลก')+.45,.28); F('xpass',A(12,'ต้องมี')+.2,1.4,.3); F('xsnuf',A(12,'จะต้อง')+.1,.34)
F('xgate',X[12]+.15,.32); F('xcane',X[12]+.6,4,.28); F('xmemo',A(13,'เพื่อนเก่า')-.05,.26)
F('xcrun',X[13]+.4,.2); F('xhide',A(14,'แกล้ง')+.1,.3); F('xasks',A(14,'เปลี่ยน')-.05,.2); F('xpass',A(14,'แล้วคำ')+.1,1.9,.3); F('xblos',A(14,'เขายอม')+.05,.24,6)
F('xfros',X[14]+.1,2.2,.2); F('xmemo',A(15,'เหมือน')-.05,.28); F('xfare',A(15,'อย่าจบ')+.25,.28)
F('xdawn',X[15]+.2,1.6,.26); F('xgone',A(16,'แต่ก็')+.3,.18); F('xhand',A(16,'ฝาก')+.05,.32); F('xdawn',A(16,'ให้พา')-.05,1.9,.26)
F('xseep',A(17,'พิษ')-.1,1.3,.26); F('xmemo',A(17,'ใครคือ')-.05,.26); F('xvial',A(17,'คุณล่ะ')+.05,.24); F('xasks',A(17,'จะยอม')+.1,.3); F('xbubb',A(17,'คอมเมนต์')-.05,.24)
S['sfx']=[[a[0],round(max(0,a[1]),3)]+a[2:] for a in fx]; S['sfx_gain']=.42; S['score']='xue'
H,T,M='hopeful','tense','mystery'
cut=[(0,M),(A(1,'แต่คน'),T),(X[1],H),(A(2,'แต่จริง'),M),(X[2],M),(X[4],H),(A(5,'จะกลับ'),T),(A(7,'ศึกนี้'),M),(X[7],M),(A(9,'สาม'),T),(A(10,'ไปหา'),M),(X[10],T),(X[11],M),(X[12],H),(A(14,'เพราะ'),M),(A(14,'แล้วคำ'),H),(X[14],M),(A(15,'เจ้ากับ'),H),(X[16],M),(A(17,'แต่มัน'),H)]
S['music']=[dict(zip(('from','to','mood'),(a,b,m))) for (a,m),b in zip(cut,[c[0] for c in cut[1:]]+[999])]
json.dump(S,open('script.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print(len(fx),'effects',X[-2:],len(set(a[0] for a in fx)),'kinds')
