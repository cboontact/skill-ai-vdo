// scene.js  one clip. Start from this file: change the scenes, words, poses and captions. kit.js explains every field.
// pal: [background, floor, vest, shoe sole, rim light]
const SHOW={
 // skin:['#FF8FB8',0],                     // another body colour: [colour, 1 = metal, 0 = plastic]; leave out for gold
 scenes:[
  {pal:['#FF7CC4','#F767B6','#2A3CFF','#D6FF3F','#FFE0F2'],wall:'hearts',prop:{kind:'rise-hearts',from:.9},glasses:'heart',cam:{close:[[0,.9,4.6,1.36]]}},
  {pal:['#00B968','#00A65C','#FF5FB8','#FFD91A','#B8FFD9'],wall:'rings',text:'฿',prop:{kind:'rain-coins'},cam:{x:[.5,-.5],y:[3.0,2.4],r:-.03},
   draw(g,t,u){toast(g,t,cue(2,'รวย'),1010,'เงินเข้า','+1,000','#2A3CFF')}},
  {pal:['#140B2E','#1B1040','#D6FF3F','#FF5FB8','#9C7BFF'],wall:'night',prop:{kind:'orbit-gold'},cam:{ty:1.3,f:2.95},
   draw(g,t,u){title(g,t,S0[2]+.5,'HAPPY',340,104,'#fff','#1B1040');conf(g,t,S0[2]+.6,490,1200,60,['#FFD24A','#fff','#FF5FB8','#7FF0FF']);pill(g,490,1290,'ตัดเค้กกัน!',62,'#D6FF3F','#140B2E',(u-1.4)/.45,-.015)}}],
 // big 3D words, Thai or English. One at a time; up to about 9 letters reads well. still:1 = already there at the first frame
 words:[{s:1,t:'วันเกิด',in:cue(1,'วันเกิด'),color:'#E3123B'},{s:2,t:'ยิ้มเก่ง',in:cue(2,'ยิ้ม'),out:cue(2,'รวย'),color:'#FFFFFF'},{s:2,t:'รวย',in:cue(2,'รวย'),w:640,color:'#FFC44A',metal:1},{s:3,t:'PARTY',in:S0[2]+.2,y:545,color:'#FFC44A',metal:1}],
 // idle wave up hip point cash heart flex dab shock you cool
 poses:[[0,'heart'],[1.5,'heart'],[1.8,'wave'],[2.8,'wave'],[3.1,'cool'],[4,'cool'],[4.3,'cash'],[6.6,'cash'],[7,'up'],[8.2,'up'],[8.5,'dab'],[9.2,'dab'],[9.6,'wave'],[11,'wave']],
 jumps:[[.1,.35,.25],[7.2,.5,.4]],spins:[[2.7,.5],[7.2,.5]],          // [second, length, height], [second, length]
 wave:[[1.8,2.8],[9.6,11]],laugh:[[2.2,2.8],[9.6,11]],brow:[[.4,1.2],[4.3,5]],shake:[],  // [from, to]
 fireworks:[[7.3,250,560,'#FFD24A'],[8.2,830,760,'#FF5FB8'],[9.3,190,980,'#7FF0FF'],[10.2,800,420,'#D6FF3F']],
 captions:[[1,[['สุขสันต์',0],['วันเกิดนะ!',1]]],[2,[['ขอให้',0],['ยิ้มเก่ง',2],['เหมือนเดิม!',4]]],[2,[['รวยกว่าเดิม!',6]]],[3,[['แล้วเจอกัน',0],['/ตอนตัดเค้ก',3],['ครับ!',6]]]]};
