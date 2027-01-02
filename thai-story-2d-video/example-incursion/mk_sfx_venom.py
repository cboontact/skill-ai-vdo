import json
W=json.load(open('vo/words.json',encoding='utf-8')); S=json.load(open('script.json',encoding='utf-8')); PJ=json.load(open('project.json',encoding='utf-8')); X=[0]+[s['start'] for s in PJ['scenes']]
def A(n,x):
    j='';m=[]
    for w in W:
        if w[0]==n: m.append((len(j),w[1])); j+=w[3]
    i=j.index(x); return [b for a,b in m if a<=i][-1]
# the set of fx_ooze.py: one sound for each moment that matters
fx=[]; F=lambda *a: fx.append(list(a))
F('ngtair',.05); F('nwsuit',A(1,'ชุดใหม่')-.05); F('webthp',A(1,'เท่กว่า')-.05); F('swnglo',A(1,'เท่กว่า')+.1); F('hshdrp',A(1,'แต่มี')); F('alvrls',A(1,'มันมี')-.1)
F('vnroar',A(2,'เวน่อม')-.05); F('slmcom',A(2,'ปรสิต')-.05); F('hrtwrm',A(2,'ที่เคย')); F('hrtsnk',A(2,'แล้วถูก')); F('cmcpnl',A(2,'วันนี้')); F('splrtk',A(2,'มีสปอยล์'))
F('bttlrm',X[2]+.1); F('clthrp',A(3,'ขาด')-.05); F('almach',A(3,'เขาเลย')); F('okding',A(3,'แต่ดัน')+.2); F('wrgbuz',A(3,'ผิดเครื่อง')); F('orbflt',A(3,'ลูกกลม')-.05); F('ozecov',A(3,'แล้วไหล')-.05)
F('flexup',X[3]+.9); F('mrfpop',A(4,'แค่คิด')+.38); F('webspr',A(4,'ใยก็')); F('rtnfly',A(4,'เลยใส่')-.05)
F('mrnbrd',X[4]+.1); F('yawnlo',A(5,'เขาตื่น')+.1); F('slpcrp',A(5,'ชุดแอบ')-.1); F('webthp',A(5,'ออกไป')); F('swnglo',A(5,'ออกไป')+.3,1.6)
F('lbblip',X[5]+.1); F('chilup',A(6,'ขนลุก')-.05); F('jarknk',A(6,'นี่ไม่')+.1); F('grpwrp',A(6,'ที่อยาก')+.1); F('flmwsh',A(6,'ไฟ')-.15); F('ldring',A(6,'กับเสียง'))
F('vacsep',X[6]+.15); F('lidclk',X[6]+1.45); F('glsbrk',A(7,'แต่มันหนี')); F('splthp',A(7,'แต่มันหนี')+.7); F('ozecov',A(7,'แล้วแอบ'),1.4,.46); F('twrwnd',A(7,'ปีเตอร์เลย')); F('thndfr',A(7,'ปีเตอร์เลย')+.7); F('grtbel',A(7,'ให้เสียง')-.05); F('shrkoz',A(7,'ไล่มัน')-.2)
F('bdyfal',X[7]+.25); F('crptnd',A(8,'แต่ก่อน')); F('drgflr',A(8,'กลับลาก')); F('bndglw',A(8,'เพราะมัน'))
F('nwsrom',X[8]+.1); F('prsroll',A(9,'เขาลง')-.05); F('hdlnhit',A(9,'ข่าวใหญ่')); F('cocnsw',A(9,'แต่สไป')+.3); F('redxhit',A(9,'ข่าวของ')+.42)
F('rnstrt',X[9]+.05); F('boxdrp',A(10,'ตกงาน')); F('crkhrt',A(10,'ชีวิตคู่')); F('rgeris',A(10,'เขาโทษ')-.05); F('chrdor',A(10,'จนคืน')); F('chroir',A(10,'เพื่อขอ'))
F('ceildp',X[10]+.5); F('lefbhd',A(11,'มันถูก')); F('grndth',A(11,'ก็เกลียด')); F('twomrg',A(11,'จึงรวม')-1.2)
F('venmhr',A(12,'เวน่อม')-.05); F('twovoc',A(12,'ว่าเรา')+.1); F('facopn',A(12,'เพราะข้าง')); F('grbslm',A(12,'แรงกว่า')); F('mskrvl',A(12,'ใต้หน้า'))
F('kyslck',X[12]+.15); F('dorcrk',X[12]+.7); F('drkgrn',A(13,'มีคน')-.05); F('snstng',A(13,'ลางสัง')); F('snsded',A(13,'จับเวน่อม'))
F('pnchtr',X[13]+.35); F('ldgtwp',A(14,'เขาเลย')+.1); F('drnbat',A(14,'เพราะใย')+.5); F('colaps',A(14,'พอหมด'))
F('clbars',X[14]+.1); F('redcrl',A(15,'ไปเกาะ')-.1); F('crnscr',A(15,'คาร์เนจ')-.05); F('tmupch',A(15,'ต้องจับ'))
F('rlecod',A(16,'มีกฎ')); F('shltar',A(16,'เขาจะไม่')+.1); F('hndshk',A(16,'สงบศึก')); F('brdgwv',A(16,'แล้วไป'))
F('sadgrl',X[16]+.1); F('onefrd',A(17,'มันแค่')+.1); F('vnroar',A(17,'ความแค้น'),.42); F('lstlov',A(17,'ความรัก')-.1); F('fnldrp',PJ['scenes'][-1]['end']-1.7)
S['sfx']=[[a[0],round(max(0,a[1]),3)]+a[2:] for a in fx]; S['sfx_gain']=.45; S['score']='ooze'
H,T,M='hopeful','tense','mystery'
cut=[(0,M),(A(1,'เท่กว่า'),H),(A(1,'แต่มี'),M),(A(2,'เวน่อม'),T),(A(2,'ที่เคย'),M),(X[2],T),(A(3,'เขาเลย'),M),(X[3],H),(X[4],M),(A(6,'ที่อยาก'),T),(X[6],M),(A(7,'แต่มันหนี'),T),(X[7],M),(A(8,'กลับลาก'),H),(X[8],H),(A(9,'แต่สไป'),M),(A(10,'เขาโทษ'),T),(A(10,'จนคืน'),M),(A(11,'ส่วนเขา'),T),(X[12],M),(A(13,'มีคน'),T),(X[13],T),(A(14,'เพราะใย'),M),(X[14],M),(A(15,'กลายเป็น'),T),(X[15],M),(A(16,'เขาจะไม่'),H),(X[16],M),(A(17,'มันแค่'),H),(A(17,'บางที'),T),(A(17,'อาจเริ่ม'),H)]
S['music']=[dict(zip(('from','to','mood'),(a,b,m))) for (a,m),b in zip(cut,[c[0] for c in cut[1:]]+[999])]
json.dump(S,open('script.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print(len(fx),'effects',len(set(a[0] for a in fx)),'kinds')
