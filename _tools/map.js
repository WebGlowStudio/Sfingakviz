const { chromium } = require('playwright-core');
(async()=>{
 const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
 const p=await b.newPage({viewport:{width:1200,height:800}});
 p.on('requestfailed',r=>console.log('FAIL',r.url().slice(0,100),r.failure().errorText));
 await p.goto('http://127.0.0.1:18433/#lokacija',{waitUntil:'networkidle'}); await p.waitForTimeout(3000);
 const f=p.frames().map(f=>f.url().slice(0,120)); console.log(f);
 await p.screenshot({path:'/tmp/sf/map.png'});
 await b.close();
})();
