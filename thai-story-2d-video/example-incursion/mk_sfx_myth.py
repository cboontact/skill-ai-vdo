import json
W=json.load(open('vo/words.json',encoding='utf-8')); S=json.load(open('script.json',encoding='utf-8')); PJ=json.load(open('project.json',encoding='utf-8')); X=[0]+[s['start'] for s in PJ['scenes']]
def A(n,x):
    j='';m=[]
    for w in W:
        if w[0]==n: m.append((len(j),w[1])); j+=w[3]
    i=j.index(x); return [b for a,b in m if a<=i][-1]
# the set of fx_myth.py: one sound for each moment that matters; titles make none
fx=[]; F=lambda *a: fx.append(list(a))
F('fairyw',X[1]+.1,8,.24); F('healgl',A(1,'ผู้รักษา')-.05,.3); F('wtchlt',A(1,'แม่มด')-.78,.44); F('halvsl',A(1,'แล้วเรื่อง')-.12,.4)
F('nameha',A(2,'มอร์แกน')-.05,.42); F('brosis',A(2,'พี่สาว')-.03,.32); F('pgflap',A(2,'ตำนาน')-.08,.32); F('cmcpop',A(2,'และฉบับ')-.03,.34); F('spolhn',A(2,'มีสปอยล์')-.03,.24)
F('quills',X[3]+.4,4,.24); F('ninesn',A(3,'เธอเป็น')-.05,.32); F('healgl',A(3,'รักษา')-.05,.36); F('feathr',A(3,'แปลงร่าง')-.05,.4); F('ravcaw',A(3,'และบิน')-.05,2,.28); F('wngbt',A(3,'บินได้')+.25,4,.28)
F('fairgl',A(4,'นางฟ้า')-.08,.34); F('wavlap',A(4,'ภาพลวง')-.1,.3); F('mirshm',A(4,'ปราสาท')-.1,.32); F('revlsw',A(4,'ก็ถูก')-.05,.3)
F('talegr',X[5]+.02,3,.34); F('merstf',A(5,'เมอร์ลิน')-.05,.4); F('turnbk',A(5,'แล้วหัน')-.05,.36); F('riftbo',A(5,'ต่อต้าน')-.03,.46)
F('swrdsh',A(6,'สลับ')-.32,.38); F('swapsw',A(6,'สลับ')+.25,.32); F('lovcho',A(6,'แล้วส่ง')-.03,.28); F('swrdcl',A(6,'ไปสู้')+.42,2,.42); F('armfal',A(6,'ล้มเหลว')-.05,.44); F('rainfl',A(6,'คนรักของเธอ')-.1,2.1,.18); F('griefc',A(6,'ต้องตาย')-.05,.32)
F('stealt',X[7]+.1,4,.24); F('scabdr',A(7,'ขโมย')-.05,.4); F('hmmqst',A(7,'ไม่สำคัญ')-.03,.26); F('arwhit',A(7,'แต่ใคร')+.35,5,.36); F('wardhm',A(7,'ก็ไม่')-.05,.42)
F('throwh',A(8,'โยน')-.02,.36); F('lakspl',A(8,'โยน')+1.02,.5); F('sinkbb',A(8,'แล้วมัน')+.15,7,.26); F('warcry',A(8,'ศึก')-.1,.4); F('shldbr',A(8,'อาเธอร์')-.05,.46); F('kneedr',A(8,'บาดเจ็บ')-.05,.42)
F('bargec',X[9]+.2,.3); F('wavlap',X[9]+.1,.2); F('revlsw',A(9,'มอร์แกน')-.06,.42); F('gladev',A(9,'กลายเป็น')-.12,.3); F('avalnh',A(9,'ไปยัง')-.05,.38)
F('pageto',X[10]+.02,.4); F('fairyw',A(10,'ลูกครึ่ง')-.05,6,.2); F('immrng',A(10,'ไม่มีวันตาย')-.05,3,.3); F('bodybr',A(10,'ถูกทำลาย')-.1,.5); F('soulwl',A(10,'วิญญาณ')-.05,.3); F('rebody',A(10,'ก็สร้าง')-.05,.38)
F('cultch',X[11]+.15,3,.26); F('drkbok',A(11,'ดาร์ก')-.05,.44); F('chtror',A(11,'คธอน')-.08,.52); F('panicq',A(11,'คุมไม่')-.03,6,.3); F('mntsel',A(11,'ผนึก')-.05,.52)
F('doomst',X[12]+.15,3,.42); F('tmprtl',A(12,'เดินทาง')-.1,.38); F('tikbak',A(12,'ย้อน')-.05,6,.22); F('lovspk',A(12,'คนรัก')-.03,.3); F('rivzap',A(12,'และคู่')-.03,.44)
F('capthm',A(13,'จับตัว')-.05,.4); F('powdrn',A(13,'พลังของ')-.05,.34); F('twlswd',A(13,'ปลุก')-.04,.58); F('wrldrw',A(13,'เขียนโลก')-.1,.42)
F('cstlup',A(14,'กลายเป็นปรา')-.1,5,.38); F('fanfar',A(14,'เหล่าฮี')-.05,.3); F('armron',A(14,'อัศวิน')-.1,.42); F('blnkmn',A(14,'ไม่มีใคร')-.03,.3)
F('calwnd',A(15,'เสียงเรียก')-.05,.4); F('awakpg',A(15,'ปลุก')+.2,2,.34); F('unityh',A(15,'รวมใจ')-.2,.42); F('snatch',A(15,'แย่ง')-.05,.52); F('worldb',A(15,'กลับมา')-.1,.42)
F('hmmqst',A(16,'แพ้')-.03,.28); F('ironkn',A(16,'เหล็ก')-.05,3,.46); F('spfzzl',A(16,'ทำอะไร')-.08,.38); F('pansiz',A(16,'ครัว')-.05,.36)
F('framhg',X[17]+.1,4,.3); F('scaltp',A(17,'บางที')-.05,.3); F('quills',A(17,'เราอาจ')+.1,3,.2); F('tellch',A(17,'ว่าใคร')-.05,.4)
S['sfx']=[[a[0],round(max(0,a[1]),3)]+a[2:] for a in fx]; S['sfx_gain']=.45; S['score']='avalon'
H,T,M='hopeful','tense','mystery'
cut=[(0,M),(A(1,'แม่มด')-.75,T),(X[2],M),(A(2,'พี่สาว'),H),(X[3],M),(A(3,'เธอเป็น'),H),(X[4],M),(X[5],M),(A(5,'แล้วหัน'),T),(X[6],M),(A(6,'ไปสู้'),T),(X[7],M),(X[8],M),(A(8,'ในศึก'),T),(X[9],M),(A(9,'กลายเป็น'),H),(X[10],T),(A(10,'วิญญาณ'),M),(X[11],T),(X[12],M),(A(12,'และคู่'),T),(X[13],M),(A(13,'ปลุก'),T),(X[14],T),(A(14,'และแทบ'),M),(X[15],M),(A(15,'ทุกคน'),H),(X[16],M),(A(16,'ของธรรมดา'),H),(X[17],M),(A(17,'เราอาจ'),H)]
S['music']=[dict(zip(('from','to','mood'),(a,b,m))) for (a,m),b in zip(cut,[c[0] for c in cut[1:]]+[999])]
json.dump(S,open('script.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print(len(fx),'effects',len(set(a[0] for a in fx)),'kinds')
