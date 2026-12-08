const { chromium } = require('playwright-core');
const base=process.argv[2]||'http://127.0.0.1:18433/'; const tag=process.argv[3]||'local';
(async()=>{
 const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
 const errs=[];
 for (const [w,h,name] of [[1440,900,'desktop'],[390,844,'mobile390'],[820,1100,'tablet']]) {
  const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:name==='tablet'?1:1.5});
  p.on('console',m=>{if(['error','warning'].includes(m.type())) errs.push(name+' '+m.text())});
  p.on('pageerror',e=>errs.push(name+' pageerror '+e.message));
  await p.goto(base,{waitUntil:'networkidle'}); await p.waitForTimeout(800);
  await p.screenshot({path:`screens/${tag}-${name}-top.png`});
  const H=await p.evaluate(()=>document.documentElement.scrollHeight);
  for(let y=0;y<H;y+=400){await p.evaluate(y=>window.scrollTo(0,y),y);await p.waitForTimeout(120)}
  await p.evaluate(()=>window.scrollTo(0,0)); await p.waitForTimeout(900);
  await p.screenshot({path:`screens/${tag}-${name}-full.png`,fullPage:true});
  const r=await p.evaluate(()=>{
    const out={sw:document.documentElement.scrollWidth,iw:innerWidth,bad:[]};
    document.querySelectorAll('body *').forEach(e=>{const r=e.getBoundingClientRect(); if(r.width>0&&(r.right>innerWidth+1||r.left<-1)&&getComputedStyle(e).position!=='fixed'&&!e.closest('.nav')&&!e.closest('.hero-img')) out.bad.push(e.tagName+'.'+e.className+' '+Math.round(r.left)+'-'+Math.round(r.right))});
    out.bad=out.bad.slice(0,10);
    out.imgs=[...document.images].map(i=>({s:i.getAttribute('src'),ok:i.complete&&i.naturalWidth>0}));
    out.fonts=[...document.fonts].filter(f=>f.status==='loaded').map(f=>f.family+' '+f.weight+' '+f.style);
    return out});
  console.log(name,JSON.stringify(r));
  await p.close();
 }
 console.log('ERRS',JSON.stringify(errs));
 await b.close();
})();
