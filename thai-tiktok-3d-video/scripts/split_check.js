// split_check.js [words.json]   compares how the voice cut the text into words with a Thai dictionary (ICU).
// CUT: the voice cut a word at a place where no syllable ends, e.g. แม่ม|ดรุ่น for แม่มด|รุ่น -> misread. LUMP: several words read as one unknown word -> often misread.
// MIX: a word glued to the first half of a name, e.g. อาณาจักรไว|เบรเนียม, read อาณาจัก-กระ-ไว: always fix, never call it harmless.
// Fix with say_as in mk_script.py: put \u200b (no sound, no pause) between the words. A CUT caused by a foreign name is harmless: add the name to N.
const N='ทาโลคาน เนมอร์ รามอนดา ซิน อามอร์ แอตแลนติส แอตแลนติก มายา สเปน วาคานด้า ไวเบรเนียม คิลมองเกอร์ ทีชาลา ชูรี จาบารี บาสต์ แบล็ค แพนเธอร์ ธานอส มาร์เวล คอมิก สเตรนจ์ ด็อกเตอร์ วานด้า วาน ด้า อากาธา ฮาร์กเนส แอกเนส นิโคลัส สแครตช์ อีโบนี เซเลม บิลลี่ สปอยล์ คอมเมนต์ แฟนแทสติก โฟร์ ซีรีส์ ดาร์กโฮลด์ ดอร์มัมมู ดอร์ มัมมู อกาม็อตโต อกาม็อต โต มอร์โด ธานอส อิลลูมินาติ อิลลูมินา อเวนเจอร์ส อเวนเจอร์ แอนเชียนท์ กริฟฟิน วิชานติ วูดู ดิตโก สตีฟ มัลติเวิร์ส แม็กซิมอฟฟ์ สการ์ เล็ต วิทช์ เคออส แมจิก คธอน รี้ด ริชาร์ดส์ วันเดอร์แมน วันเดอร์ เมฟิสโต'.split(' ').sort((a,b)=>b.length-a.length);
const fs=require('fs'),W=JSON.parse(fs.readFileSync(process.argv[2]||'vo/words.json','utf8')),seg=new Intl.Segmenter('th',{granularity:'word'}),by={};for(const w of W)(by[w[0]]=by[w[0]]||[]).push(w[3]);
const RE=new RegExp('('+N.join('|')+')');let bad=0;for(const n in by){const T=by[n],s=T.join(''),words=[];let o=0;
 for(const c of s.split(RE)){if(N.includes(c))words.push([o,c,1]);else for(const q of seg.segment(c))words.push([o+q.index,q.segment]);o+=c.length}
 let p=0;T.forEach((w,i)=>{const e=p+w.length,q=words.find(q=>!q[2]&&q[0]<e&&q[0]+q[1].length>e);
  if(q&&(e-q[0]<2||q[0]+q[1].length-e<2||/^[ัิีึืุู็่้๊๋์ะาำๅ]/.test(q[1].slice(e-q[0])))){bad++;console.log('CUT ',n,`${T[i-1]||''}|${w}|${T[i+1]||''}|${T[i+2]||''}`,'dictionary:',q[1])}
  const y=words.find(q=>q[2]&&q[0]>p&&q[0]<e&&q[0]+q[1].length>e);if(y){bad++;console.log('MIX ',n,`${w}|${T[i+1]||''}`,'the voice glued the word before to half of the name',y[1],'-> put \\u200b before the name')}
  const k=words.filter(q=>q[0]>=p&&q[0]+q[1].length<=e);if(k.length>1&&w.length>6&&!k.every(x=>x[2])&&!/ๆ/.test(w))console.log('LUMP',n,w,'dictionary:',k.map(q=>q[1]).join('|'));p=e})}
console.log(bad,'cuts where no syllable ends'); 
