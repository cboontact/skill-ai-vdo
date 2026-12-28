// node camorder.js WORK_DIR  camera moves must be in time order and inside their scene
const fs=require('fs'),d=process.argv[2],P=JSON.parse(fs.readFileSync(d+'/project.json','utf8')),W=JSON.parse(fs.readFileSync(d+'/vo/words.json','utf8'));
const at=(s,txt)=>{const w=W.filter(w=>w[0]==s);let j='',m=[];for(const x of w){m.push([j.length,x[1]]);j+=x[3]}const i=j.indexOf(txt);if(i<0)throw Error('cue '+s+' '+txt);return m.filter(x=>x[0]<=i).pop()[1]-P.scenes[s-1].start};
const {TR,CAM,TINTS}=new Function(fs.readFileSync(d+'/cam.js','utf8')+';return {TR,CAM,TINTS}')();let bad=0;
console.log(d,'scenes',P.scenes.length,'cams',CAM.length,'transitions',TR.length,'tints',TINTS&&TINTS.length,'length',P.duration);
CAM.forEach((c,i)=>{let q;try{q=c(at)}catch(e){console.log(' ',e.message);bad++;return}const L=P.scenes[i].end-P.scenes[i].start;q.k.forEach((k,j)=>{if(j&&k[0]<=q.k[j-1][0]+.15||k[0]>L){bad++;console.log(`  scene ${i+1} move ${j} at ${k[0].toFixed(2)} after ${j?q.k[j-1][0].toFixed(2):0}, scene ${L}s`)}});for(const h of q.hit||[])if(h[0]>L-.2||h[0]<0){bad++;console.log('  scene',i+1,'hit at',h[0].toFixed(2),'of',L)}});console.log(' problems',bad);
