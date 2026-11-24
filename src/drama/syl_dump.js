// Collect every spoken word (as Flow reads it) from the built page, segmented exactly like the browser does
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+require('path').resolve(__dirname,'../../index.html'));await p.waitForTimeout(400);
const W=await p.evaluate(()=>{const S=new Set(),seg=new Intl.Segmenter("th",{granularity:"word"});
  DATA.forEach(d=>{let R;try{R=FLW.build(d)}catch(e){return}if(!R)return;R.out.forEach(r=>(r.shots||[]).forEach(x=>x.say.forEach(y=>{
    const s=FLW.sp(y.t).replace(/[“”"?!,.]/g," ");for(const z of seg.segment(s))if(z.isWordLike)S.add(z.segment)})))});return [...S]});
require('fs').writeFileSync(process.argv[2],JSON.stringify(W));console.log(W.length);await b.close()})();
