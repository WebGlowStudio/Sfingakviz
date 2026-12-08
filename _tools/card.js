const { chromium } = require('playwright-core');
(async()=>{
 const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
 const p=await b.newPage({viewport:{width:1004,height:1300},deviceScaleFactor:2});
 await p.goto('file:///workspace/prospects/sfingakviz/_tools/card.html',{waitUntil:'networkidle'}); await p.waitForTimeout(800);
 await p.locator('#front').screenshot({path:'../vizit-karta/front.png'});
 await p.locator('#back').screenshot({path:'../vizit-karta/back.png'});
 await b.close();
})();
