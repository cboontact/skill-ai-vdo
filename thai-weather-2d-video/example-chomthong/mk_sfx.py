"""sound effects on the words that matter -> script.json["sfx"]; run after narrate.py build"""
import json
W=json.load(open('vo/words.json',encoding='utf-8')); P=json.load(open('project.json',encoding='utf-8')); S=json.load(open('script.json',encoding='utf-8')); sc=[s['start'] for s in P['scenes']]
def a(n,t):
    j='';m=[]
    for w in W:
        if w[0]==n: m.append((len(j),w[1])); j+=w[3]
    i=j.index(t); return [x for k,x in m if k<=i][-1]
F=[['birds',.2,4.5,.04],['shimmer',.1,.9,.05,1],['whoosh',sc[1],.32]]
F+=[['popp',a(2,'วัดได้')-.3,.22,420],['ping',a(2,'องศา'),1174.7,.07,.4],['whoosh',sc[2],.42]]
F+=[['popp',a(3,'ประมาณ')-.4,.22,420],['ping',a(3,'องศา'),1174.7,.07,.4],['bed',a(3,'ใครขับ'),a(3,'ใครขับ')+3.6,90,420,.03],['popp',a(3,'เสื้อ'),.3,520]]
F+=[['bed',sc[3],sc[4],300,1100,.012],['popp',a(4,'วัดได้')-.35,.22,420],['shimmer',a(4,'น้ำค้าง'),1.2,.07,-1]]
F+=[['whoosh',sc[4],.3],['ping',a(5,'อำเภอฮอด')+.6,587,.09,.4],['popp',a(5,'อำเภอแม่แจ่ม'),.22,360],['popp',a(5,'ใส่'),.28,520]]
F+=[['popp',a(6,'กลาง'),.22,420],['bed',a(6,'หลัง'),a(6,'เดินทาง'),300,1200,.012],['bed',a(6,'เดินทาง')+.4,a(6,'เดินทาง')+3.4,90,420,.025],['popp',a(6,'กดติดตาม'),.3,620],['shimmer',a(6,'กดติดตาม')+.1,.8,.05,1]]
S['sfx']=[[round(x,2) if isinstance(x,float) else x for x in f] for f in F]; json.dump(S,open('script.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print(len(F),'effects')
