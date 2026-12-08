const { chromium } = require('playwright-core');
const U='https://webglowstudio.github.io/Sfingakviz/';
(async()=>{
 const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
 const errs=[];
 for (const [w,h,n] of [[390,844,'mobile390'],[360,740,'mobile360'],[1440,900,'desktop']]) {
  const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:n==='desktop'?1:2});
  p.on('console',m=>{if(['error','warning'].includes(m.type())) errs.push(n+' '+m.text())});
  p.on('requestfailed',r=>errs.push(n+' reqfail '+r.url().slice(0,80)));
  await p.goto(U,{waitUntil:'networkidle'}); await p.waitForTimeout(1200);
  await p.screenshot({path:`../screens/live-${n}-top.png`});
  const H=await p.evaluate(()=>document.documentElement.scrollHeight);
  for(let y=0;y<H;y+=350){await p.evaluate(y=>scrollTo(0,y),y);await p.waitForTimeout(100)}
  const r=await p.evaluate(()=>{
   const bad=[];document.querySelectorAll('img').forEach(i=>{const f=i.parentElement.getBoundingClientRect(),r=i.getBoundingClientRect();if(r.width&&(r.left<f.left-1||r.right>f.right+1||r.top<f.top-1||r.bottom>f.bottom+1)) bad.push(i.getAttribute('src')+' '+[f.left,f.right,r.left,r.right].map(Math.round))});
   const over=[...document.querySelectorAll('body *')].filter(e=>{const r=e.getBoundingClientRect();return r.width>0&&r.right>innerWidth+1&&getComputedStyle(e).position!=='fixed'&&!e.closest('.skip')&&!e.closest('.hero-img')}).map(e=>e.tagName+'.'+e.className).slice(0,8);
   return {sw:document.documentElement.scrollWidth,iw:innerWidth,bad,over,fabs:document.querySelector('.dm-fab').getBoundingClientRect().right<=innerWidth}});
  console.log(n,JSON.stringify(r));
  if(n==='mobile390'){
   await p.evaluate(()=>document.getElementById('lokacija').scrollIntoView()); await p.waitForTimeout(3500);
   await p.screenshot({path:'../screens/live-mobile390-lokacija.png'});
   await p.evaluate(()=>scrollTo(0,0)); await p.click('.nav-toggle'); await p.waitForTimeout(600);
   await p.screenshot({path:'../screens/live-mobile390-menu.png'});
   await p.click('.nav-toggle'); await p.waitForTimeout(300);
   await p.evaluate(()=>document.getElementById('prijava').scrollIntoView());
   await p.fill('#ekipa','Mudre Sove'); await p.fill('#kapiten','Ana'); await p.selectOption('#clanovi','4'); await p.fill('#kontakt','@mudre');
   await p.click('#prijava-forma button[type=submit]'); await p.waitForTimeout(500);
   await p.screenshot({path:'../screens/live-mobile390-prijava-ok.png'});
   console.log('ok-visible',await p.isVisible('#prijava-ok'));
  }
  await p.close();
 }
 console.log('ERRS',JSON.stringify(errs));
 await b.close();
})();
