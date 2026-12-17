// Jana PNG lutsinar teks "belakang kepala" (Gaya C).
// node pipeline/behind_text.cjs [suffix] [label hook] [teks besar hook] [teks besar penutup]
// (tanpa argumen = video utama: PERSEDIAAN AWAL 2027 / PKSK / 2027)
const {chromium}=require('playwright'),path=require('path');
const [sfx="",lab="PERSEDIAAN AWAL 2027",big="PKSK",end="2027"]=process.argv.slice(2);
const L=[["hook",[["lab",lab,498],["big",big,548]]],["end",[["big",end,560]]]];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+path.resolve(__dirname,'behind_text.html'));
for(const [n,items] of L){await p.evaluate(it=>{document.getElementById('c').innerHTML=it.map(([c,t,y])=>`<div class="${c}" style="top:${y}px">${t}</div>`).join('')},items);
await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
await p.evaluate(()=>{for(const e of document.querySelectorAll('.big')){e.innerHTML=`<span>${e.textContent}</span>`;const w=e.firstChild.getBoundingClientRect().width;
 if(w>940){const fs=330*940/w;e.style.fontSize=fs+'px';e.style.top=(parseFloat(e.style.top)+(330-fs)*0.55)+'px';}}});
await p.waitForTimeout(300);
await p.screenshot({path:path.resolve(__dirname,`../assets/behind/${n}${sfx}.png`),omitBackground:true});}
await b.close()})();
