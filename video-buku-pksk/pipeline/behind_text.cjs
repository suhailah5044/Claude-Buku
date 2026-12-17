// Jana PNG lutsinar teks "belakang kepala" (Gaya C): node pipeline/behind_text.cjs
const {chromium}=require('playwright'),path=require('path');
const L=[["hook",[["lab","PERSEDIAAN AWAL 2027",498],["big","PKSK",548]]],["end",[["big","2027",560]]]];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+path.resolve(__dirname,'behind_text.html'));
for(const [n,items] of L){await p.evaluate(it=>{document.getElementById('c').innerHTML=it.map(([c,t,y])=>`<div class="${c}" style="top:${y}px">${t}</div>`).join('')},items);
await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
await p.screenshot({path:path.resolve(__dirname,`../assets/behind/${n}.png`),omitBackground:true});}
await b.close()})();
