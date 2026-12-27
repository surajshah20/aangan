// node case/grab.cjs OUT desk|phone
const{chromium}=require('playwright');const O=process.argv[2],ph=process.argv[3]==='phone';
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage(ph?{viewport:{width:390,height:844},deviceScaleFactor:3,isMobile:true,hasTouch:true,reducedMotion:'reduce'}:{viewport:{width:1440,height:900},deviceScaleFactor:2,reducedMotion:'reduce'});
await p.goto('http://localhost:5198/');await p.waitForSelector('#app.ready',{timeout:60000});
const shot=async(n,h,t,js)=>{await p.evaluate(h=>{location.hash=h},h);await p.waitForTimeout(1500);await p.evaluate(t=>__a.setTime(t),t);if(js)await p.evaluate(js);await p.waitForFunction(()=>[...document.images].every(i=>i.complete));await p.waitForTimeout(3500);await p.screenshot({path:`${O}/${n}.png`});console.log(n)};
if(ph){await shot('p_tower','',0);await shot('p_floor','home/kadam',0);await shot('p_walk','walk/living',0);await p.click('#book');await p.waitForTimeout(600);await p.screenshot({path:O+'/p_book.png'})}
else{await shot('s_tower','',0);await shot('s_dusk','',100);await p.mouse.move(720,400);await p.waitForTimeout(1200);await p.screenshot({path:O+'/s_dusk.png'});await p.mouse.move(5,890);await shot('s_floor','home/kadam',0);await shot('s_walk','walk/living',0);await shot('s_yard','walk/courtyard',0);await shot('s_night','walk/bedroom',100);await p.evaluate(()=>__a.setTime(0));await p.click('#book');await p.waitForTimeout(600);await p.screenshot({path:O+'/s_book.png'})}
await b.close()})();
