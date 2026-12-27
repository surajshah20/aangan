// Liquid glass. Each box bends what lies behind it near its rim, the way a thick lens does.
// Chromium can run that bend on the live picture; other browsers get the same glass without the bend.
const can=/Chrom(e|ium)\//.test(navigator.userAgent)&&CSS.supports('backdrop-filter','url(#a) blur(1px)')&&!matchMedia('(prefers-reduced-transparency:reduce)').matches
const NS='http://www.w3.org/2000/svg',el=(t,a)=>{const e=document.createElementNS(NS,t);for(const k in a)e.setAttribute(k,a[k]);return e}
let svg,n=0;const done=new WeakMap
/** red and green hold how far, and which way, each point looks: nothing in the middle, strongly inward at the rim */
function lens(w,h,r,rim){const k=Math.min(1,520/Math.max(w,h)),W=Math.max(2,Math.round(w*k)),H=Math.max(2,Math.round(h*k)),c=document.createElement('canvas');c.width=W;c.height=H;const x=c.getContext('2d'),d=x.createImageData(W,H),q=d.data
  for(let j=0;j<H;j++)for(let i=0;i<W;i++){const u=(i+.5)/k-w/2,v=(j+.5)/k-h/2,a=Math.abs(u)-w/2+r,b=Math.abs(v)-h/2+r,A=Math.max(a,0),B=Math.max(b,0),l=Math.hypot(A,B),s=-(l+Math.min(Math.max(a,b),0)-r)
    let nx=0,ny=0;if(l>0){nx=A/l*Math.sign(u);ny=B/l*Math.sign(v)}else if(a>b)nx=Math.sign(u);else ny=Math.sign(v)
    const t=Math.min(1,Math.max(0,1-s/rim)),f=1-Math.sqrt(1-t*t),o=(j*W+i)*4;q[o]=128-nx*f*127;q[o+1]=128-ny*f*127;q[o+2]=128;q[o+3]=255}
  x.putImageData(d,0,0);return c.toDataURL()}
function cut(e){const w=e.offsetWidth,h=e.offsetHeight;if(w<8||h<8)return;const o=done.get(e)||{},key=w+'x'+h;if(o.key===key)return;o.key=key
  const r=Math.min(parseFloat(getComputedStyle(e).borderTopLeftRadius)||0,w/2,h/2),rim=Math.min(26,Math.max(12,r*.9)),id=o.id||(o.id='g'+n++)
  if(!svg){svg=el('svg',{width:0,height:0,'aria-hidden':'true',style:'position:absolute'});document.body.append(svg)}
  o.f?.remove();o.f=el('filter',{id,'color-interpolation-filters':'sRGB',x:0,y:0,width:w,height:h,filterUnits:'userSpaceOnUse',primitiveUnits:'userSpaceOnUse'})
  o.f.append(el('feImage',{href:lens(w,h,r,rim),x:0,y:0,width:w,height:h,preserveAspectRatio:'none',result:'m'}),el('feDisplacementMap',{in:'SourceGraphic',in2:'m',scale:Math.round(rim*2.6),xChannelSelector:'R',yChannelSelector:'G'}));svg.append(o.f)
  e.style.setProperty('--bend',`url(#${id})`);done.set(e,o)}
const ro=can&&new ResizeObserver(l=>{for(const x of l)cut(x.target)})
export function glass(...l){for(const e of l){if(!e||e.dataset.g)continue;e.dataset.g=1;e.classList.add('glass');ro&&ro.observe(e,{box:'border-box'})}}
