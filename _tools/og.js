const { chromium } = require('playwright-core');
(async()=>{
 const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'});
 const p=await b.newPage({viewport:{width:1200,height:630}});
 await p.goto('file:///workspace/prospects/sfingakviz/_tools/og.html',{waitUntil:'networkidle'}); await p.waitForTimeout(600);
 await p.screenshot({path:'../img/og.png'});
 const a=await b.newPage({viewport:{width:180,height:180}});
 await a.setContent('<body style="margin:0;background:#0A0A0B"><svg viewBox="0 0 64 64" width="180" height="180"><rect width="64" height="64" fill="#0A0A0B"/><circle cx="32" cy="32" r="25" fill="none" stroke="#D9A93A" stroke-width="2.2"/><path d="M23.5 25.5c0-5.2 3.8-8.5 8.7-8.5 4.9 0 8.3 3 8.3 7.3 0 6.3-8.4 6.2-8.4 13" fill="none" stroke="#EBC25A" stroke-width="4" stroke-linecap="round"/><circle cx="32.1" cy="46.6" r="2.8" fill="#EBC25A"/></svg></body>');
 await a.screenshot({path:'../apple-touch-icon.png'});
 await b.close();
})();
