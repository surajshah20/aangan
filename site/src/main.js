import'@fontsource-variable/anek-latin';import'@fontsource/tiro-devanagari-sanskrit/latin-400.css';import'@fontsource/tiro-devanagari-sanskrit/devanagari-400.css';import'./style.css'
import{homes,forBuy,forRent,price,word,crore,lakh,light,stay,toTower,OUTLINE}from './homes.js'
import{N,ring,doll,shot,band,pick,inside,route as way,GATE,WH,LAST}from './geo.js'
import{makeRing,image}from './ring.js'
import ways0 from './fly.json'
import{makePano}from './pano.js'
import{glass}from './glass.js'
const $=s=>document.querySelector(s),app=$('#app'),cv=$('#gl'),calm=matchMedia('(prefers-reduced-motion:reduce)').matches,phone=()=>innerWidth<820
const h=(t,a={},...k)=>{const e=document.createElement(t);for(const i in a)i.startsWith('on')?e.addEventListener(i.slice(2),a[i]):a[i]!==false&&a[i]!=null&&e.setAttribute(i,a[i]===true?'':a[i]);e.append(...k.flat(9).filter(x=>x!=null&&x!==false));return e}
const st={view:'tower',a:29,va:0,m:0,mt:0,home:null,hot:null,filter:'all',keep:new Set,stop:'living',yaw:0,pitch:-.06,from:null,x:1,idle:!calm,moved:false,years:6}
let gl,R,P,need=true,W=0,H=0;const dirty=()=>{need=true}
try{gl=cv.getContext('webgl2',{antialias:false,alpha:false,powerPreference:'high-performance'});R=makeRing(gl,dirty);P=makePano(gl,dirty)}catch(e){gl=null}
if(!gl){app.classList.add('flat');$('#stage').prepend(h('img',{class:'still',src:'./v/h/day28.webp',alt:'The Aangan tower above Phewa Lake'}))}
cv.addEventListener('webglcontextlost',e=>{e.preventDefault();setTimeout(()=>location.reload(),600)})
// ------------------------------------------------ rooms of the show home: where you stand, and what you can walk to
const ROOMS={living:{t:'Living room',p:[10.5,2.5],y:2.55,go:{kitchen:[5.8,-.6],courtyard:[10,5.4],bedroom:[4.25,4]}},kitchen:{t:'Kitchen and dining',p:[6.95,-.1],y:4.55,go:{living:[10.4,-.2],bedroom:[4.25,3.9],study:[6.6,-3.9]}},courtyard:{t:'Courtyard',p:[8.6,8.75],y:2.3,go:{living:[10,4],bedroom:[7.4,7.2]}},bedroom:{t:'Bedroom',p:[5.95,5.75],y:-.62,go:{bath:[3,4.8],kitchen:[4.25,4],courtyard:[7.6,8.4]}},bath:{t:'Bath',p:[2.2,6.9],y:-.35,go:{bedroom:[2.95,4.8]}},study:{t:'Study',p:[5.4,-5.95],y:3.6,go:{kitchen:[6.6,-3.9]}},arrival:{t:'Arrival court',out:true,y:.25,go:{}},roof:{t:'Roof garden',out:true,y:.95,go:{}}}
const SHOW=homes[22]
// ------------------------------------------------ size and fit
const size=()=>{const d=Math.min(devicePixelRatio||1,phone()?2:1.75);W=innerWidth;H=innerHeight;cv.width=W*d;cv.height=H*d;if(gl)gl.viewport(0,0,cv.width,cv.height);$('#over').setAttribute('viewBox',`0 0 ${W} ${H}`);fit();dirty()}
/** the picture covers the window: scale and offset from picture units to the page */
const cover=()=>{const k=Math.max(W/1600,H/1000);return{k,x:(W-1600*k)/2,y:(H-1000*k)/2}}
const toPage=(p,c=cover())=>[p[0]*c.k+c.x,p[1]*c.k+c.y]
const pageTo=(x,y)=>{const c=cover();return[(x-c.x)/c.k,(y-c.y)/c.k]}
const shown=q=>st.filter==='all'?true:st.filter==='buy'?forBuy(q):forRent(q)
const colour=q=>q.status==='taken'?'taken':st.filter==='buy'&&forBuy(q)?'buy':st.filter==='rent'&&forRent(q)?'rent':q.status
// ------------------------------------------------ draw
let t0=performance.now()
function frame(t){requestAnimationFrame(frame);const dt=Math.min(.05,(t-t0)/1000);t0=t;if(!gl)return
  if(st.m!==st.mt){const d=st.mt-st.m;st.m=Math.abs(d)<.004||calm?st.mt:st.m+d*Math.min(1,dt*7);need=true;tone()}
  if(st.fly){flight(dt);return}
  if(st.view==='tower'){
    if(st.to!=null){const d=st.to-st.a;st.a=Math.abs(d)<.003||calm?st.to:st.a+d*Math.min(1,dt*5);if(st.a===st.to)st.to=null;need=true}
    else if(!drag){if(Math.abs(st.va)>.05){st.a+=st.va*dt;st.va*=Math.exp(-dt*3.2);need=true}
      else if(st.idle){st.a+=dt*.55;need=true}
      else{st.va=0;const n=Math.round(st.a),d=n-st.a;if(d){st.a=Math.abs(d)<.003||calm?n:st.a+d*Math.min(1,dt*6);need=true}}}
    if(need){need=false;const k=cover(),s=[1600*k.k/W,1000*k.k/H];const still=!drag&&!st.idle&&Math.abs(st.va)<.06&&st.to==null;if(R.draw(st.a,st.m,s,still))app.classList.add('ready');mark()}}
  if(st.view==='walk'){if(st.x<1){st.x=calm?1:Math.min(1,st.x+dt/.75);need=true;if(st.x===1)st.from=null}
    if(!drag&&Math.abs(st.vy||0)>.01){st.yaw+=st.vy*dt;st.vy*=Math.exp(-dt*4);need=true}
    if(need){need=false;const[tx,ty]=fov();P.draw(st.stop,st.yaw,st.pitch,tx,ty,st.m,st.from,st.x);place()}}}
// ------------------------------------------------ the drone: round the tower, in to the storey, up over it while the floors above lift off, down onto the open plan
const FLY={in:3.6,out:2.6,push:.3},smooth=x=>x*x*(3-2*x),raise=u=>{const v=Math.max(0,(u-WH)/(LAST-WH));return 170*v*v}
/** where the picture sits on the page at u: over the whole window at first, beside the card at the end */
function frameAt(u,f){const a=cover(),s=$('#sheet').dataset.v?.split(',').map(Number)||[a.k,a.x,a.y],w=smooth(Math.min(1,Math.max(0,(u-WH)/(LAST-WH)))),T=ways0[f],t0=T[WH][6],t1=T[LAST][6],t=way(f,u).tx
  // the lens widens on the climb, so the size is carried as pixels for one unit of slope, not as picture width
  const k0=a.k/t0,k1=s[0]/t1,g=k0*Math.pow(k1/k0,w),k=g*t,cx=(a.x+800*a.k)*(1-w)+(s[1]+800*s[0])*w,cy=(a.y+500*a.k)*(1-w)+(s[2]+500*s[0])*w
  const hold=(c,half,size)=>half*2<size?c:Math.min(half,Math.max(size-half,c))// the picture always reaches the edges of the window
  const X=hold(cx,798*k,W),Y=hold(cy,498*k,H);return{s:[1600*k/W,1000*k/H],o:[X/W*2-1,1-Y/H*2]}}
function flight(dt){const F=st.fly;if(F.back){F.t+=dt;const x=Math.min(1,F.t/FLY.out),e=x<.5?2*x*x:1-Math.pow(-2*x+2,2)/2,u=LAST*(1-e);paintFly(F.f,u);if(x===1)F.end();return}
  if(F.u==null){// still on the ring: carve round to the front while starting to move in
    F.t+=dt;const x=F.T?Math.min(1,F.t/F.T):1,e=x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2,turn=F.from*(1-e),u=FLY.push*x*x;st.a=GATE+turn;const k=cover();R.draw(st.a,st.m,[1600*k.k/W,1000*k.k/H],false,way(F.f,u,turn));mark()
    if(x===1&&(F.ready||F.t>F.T+7)){if(!R.has(F.f,st.m)){F.end();return}F.u=u;F.t=0}return}
  F.t+=dt;const x=Math.min(1,F.t/FLY.in),v0=2*FLY.push/F.T*FLY.in,d=LAST-FLY.push,x2=x*x,x3=x2*x,u=FLY.push+(x3-2*x2+x)*v0+(3*x2-2*x3)*d;paintFly(F.f,u);if(x>.8)F.near();if(x===1)F.end()}
function paintFly(f,u){const p=frameAt(u,f);R.fly(f,u,way(f,u),st.m,p.s,p.o,raise(u))}
/** fly to a home; resolves when the drone has arrived, or at once if it is skipped */
function flyTo(q,near){return new Promise(ok=>{let n=0;const from=((st.a-GATE+N/2)%N+N)%N-N/2,F=st.fly={f:q.f,q,t:0,u:null,from,T:.55+Math.min(1,Math.abs(from)/30)*.75,near:()=>{if(!n){n=1;near()}},end:()=>{if(st.fly!==F)return;F.near();st.fly=null;app.classList.remove('flying');ok()}};st.va=0;st.to=null;st.idle=false;app.classList.add('flying');R.fetch(q.f,st.m).then(()=>F.ready=true,()=>F.ready=true)})}
function flyBack(f){return new Promise(ok=>{const F=st.fly={f,t:0,back:true,end:()=>{if(st.fly!==F)return;st.fly=null;st.a=GATE;st.va=0;app.classList.remove('flying');ok()}};app.classList.add('flying')})}
const skip=()=>st.fly&&st.fly.end()
const fov=()=>{const a=W/H,ty=a<1?.92:.62;return a<1?[ty*a,ty]:[Math.min(1.15,ty*a),Math.min(1.15,ty*a)/a]}
// ------------------------------------------------ marks on the tower
let bands=[]
function mark(){const o=$('#over'),c=ring(st.a),q=st.hot;bands=null
  if(!q||st.fly){o.replaceChildren();$('#tag').hidden=true;return}
  const k=cover(),p=band(q,c).map(v=>toPage(v,k)),e=document.createElementNS('http://www.w3.org/2000/svg','polygon');e.setAttribute('points',p.map(v=>v.map(n=>n.toFixed(1))).join(' '));e.setAttribute('class','band '+colour(q));o.replaceChildren(e)
  const g=$('#tag');g.hidden=false;const x=p.map(v=>v[0]),y=p.map(v=>v[1]),lx=Math.min(...x),rx=Math.max(...x),my=(Math.min(...y)+Math.max(...y))/2
  if(g.dataset.h!=q.i+st.filter){g.dataset.h=q.i+st.filter;g.replaceChildren(h('b',{},q.name),h('span',{},`Floor ${q.floor}`),h('span',{class:'p '+colour(q)},price(q)))}
  const w=g.offsetWidth,left=rx+w+24>W-(phone()?8:120);g.style.transform=`translate(${Math.max(8,Math.min(W-w-8,left?lx-w-14:rx+14))}px,${Math.max(70,Math.min(H-190,my-g.offsetHeight/2))}px)`}
let soon;const hot=q=>{if(st.hot===q)return;st.hot=q;clearTimeout(soon);if(q&&!st.idle&&R&&!calm&&!st.fly&&!navigator.connection?.saveData)soon=setTimeout(()=>R.fetch(q.f,st.m).catch(()=>{}),180);for(const b of document.querySelectorAll('#rail [data-i]'))b.classList.toggle('on',q&&+b.dataset.i===q.i);dirty()}
// ------------------------------------------------ pointer
let drag=null
const stage=$('#stage')
stage.addEventListener('pointerdown',e=>{if(e.button||e.target.closest('button'))return;if(st.fly){skip();return}drag={x:e.clientX,y:e.clientY,a:st.a,yaw:st.yaw,pitch:st.pitch,t:performance.now(),d:0,lx:e.clientX,lt:performance.now(),v:0};if(st.idle){st.idle=false}st.to=null;stage.setPointerCapture(e.pointerId);hintGone()})
stage.addEventListener('pointermove',e=>{
  if(st.fly)return;if(!drag){if(st.view==='tower'&&e.pointerType==='mouse'){const q=pick(ring(st.a),...pageTo(e.clientX,e.clientY));hot(q&&shown(q)?q:null);stage.style.cursor=st.hot?'pointer':'grab'}
    if(st.view==='floor'&&e.pointerType==='mouse'){const q=half(e.clientX,e.clientY);stage.style.cursor=q?'pointer':'default';outline(q)}return}
  const dx=e.clientX-drag.x,dy=e.clientY-drag.y,n=performance.now();drag.d=Math.max(drag.d,Math.hypot(dx,dy));const dt=Math.max(1,n-drag.lt);drag.v=drag.v*.6+(e.clientX-drag.lx)/dt*1000*.4;drag.lx=e.clientX;drag.lt=n
  if(st.view==='tower'){st.a=drag.a+dx/(phone()?17:26);if(drag.d>6)hot(null)}
  if(st.view==='walk'){const[tx,ty]=fov();st.yaw=drag.yaw-dx/W*2*tx*.95;st.pitch=Math.max(-1.1,Math.min(1.1,drag.pitch+dy/H*2*ty*.95))}dirty()})
const up=e=>{if(!drag)return;const g=drag;drag=null;const fresh=performance.now()-g.lt<80;dirty()
  if(g.d<7&&e.type==='pointerup'){if(st.view==='tower'){const q=pick(ring(st.a),...pageTo(e.clientX,e.clientY));if(q&&shown(q)){if(e.pointerType==='mouse'||st.hot===q)go(q);else hot(q)}else hot(null)}
    if(st.view==='floor'){const q=half(e.clientX,e.clientY);if(q&&q!==st.home)go(q)}return}
  if(st.view==='tower')st.va=calm||!fresh?0:Math.max(-26,Math.min(26,g.v/(phone()?17:26)));if(st.view==='walk')st.vy=calm||!fresh?0:-g.v/W*2*fov()[0]*.8}
stage.addEventListener('pointerup',up);stage.addEventListener('pointercancel',up);stage.addEventListener('pointerleave',e=>{if(!drag&&e.pointerType==='mouse')hot(null)})
cv.tabIndex=0;cv.addEventListener('keydown',e=>{if(st.fly)return;const d={ArrowLeft:-1,ArrowRight:1}[e.key],v={ArrowUp:1,ArrowDown:-1}[e.key];if(!d&&!v)return;e.preventDefault();st.idle=false;hintGone()
  if(st.view==='tower'&&d)st.to=Math.round((st.to??st.a)+d);if(st.view==='tower'&&v){const f=st.hot?st.hot.i+v*2:st.home?st.home.i:20;hot(homes[Math.max(0,Math.min(39,f))])}
  if(st.view==='walk'){if(d)st.yaw+=d*.2;if(v)st.pitch=Math.max(-1.1,Math.min(1.1,st.pitch+v*.12))}dirty()})
cv.addEventListener('keyup',e=>{if(e.key==='Enter'&&st.view==='tower'&&st.hot)go(st.hot)})
// ------------------------------------------------ the open floor
const kind=q=>`${q.odd?1:0}${q.turn}`
function fit(){if(st.view!=='floor')return;const s=$('#sheet'),q=st.home,p=phone(),pw=p?W:W-Math.min(400,W*.34),ph=p?H*.5:H,z=35/24.5,k=z*(p?Math.max(H*.68/1000,W/1050):Math.max(Math.min(pw/1500,H/930),H/1300))
  const[a,b]=toTower(q,7.5,1),[cx,cy]=shot(doll,[a,b,1]),fx=p?.95:.2,mx=800+(cx-800)*fx,my=p?500+(cy-500)*.55:500
  s.style.width=1600*k+'px';s.style.height=1000*k+'px';const x=Math.min(0,Math.max(W-1600*k,(p?pw:pw-8)/2-mx*k)),y=p?Math.min(0,ph/2-my*k+20):Math.min(0,Math.max(H-1000*k,H/2-my*k));s.style.transform=`translate(${x}px,${y}px)`;s.dataset.v=[k,x,y]}
function half(cx,cy){const v=$('#sheet').dataset.v;if(!v||st.view!=='floor')return null;const[k,x,y]=v.split(',').map(Number);for(const q of pair(st.home))if(inside(edge(q),(cx-x)/k,(cy-y)/k))return q;return null}
const pair=q=>[homes[q.f*2],homes[q.f*2+1]],edge=q=>OUTLINE.map(([x,y])=>{const[a,b]=toTower(q,x,y);return shot(doll,[a,b,.05])})
let ov=null;function outline(q){if(ov===q)return;ov=q;const s=$('#fover');s.replaceChildren(...pair(st.home).map(g=>{const e=document.createElementNS('http://www.w3.org/2000/svg','polygon');e.setAttribute('points',edge(g).map(v=>v.slice(0,2).map(n=>n.toFixed(1))).join(' '));e.setAttribute('class',(g===st.home?'sel ':'')+(g===q&&g!==st.home?'hov':''));return e}))}
let busy=0
const pics=f=>{const n=String(f).padStart(2,'0');return[`./v/f/${n}_day.webp`,`./v/f/${n}_dusk.webp`]}
// while a home is open, bring in the pictures for the flight home, for this floor and this hour
let stocking;const stock=()=>{clearTimeout(stocking);if(calm||!gl||navigator.connection?.saveData)return;stocking=setTimeout(()=>{if(st.home&&st.view!=='tower'&&!st.fly)R.fetch(st.home.f,st.mt).catch(()=>{})},700)}
async function openFloor(q,first){const was=st.home,same=was&&!first&&was.f===q.f&&!$('#open').hidden;st.home=q;const my=++busy
  if(same){card(q);fit();ov=0;outline(null);return}
  const o=$('#open'),a=$('#fday'),b=$('#fdusk'),[d,k]=pics(q.f),got=image(d).catch(()=>{});image(k).catch(()=>{});st.hot=q
  const set=()=>{a.src=d;b.src=k;a.alt=`Floor ${q.floor} seen from above with its two homes, ${pair(q)[0].name} and ${pair(q)[1].name}, furnished`}
  const enter=()=>{if(my!==busy)return;card(q);view('floor')}
  if(first&&!calm&&gl&&st.moved&&st.view==='tower'){$('#say').textContent=`Flying to ${q.name}, floor ${q.floor}`;st.home=q;fitFor(q);await flyTo(q,enter);if(my!==busy)return}
  await got;if(my!==busy)return
  if(!first){o.classList.remove('in');await new Promise(r=>setTimeout(r,calm?0:260));if(my!==busy)return}
  set();await a.decode?.().catch(()=>{});if(my!==busy)return
  if(st.view!=='floor'||first)enter();if(!first)card(q);o.hidden=false;o.classList.remove('in');fit();ov=0;outline(null);o.offsetWidth;o.classList.add('in');stock()}
/** the way back: the plan closes, the floors come down again, the drone pulls out to the ring */
async function closeFloor(){const q=st.home,my=++busy;if(!q||calm||!gl||!R.has(q.f,st.m))return false
  fitFor(q);const F=flyBack(q.f);st.view='tower';paintFly(q.f,LAST);view('tower');await F;return my===busy}
const fitFor=q=>{const v=st.view;st.view='floor';fit();st.view=v}
function go(q){location.hash='home/'+q.name.toLowerCase()}
// ------------------------------------------------ plan of one home, north always up
const LINE=(q,p)=>p.map(([x,y])=>{const[a,b]=toTower(q,x,y);return`${(a*10).toFixed(0)},${(-b*10).toFixed(0)}`}).join(' ')
function plan(q,o={}){const B=OUTLINE.map(([x,y])=>toTower(q,x,y)),xs=B.map(p=>p[0]*10),ys=B.map(p=>-p[1]*10),x0=Math.min(...xs)-6,y0=Math.min(...ys)-6,w=Math.max(...xs)-x0+6,g=Math.max(...ys)-y0+6
  const poly=(p,c)=>`<polygon class="${c}" points="${LINE(q,p)}"/>`,line=(p,c='w')=>`<polyline class="${c}" points="${LINE(q,p)}"/>`,txt=(x,y,t)=>{const[a,b]=toTower(q,x,y);return`<text x="${a*10}" y="${-b*10+4}">${t}</text>`}
  const[tx,ty]=toTower(q,11.5,7.7),here=o.at?(([a,b])=>`<g class="me" transform="translate(${a*10} ${-b*10}) rotate(${o.yaw*180/Math.PI})"><path d="M0 0L-17 -34A38 38 0 0 1 17 -34Z"/><circle r="6"/></g>`)(toTower(q,...o.at)):''
  return`<svg class="plan" viewBox="${x0} ${y0} ${w} ${g}" role="img" aria-label="Plan of ${q.name}: living room, kitchen, bedroom, bath, study, entrance and courtyard, north at the top">${poly(OUTLINE,'deck')}${poly([[7.4,4],[16.2,4],[16.2,12.2],[7.4,12.2]],'yard')}${poly([[0,-10],[7.4,-10],[7.4,-4],[14,-4],[14,4],[7.4,4],[7.4,10],[0,10]],'in')}${poly([[0,-2.4],[3.4,-2.4],[3.4,2.4],[0,2.4]],'core')}${line([[3.4,4],[3.7,4]])}${line([[4.8,4],[7.4,4],[7.4,10],[0,10]],'g')}${line([[0,4],[3.7,4]])}${line([[4.8,4],[7.4,4]])}${line([[2.95,10],[2.95,5.3]])}${line([[3.4,-3.9],[6.1,-3.9]])}${line([[7.1,-3.9],[7.4,-3.9]])}${line([[2.95,-4],[2.95,-10]])}${line([[7.4,4],[14,4],[14,-4],[7.4,-4],[7.4,-10],[0,-10]],'g')}<circle class="tree" cx="${tx*10}" cy="${-ty*10}" r="22"/>${o.at?'':txt(10.4,0,1)+txt(5.4,-.4,2)+txt(5.2,7.4,3)+txt(1.5,7.2,4)+txt(5.2,-7,5)+txt(1.5,-7,6)}${here}</svg>`}
function stayBox(q){const n=st.years,s=stay(q,n),box=h('div',{class:'stay'});const say=()=>{const s=stay(q,st.years),y=st.years;out.textContent=y===1?'1 year':`${y} years`;res.replaceChildren(h('p',{},'Renting costs ',h('b',{},lakh(s.rent)),'.'),h('p',{},'Buying costs ',h('b',{},lakh(s.interest+s.upkeep)),' in interest and upkeep, and you own ',h('b',{},crore(s.owned)),' of the home.'))}
  const out=h('output',{}),res=h('div',{class:'res','aria-live':'polite'}),r=h('input',{type:'range',min:1,max:20,value:n,'aria-label':'Years you will stay',oninput:e=>{st.years=+e.target.value;say()}});box.append(h('label',{},'If you stay ',out),r,res,h('small',{},'Example sums: 30% down, 20-year loan at 10%, upkeep 0.6% a year, rent rising 5% a year.'));say();return box}
function card(q){const c=$('#card'),[a,b]=pair(q),f=homes.filter(shown);c.hidden=false;c.scrollTop=0
  c.replaceChildren(h('div',{class:'two',role:'group','aria-label':`Homes on floor ${q.floor}`},[a,b].map(x=>h('button',{'aria-pressed':String(x===q),onclick:()=>go(x)},h('i',{class:'dot '+x.status}),x.name))),
    h('div',{class:'name'},h('h2',{tabindex:'-1'},q.name),h('p',{},`Named after the ${q.tree} tree in its courtyard. Floor ${q.floor}, ${q.up} m above the ground.`)),
    h('p',{class:'price '+q.status},q.status==='taken'?'Taken':[forBuy(q)&&h('span',{},h('small',{},'Buy'),crore(q.buy)),forRent(q)&&h('span',{},h('small',{},'Rent, a month'),lakh(q.rent))]),
    h('div',{class:'pl'},Object.assign(h('div'),{innerHTML:plan(q)}),h('ol',{},['Living room','Kitchen, dining','Bedroom','Bath','Study, guests','Entrance'].map(t=>h('li',{},t)))),
    h('dl',{},[['Inside','172 m²'],['Courtyard','70 m²'],['Living room faces',q.live],['Courtyard faces',q.yard]].map(([k,v])=>h('div',{},h('dt',{},k),h('dd',{},v)))),
    h('p',{class:'sun'},light[q.live]+(q.lake?(q.live==='north'?'.':'. The bedroom looks at the lake.'):'.')),
    h('div',{class:'act'},h('button',{class:'go',onclick:()=>{location.hash='walk/living'}},'Walk through it'),q.status!=='taken'&&h('button',{class:'line','aria-pressed':String(st.keep.has(q.i)),onclick:e=>{st.keep.has(q.i)?st.keep.delete(q.i):st.keep.add(q.i);e.currentTarget.setAttribute('aria-pressed',String(st.keep.has(q.i)));e.currentTarget.textContent=st.keep.has(q.i)?'On your visit list':'Add to visit';bookLabel()}},st.keep.has(q.i)?'On your visit list':'Add to visit')),
    ...(q.status==='both'?[stayBox(q)]:[]));stepper()}
const bookLabel=()=>{$('#book').textContent=st.keep.size?`Book a visit (${st.keep.size})`:'Book a visit'}
// ------------------------------------------------ walking
function room(s){const o=ROOMS[s];if(!o)return room('living');const from=st.view==='walk'&&s!==st.stop?{s:st.stop,yaw:st.yaw,pitch:st.pitch}:null
  P?.open(`${s}_day`);if(st.mt>0)P?.open(`${s}_dusk`)
  const set=()=>{st.from=from&&!calm?from:null;st.x=st.from?0:1;const keep=from&&!o.out&&!ROOMS[from.s].out&&st.next!=null;st.stop=s;st.yaw=keep?st.next:o.y;st.next=null;st.pitch=-.06;st.vy=0;view('walk');walkbar();sharpen();dirty();$('#say').textContent=o.t}
  const w=P?.open(`${s}_${st.mt>0?'dusk':'day'}`);w?w.low.then(set,set):set()}
const sharpen=()=>{if(!P||st.view!=='walk')return;if(st.mt<1)P.sharp(`${st.stop}_day`);if(st.mt>0)P.sharp(`${st.stop}_dusk`)}
function walkbar(){const o=ROOMS[st.stop],w=$('#walk'),q=st.home||SHOW;w.hidden=false
  const note=o.out?null:q===SHOW?`You are in ${SHOW.name}, the show home on floor 12.`:`This is ${SHOW.name}, the show home on floor 12. ${q.name} has the same rooms${q.odd&&q.side>0&&!q.turn?', on floor '+q.floor:`, with its living room facing ${q.live}`}.`
  w.replaceChildren(h('div',{class:'tabs',role:'group','aria-label':'Rooms'},Object.entries(ROOMS).map(([k,r])=>[k==='arrival'&&h('i',{class:'gap'}),h('button',{'aria-pressed':String(k===st.stop),onclick:()=>{st.next=null;location.hash='walk/'+k}},r.t)])),h('div',{class:'where'},!o.out&&Object.assign(h('div',{id:'mini'}),{innerHTML:plan(SHOW,{at:o.p,yaw:st.yaw})}),note&&h('p',{},note)))
  glass(...w.children);w.querySelector('[aria-pressed=true]').scrollIntoView({inline:'center',block:'nearest'})
  $('#spots').replaceChildren(...Object.entries(o.go).map(([k,p])=>h('button',{class:'spot','data-x':p[0]-o.p[0],'data-y':p[1]-o.p[1],onclick:()=>{const g=ROOMS[k];st.next=Math.atan2(p[0]-o.p[0],p[1]-o.p[1]);if(k==='bath'||k==='courtyard'||k==='study'||k==='bedroom')st.next=g.y;location.hash='walk/'+k}},h('i'),h('span',{class:'glass'},ROOMS[k].t))))}
function place(){const[tx,ty]=fov(),cy=Math.cos(st.yaw),sy=Math.sin(st.yaw),cp=Math.cos(st.pitch),sp=Math.sin(st.pitch)
  for(const e of $('#spots').children){const x=+e.dataset.x,y=+e.dataset.y,z=-.55,r=x*cy-y*sy,f0=x*sy+y*cy,f=f0*cp+z*sp,u=z*cp-f0*sp,on=f>.3&&Math.abs(r/f)<tx*1.05&&st.x>.6;e.style.visibility=on?'visible':'hidden';if(on)e.style.transform=`translate(${W/2+r/f/tx*W/2}px,${Math.min(H-(phone()?230:170),H/2-u/f/ty*H/2)}px)`}
  const m=$('#mini .me');if(m){const[a,b]=ROOMS[st.stop].p;m.setAttribute('transform',`translate(${a*10} ${-b*10}) rotate(${st.yaw*180/Math.PI})`)}}
// ------------------------------------------------ views
function view(v){st.view=v;app.dataset.view=v;$('#card').hidden=v!=='floor';$('#walk').hidden=v!=='walk';$('#back').hidden=v==='tower';$('#back').textContent=v==='walk'&&st.home?`Back to ${st.home.name}`:'Back to the tower'
  if(v!=='floor'){$('#open').hidden=true}if(v!=='walk')$('#spots').replaceChildren();if(v!=='tower'){$('#over').replaceChildren();$('#tag').hidden=true}
  cv.setAttribute('aria-label',v==='walk'?`${ROOMS[st.stop].t}. Arrow keys look around.`:'The Aangan tower. Left and right keys turn it, up and down choose a home, Enter opens it.');stepper();dirty()}
const skipHard=()=>{busy++;if(st.fly){st.fly=null;app.classList.remove('flying')}}
function route(){const[a,b]=location.hash.slice(1).split('/'),q=a==='home'&&homes.find(x=>x.name.toLowerCase()===b);st.idle=st.idle&&!a
  if(q)(st.fly&&skipHard(),openFloor(q,st.view!=='floor')).then(()=>{if(st.moved)$('#card h2')?.focus({preventScroll:true})});else if(a==='walk'){skipHard();room(ROOMS[b]?b:'living')}else{const back=()=>{hot(null);view('tower');if(st.moved)hot(st.home&&shown(st.home)?st.home:null)};if(st.view==='floor'&&!st.fly&&st.home&&!$('#open').hidden)closeFloor().then(ok=>ok!==false?back():st.view!=='tower'&&location.hash.length<2&&back());else{skipHard();back()}}
  if(st.moved)hintGone();st.moved=true}
addEventListener('hashchange',route);$('#back').onclick=()=>{location.hash=st.view==='walk'&&st.home?'home/'+st.home.name.toLowerCase():''}
$('.logo').onclick=e=>{e.preventDefault();st.home=null;location.hash=''}
addEventListener('keydown',e=>{if(st.fly&&/^(Escape|Enter| )$/.test(e.key)){e.preventDefault();skip()}else if(e.key==='Escape'&&!$('#dlg').open&&st.view!=='tower')$('#back').click()})
// ------------------------------------------------ rail, filter, stepper
function rail(){const r=$('#rail');r.replaceChildren(h('div',{class:'cols','aria-hidden':'true'},h('span',{},'Floor')),...[...Array(20)].map((_,i)=>{const f=19-i;return h('div',{class:'row'},[homes[f*2+1],homes[f*2]].map(q=>h('button',{'data-i':q.i,class:'cell '+colour(q)+(shown(q)?'':' off'),'aria-label':`${q.name}, floor ${q.floor}, ${price(q)}`,onmouseenter:()=>face(q),onfocus:()=>face(q),onclick:()=>go(q)})),h('span',{'aria-hidden':'true'},f%5===4||!f?f+1:''))}))
  r.append(h('div',{class:'key'},[['buy','Buy'],['rent','Rent'],['both','Either'],['taken','Taken']].map(([k,t])=>h('span',{},h('i',{class:'dot '+k}),t))))}
/** turn the tower, if needed, so the home can be seen */
function face(q){st.idle=false;hot(q);const[x,y]=toTower(q,1,.25),w=Math.atan2(x,y)/(2*Math.PI)*N;let d=((w-st.a+N/2)%N+N)%N-N/2;if(Math.abs(d)>12)st.to=Math.round(st.a+d-Math.sign(d)*7)}
function filter(){const n={all:homes.filter(q=>q.status!=='taken').length,buy:homes.filter(forBuy).length,rent:homes.filter(forRent).length};$('#filter').replaceChildren(...[['all','All'],['buy','Buy'],['rent','Rent']].map(([k,t])=>h('button',{role:'radio','aria-checked':String(st.filter===k),tabindex:st.filter===k?0:-1,onclick:()=>{st.filter=k;filter();rail();stepper();hot(null);$('#say').textContent=`${n[k]} homes`},onkeydown:e=>{if(/Arrow/.test(e.key)){const b=e.currentTarget[/Right|Down/.test(e.key)?'nextSibling':'previousSibling'];if(b){b.click();$('#filter [aria-checked=true]').focus()}}}},t,h('small',{},n[k]))))}
/** phones: floors by plus and minus, both homes as buttons */
function stepper(){const q=st.home||st.hot||homes[22],f=q.f,s=$('#step');if(!phone()||st.view==='walk'){s.replaceChildren();return}
  const to=d=>{const n=homes[Math.max(0,Math.min(39,q.i+d*2))];if(st.view==='floor')go(n);else{st.home=n;face(n);stepper()}}
  s.replaceChildren(h('button',{'aria-label':'One floor down',onclick:()=>to(-1),disabled:f===0},'−'),h('b',{},`Floor ${f+1}`),h('button',{'aria-label':'One floor up',onclick:()=>to(1),disabled:f===19},'+'),...(st.view==='tower'?pair(q).map(x=>h('button',{class:'pick',onclick:()=>go(x)},h('i',{class:'dot '+colour(x)}),x.name)):[]))}
// ------------------------------------------------ time
const hour=$('#hour');const tone=()=>{app.classList.toggle('dark',st.m>.55);$('#fdusk').style.opacity=Math.min(1,st.m);$('#open').style.setProperty('--n',Math.max(0,st.m-1))}
function setTime(v,snap){st.mt=v/100;hour.value=v;if(calm)st.m=st.mt;tone();hour.setAttribute('aria-valuetext',v<35?'Day':v<70?'Sunset':v<140?'Dusk':'Night');sharpen();dirty();stock();for(const b of document.querySelectorAll('.names button'))b.classList.toggle('on',Math.abs(b.dataset.t-v)<34)}
hour.oninput=()=>setTime(+hour.value);for(const b of document.querySelectorAll('.names button'))b.onclick=()=>setTime(+b.dataset.t)
// ------------------------------------------------ visit
function days(){const o=[],d=new Date;while(o.length<8){d.setDate(d.getDate()+1);if(d.getDay()!==6)o.push(new Date(d))}return o}
function visit(){const d=$('#dlg'),free=homes.filter(q=>q.status!=='taken');if(!st.keep.size&&st.home&&st.home.status!=='taken')st.keep.add(st.home.i)
  const s={day:0,t:'10:00'},D=days(),fmt=x=>x.toLocaleDateString('en-GB',{weekday:'short',day:'numeric',month:'short'}),group=(name,list,val,on)=>h('div',{class:'chips',role:'radiogroup','aria-label':name},list.map(([v,t])=>h('label',{},h('input',{type:'radio',name,value:v,checked:v===val,onchange:()=>on(v)}),h('span',{},t))))
  const chosen=h('div',{class:'chosen'}),sel=h('select',{'aria-label':'Add a home',onchange:e=>{if(e.target.value){st.keep.add(+e.target.value);show()}}}),err=h('p',{class:'err',role:'alert'})
  const show=()=>{chosen.replaceChildren(...[...st.keep].map(i=>h('span',{},homes[i].name,` floor ${homes[i].floor}`,h('button',{type:'button','aria-label':`Remove ${homes[i].name}`,onclick:()=>{st.keep.delete(i);show()}},'×'))));sel.replaceChildren(h('option',{value:''},st.keep.size?'Add another home':'Choose a home'),...free.filter(q=>!st.keep.has(q.i)).map(q=>h('option',{value:q.i},`${q.name}, floor ${q.floor}, ${word(q).toLowerCase()}`)));err.textContent='';bookLabel()}
  show();const F=h('form',{method:'dialog',onsubmit:e=>{e.preventDefault();if(!st.keep.size){err.textContent='Choose at least one home to see.';sel.focus();return}done()}},h('button',{type:'button',class:'x','aria-label':'Close',onclick:()=>d.close()},'×'),h('h2',{id:'dt'},'Come and see it'),h('p',{},'Up to an hour. You see your homes, the roof garden and the lake path.'),h('h3',{},'Homes'),chosen,sel,err,h('h3',{},'Day'),group('day',D.map((x,i)=>[i,fmt(x)]),0,v=>s.day=v),h('h3',{},'Time'),group('time',[['10:00','10:00'],['12:00','12:00'],['14:30','14:30'],['17:00','17:00, for the evening light']],'10:00',v=>s.t=v),h('button',{class:'go'},'Make my visit card'))
  function done(){const list=[...st.keep].map(i=>homes[i]),text=`Aangan, visit on ${fmt(D[s.day])} at ${s.t}\n${list.map(q=>`${q.name}, floor ${q.floor}, ${price(q)}`).join('\n')}`,b=h('button',{type:'button',class:'line',onclick:async()=>{try{await navigator.clipboard.writeText(text);b.textContent='Copied'}catch{b.textContent='Copying is blocked here'}}},'Copy the details')
    d.replaceChildren(h('div',{class:'done'},h('button',{type:'button',class:'x','aria-label':'Close',onclick:()=>d.close()},'×'),h('h2',{id:'dt',tabindex:'-1'},`${fmt(D[s.day])}, ${s.t}`),h('ul',{},list.map(q=>h('li',{},h('b',{},q.name),h('span',{},`Floor ${q.floor}. ${price(q)}`)))),h('p',{},'This is a concept, so nothing was sent and no one is waiting. On a real building this card would reach the sales team and your phone.'),b));d.querySelector('h2').focus()}
  d.className='book';d.replaceChildren(F);d.showModal()}
$('#book').onclick=visit
$('#about').onclick=()=>{const d=$('#dlg');d.className='abt';d.replaceChildren(h('div',{},h('button',{type:'button',class:'x','aria-label':'Close',onclick:()=>d.close()},'×'),h('h2',{id:'dt'},'About this concept'),h('p',{},'Aangan (आँगन) is the Nepali word for the open courtyard of a house, where grain dries, children play and the family sits in the sun. City flats lose it. This tower gives every home one.'),h('p',{},'Rash Studio designed it on its own account. The building, homes, prices and availability are invented, and nothing here is for sale.'),h('p',{},'The hillside, Phewa Lake and the mountains are shaped from open elevation data (Terrain Tiles, from SRTM and other public sources). The forest and the houses are ours. Furniture, plants and textures are partly from Poly Haven, CC0. Everything was modelled and rendered in Blender.')));d.showModal()}
$('#dlg').addEventListener('click',e=>{if(e.target===e.currentTarget)e.currentTarget.close()})
// ------------------------------------------------ list of every home, for keyboards and screen readers
$('#skip').onclick=e=>{e.preventDefault();const s=$('#homes');s.hidden=false;s.replaceChildren(h('button',{class:'line',onclick:()=>{s.hidden=true;cv.focus()}},'Close the list'),h('ul',{},homes.map(q=>h('li',{},h('button',{onclick:()=>{s.hidden=true;go(q)}},`${q.name}, floor ${q.floor}, living room faces ${q.live}. ${price(q)}`)))));s.querySelector('button').focus()}
// ------------------------------------------------ hint
let hinted=false;function hintGone(){if(hinted)return;hinted=true;$('#hint').classList.add('gone')}
$('#hint').textContent=matchMedia('(pointer:coarse)').matches?'Forty homes, each with its own courtyard. Drag to turn, tap a floor.':'Drag to turn. Click a floor to open it.'
glass($('.logo'),$('#about'),$('#filter'),$('#book'),$('#rail'),$('#time'),$('#intro'),$('#card'),$('#back'),$('#tag'),$('#hint'),$('#step'));filter();rail();setTime(0);addEventListener('resize',()=>{size();stepper()});size();view('tower');route();st.moved=true
// first the pictures near the first view, then the rest of the turn, quietly
if(R)(async()=>{const near=[...Array(N).keys()].map(i=>i%2?-(i+1)/2:i/2);const id=i=>String(((29+i)%N+N)%N).padStart(2,'0');await R.load('l/day29');dirty();if(navigator.connection?.saveData)return;for(let i=0;i<N;i+=4)await Promise.all(near.slice(i,i+4).map(k=>image(`./v/l/day${id(k)}.webp`).catch(()=>{})))})()
requestAnimationFrame(frame);window.__a={LAST,FLY,paintFly,way,R:()=>R,fitFor,st,homes,setTime,ring,pick,go}
