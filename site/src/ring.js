// The turn round the tower. Two neighbouring pictures are bent to the camera between them using their depth,
// so sixty pictures move like many more. At rest one picture is drawn untouched, in full size.
import{ring,N,route,GATE,WH,LAST,look}from './geo.js'
const V=`#version 300 es
precision highp float;uniform sampler2D z;uniform vec3 p,f,r,u,P,F,R,U;uniform vec2 t,ts,s,ox;uniform float up;in vec2 a;out vec2 v;out float edge;
float inv(ivec2 q){vec2 c=texelFetch(z,clamp(q,ivec2(0),textureSize(z,0)-1),0).rg;return(c.r*255.*256.+c.g*255.)/65535.;}
void main(){v=a;vec2 n=vec2(a.x*2.-1.,1.-a.y*2.);ivec2 q=ivec2(a*(vec2(textureSize(z,0))-1.)+.5);float i=inv(q),d=i<.0001?90000.:10./i;
// one over depth is straight along any flat surface, so a bend in it is an edge: there the picture is not to be trusted
edge=max(abs(inv(q+ivec2(1,0))+inv(q-ivec2(1,0))-2.*i),abs(inv(q+ivec2(0,1))+inv(q-ivec2(0,1))-2.*i))/max(i,.003);
vec3 w=p+(f+r*n.x*ts.x+u*n.y*ts.y)*d-P;w.z+=up;float W=dot(w,F);gl_Position=vec4(dot(w,R)/t.x*s.x+ox.x*W,dot(w,U)/t.y*s.y+ox.y*W,W-2.,W);}`
// night keeps what is lit. Close up, white walls count as lit too (nr=1); from afar they would be mistaken for the last light in the sky
const G=`uniform float nr;vec3 night(vec3 c){float w=smoothstep(mix(.08,-.06,nr),mix(.3,.16,nr),(c.r-c.b)/max(c.r,.01))*smoothstep(.1,.36,c.r);w=max(w,smoothstep(.91,.98,dot(c,vec3(.3,.59,.11))));return mix(c*vec3(.16,.21,.34),c*vec3(1.,.95,.86),w);}`
const LIT=`${G}uniform sampler2D d,e;uniform float m;vec4 lit(vec2 v){vec4 A=texture(d,v);vec3 b=texture(e,v).rgb,c=mix(A.rgb,b,clamp(m,0.,1.));return vec4(mix(c,night(b),clamp(m-1.,0.,1.)),A.a);}`
// a picture bent to where the camera is; in alpha, how far it can be trusted (or, for the lifted floors, its own alpha)
const Fg=`#version 300 es
precision highp float;uniform float px;uniform bool solo;in vec2 v;in float edge;out vec4 o;${LIT}
void main(){vec2 X=dFdx(v),Y=dFdy(v);float k=abs(X.x*Y.y-X.y*Y.x)*px;if(k<.1)discard;vec4 c=lit(v);if(solo){if(edge>.3&&k<.35)discard;o=c;return;}o=vec4(c.rgb,(.06+.94*(1.-smoothstep(.02,.09,edge)))*smoothstep(.12,.6,k));}`
const Vf=`#version 300 es
in vec2 a;uniform vec2 s,ox;out vec2 v;void main(){v=a;gl_Position=vec4(vec2(a.x*2.-1.,1.-a.y*2.)*s+ox,0,1);}`
const Ff=`#version 300 es
precision highp float;in vec2 v;out vec4 o;${LIT}void main(){o=vec4(lit(v).rgb,1);}`
// the two bent pictures become one: by share, by trust, and where they disagree on distance the nearer one is right
const Fm=`#version 300 es
precision highp float;uniform sampler2D A,B,a_,b_;uniform float w;in vec2 v;out vec4 o;
void main(){vec2 q=vec2(v.x,1.-v.y);vec4 x=texture(A,q),y=texture(B,q);float i=1.-texture(a_,q).r,j=1.-texture(b_,q).r,f=(i-j)/max(max(i,j),1e-6),p=x.a*(1.-w),r=y.a*w,n=smoothstep(.02,.06,abs(f));
if(f>0.)r*=1.-n*smoothstep(.2,.5,x.a);else p*=1.-n*smoothstep(.2,.5,y.a);
if(p+r<1e-4){p=x.a;r=y.a;}float g=p+r;if(g<.002)discard;o=vec4((x.rgb*p+y.rgb*r)/g,1);}`
export function program(gl,v,f){const p=gl.createProgram();for(const[t,s]of[[gl.VERTEX_SHADER,v],[gl.FRAGMENT_SHADER,f]]){const h=gl.createShader(t);gl.shaderSource(h,s);gl.compileShader(h);if(!gl.getShaderParameter(h,gl.COMPILE_STATUS)&&!gl.isContextLost())throw Error(gl.getShaderInfoLog(h));gl.attachShader(p,h)}gl.linkProgram(p);const c={};return{use:()=>gl.useProgram(p),u:n=>n in c?c[n]:c[n]=gl.getUniformLocation(p,n),a:n=>gl.getAttribLocation(p,n)}}
export function image(url){return new Promise((ok,no)=>{const i=new Image;i.decoding='async';i.onload=()=>i.decode().then(()=>ok(i),()=>ok(i));i.onerror=no;i.src=url})}
export function makeRing(gl,dirty){
  const pr=program(gl,V,Fg),pf=program(gl,Vf,Ff),pm=program(gl,Vf,Fm),vb=gl.createBuffer(),ib=gl.createBuffer(),X=479,Y=299,v=new Float32Array((X+1)*(Y+1)*2),ix=new Uint32Array(X*Y*6);let k=0
  for(let y=0;y<=Y;y++)for(let x=0;x<=X;x++){v[k++]=x/X;v[k++]=y/Y}k=0
  for(let y=0;y<Y;y++)for(let x=0;x<X;x++){const i=y*(X+1)+x;ix.set([i,i+1,i+X+1,i+1,i+X+2,i+X+1],k);k+=6}
  const va=gl.createVertexArray();gl.bindVertexArray(va);gl.bindBuffer(gl.ARRAY_BUFFER,vb);gl.bufferData(gl.ARRAY_BUFFER,v,gl.STATIC_DRAW);gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,ib);gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,ix,gl.STATIC_DRAW);gl.enableVertexAttribArray(pr.a('a'));gl.vertexAttribPointer(pr.a('a'),2,gl.FLOAT,false,0,0);gl.bindVertexArray(null)
  const vq=gl.createVertexArray(),qb=gl.createBuffer();gl.bindVertexArray(vq);gl.bindBuffer(gl.ARRAY_BUFFER,qb);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([0,0,1,0,0,1,1,1]),gl.STATIC_DRAW);for(const q of[pf,pm]){gl.enableVertexAttribArray(q.a('a'));gl.vertexAttribPointer(q.a('a'),2,gl.FLOAT,false,0,0)}gl.bindVertexArray(null)
  // two places to bend pictures into, as large as the canvas
  let box=[],bw=0,bh=0;function boxes(){const w=gl.drawingBufferWidth,h=gl.drawingBufferHeight;if(w===bw&&h===bh)return;bw=w;bh=h;for(const b of box){gl.deleteTexture(b.c);gl.deleteTexture(b.d);gl.deleteFramebuffer(b.f)}
    box=[0,1].map(()=>{const c=gl.createTexture(),d=gl.createTexture(),f=gl.createFramebuffer();for(const[t,i,k,y,n]of[[c,gl.RGBA8,gl.RGBA,gl.UNSIGNED_BYTE],[d,gl.DEPTH_COMPONENT24,gl.DEPTH_COMPONENT,gl.UNSIGNED_INT]]){gl.bindTexture(gl.TEXTURE_2D,t);gl.texImage2D(gl.TEXTURE_2D,0,i,w,h,0,k,y,null);for(const[a,v]of[[gl.TEXTURE_MIN_FILTER,gl.NEAREST],[gl.TEXTURE_MAG_FILTER,gl.NEAREST],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]])gl.texParameteri(gl.TEXTURE_2D,a,v)}
      gl.bindFramebuffer(gl.FRAMEBUFFER,f);gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,c,0);gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.DEPTH_ATTACHMENT,gl.TEXTURE_2D,d,0);gl.bindFramebuffer(gl.FRAMEBUFFER,null);return{c,d,f}})}
  const tex=new Map,want=new Map
  function get(key){const t=tex.get(key);if(t){t.used=performance.now();return t.t}if(!want.has(key))load(key);return null}
  // small pictures come several to a sheet, so a turn or a flight is a few requests: one picture is cut out of it here
  const sheets=new Map,ORDER=['01','02','03','04','05','06','07','07c','08','09','10','11','12']
  function place(key){let m;if(m=/^(k\/\d\d\/)([dnz])(\w+)$/.exec(key)){const i=ORDER.indexOf(m[3]);return i<0?null:[m[1]+m[2],i,...(m[2]==='z'?[480,300,300]:[1040,650,656])]}
    if(m=/^z\/(\d)(\d)$/.exec(key))return['z/'+m[1],+m[2],480,300,300];if(m=/^(l\/[a-z]+)(\d\d)$/.exec(key))return[m[1]+Math.floor(m[2]/5),m[2]%5,960,600,608];return null}
  function cut(key){const q=place(key);if(!q)return image(`./v/${key}.webp`);const[u,i,w,h,step]=q
    if(!sheets.has(u)){const s=image(`./v/${u}.webp`);sheets.set(u,s);s.catch(()=>{}).then(()=>setTimeout(()=>sheets.delete(u),4000))}
    return sheets.get(u).then(im=>createImageBitmap(im,0,i*step,w,h,{colorSpaceConversion:w===480?'none':'default',premultiplyAlpha:'none'}).catch(()=>{const c=document.createElement('canvas');c.width=w;c.height=h;c.getContext('2d').drawImage(im,0,i*step,w,h,0,0,w,h);return c}))}
  function load(key){const pr_=cut(key).then(im=>{want.delete(key);const t=gl.createTexture(),z=/(^|\/)z/.test(key);gl.bindTexture(gl.TEXTURE_2D,t);gl.pixelStorei(gl.UNPACK_COLORSPACE_CONVERSION_WEBGL,z?gl.NONE:gl.BROWSER_DEFAULT_WEBGL);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA8,gl.RGBA,gl.UNSIGNED_BYTE,im);im.close?.();const f=z?gl.NEAREST:gl.LINEAR;gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,f);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,f);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);tex.set(key,{t,big:key[0]==='h',fly:key[0]==='k',used:performance.now()});sweep();dirty()}).catch(()=>{setTimeout(()=>want.delete(key),2500)});want.set(key,pr_);return pr_}
  function sweep(){for(const[big,max]of[[true,6],[false,innerWidth<800?70:190]]){const l=[...tex].filter(([,t])=>!t.fly&&t.big===big).sort((a,b)=>a[1].used-b[1].used);while(l.length>max){const[k,t]=l.shift();gl.deleteTexture(t.t);tex.delete(k)}}}
  const id=i=>String(((i%N)+N)%N).padStart(2,'0')
  let last={}
  function pics(i,m,still){const n=id(i),f=t=>(still&&get(`h/${t}${n}`))||get(`l/${t}${n}`);let d=m<1?f('day'):f('dusk'),e=m>0?f('dusk'):null;if(m>0&&m<1&&!e)e=d;return d&&{d,e:e||d}}
  // ---- shared by the turn and the flight
  let V0;const area=()=>gl.drawingBufferWidth*gl.drawingBufferHeight*V0.s[0]*V0.s[1],bind=l=>{l.forEach((t,i)=>{gl.activeTexture(gl.TEXTURE0+i);gl.bindTexture(gl.TEXTURE_2D,t)});gl.activeTexture(gl.TEXTURE0)}
  const start=(m,s,o=[0,0],n=0)=>{V0={m,s,o,n};gl.disable(gl.DEPTH_TEST);gl.disable(gl.BLEND)}
  /** one picture as it is, scaled: at rest, and under the bent ones where neither has anything */
  function flat(q,k=1){pf.use();gl.bindVertexArray(vq);bind([q.d,q.e]);gl.uniform1i(pf.u('d'),0);gl.uniform1i(pf.u('e'),1);gl.uniform1f(pf.u('m'),V0.m);gl.uniform1f(pf.u('nr'),V0.n);gl.uniform2f(pf.u('s'),V0.s[0]*k,V0.s[1]*k);gl.uniform2f(pf.u('ox'),...V0.o);gl.drawArrays(gl.TRIANGLE_STRIP,0,4)}
  function warp(g,c,up=0,solo=false){const o=g.c;pr.use();gl.bindVertexArray(va);gl.enable(gl.DEPTH_TEST);gl.clear(gl.DEPTH_BUFFER_BIT);bind([g.q.d,g.q.e,g.z]);gl.uniform1i(pr.u('d'),0);gl.uniform1i(pr.u('e'),1);gl.uniform1i(pr.u('z'),2);gl.uniform1f(pr.u('m'),V0.m);gl.uniform1f(pr.u('nr'),V0.n);gl.uniform2f(pr.u('s'),...V0.s);gl.uniform2f(pr.u('ox'),...V0.o);gl.uniform1f(pr.u('up'),up);gl.uniform1i(pr.u('solo'),solo);gl.uniform1f(pr.u('px'),area())
    for(const[n,v]of[['P',c.p],['F',c.f],['R',c.r],['U',c.u],['p',o.p],['f',o.f],['r',o.r],['u',o.u]])gl.uniform3fv(pr.u(n),v);gl.uniform2f(pr.u('t'),c.tx,c.ty);gl.uniform2f(pr.u('ts'),o.tx,o.ty);gl.drawElements(gl.TRIANGLES,ix.length,gl.UNSIGNED_INT,0);gl.disable(gl.DEPTH_TEST)}
  function pair(A,B,w,c){const ok=g=>g&&g.q&&g.z;boxes();gl.clearColor(0,0,0,0);[A,B].forEach((g,i)=>{gl.bindFramebuffer(gl.FRAMEBUFFER,box[i].f);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);if(ok(g))warp(g,c)});gl.bindFramebuffer(gl.FRAMEBUFFER,null)
    pm.use();gl.bindVertexArray(vq);bind([box[0].c,box[1].c,box[0].d,box[1].d]);['A','B','a_','b_'].forEach((n,i)=>gl.uniform1i(pm.u(n),i));gl.uniform1f(pm.u('w'),w);gl.uniform2f(pm.u('s'),1,1);gl.uniform2f(pm.u('ox'),0,0);gl.drawArrays(gl.TRIANGLE_STRIP,0,4)}
  // ---- the flight
  const ff=f=>String(f).padStart(2,'0'),kid=(j,cut)=>ff(j)+(cut?'c':'')
  const names=(f,m)=>{const l=[];for(let j=1;j<=LAST;j++)for(const c of j===WH?[0,1]:[0])l.push(kid(j,c));l.push('up');const k=`k/${ff(f)}/`;return l.flatMap(n=>[k+'z'+n,...(m<1?[k+'d'+n]:[]),...(m>0?[k+'n'+n]:[])])}
  function key(f,j,cut,m){if(j===0){const q=pics(GATE,m,false),z=get('z/'+id(GATE));return{q,z,c:ring(GATE)}}
    const k=`k/${ff(f)}/`,n=kid(j,cut&&j===WH),d=m<1?get(k+'d'+n):get(k+'n'+n),e=m>0?get(k+'n'+n):d;return{q:(d||e)&&{d:d||e,e:e||d},z:get(k+'z'+n),c:route(f,j)}}
  return{load,ready:i=>tex.has(`l/day${id(i)}`),
    /** ask for the pictures of one flight; the ones of other floors are dropped */
    fetch(f,m){for(const[k,t]of tex)if(t.fly&&!k.startsWith(`k/${ff(f)}/`)){gl.deleteTexture(t.t);tex.delete(k)}return Promise.all(names(f,m).map(k=>tex.has(k)?0:want.get(k)||load(k)))},
    has:(f,m)=>names(f,m).every(k=>tex.has(k)),
    /** u 0..LAST along the way to floor f, c where the drone is, lift how far the floors above have risen */
    fly(f,u,c,m,s,o,lift){const cut=u>=WH,i=Math.min(LAST-1,Math.floor(u)),w=u-i,A=key(f,i,cut,m),B=key(f,i+1,cut,m),n=w<.5?A:B,far=a=>Math.hypot(...a.p.map((v,j)=>v-a.at[j]));start(m,s,o,Math.max(0,Math.min(1,(u-6)/3)));gl.clearColor(.1,.15,.106,1);gl.clear(gl.COLOR_BUFFER_BIT)
      if(n.q)flat(n.q,Math.max(1.01,n.c.tx/c.tx*far(n.c)/far(c)));pair(A,B,w*w*(3-2*w),c)
      if(cut&&lift<150){const k=`k/${ff(f)}/`,d=m<1?get(k+'dup'):get(k+'nup'),e=m>0?get(k+'nup'):d,z=get(k+'zup');if((d||e)&&z){gl.enable(gl.BLEND);gl.blendFunc(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA);warp({q:{d:d||e,e:e||d},z,c:route(f,WH)},c,lift,true);gl.disable(gl.BLEND)}}},
    /** a in frames, m 0 day 1 dusk 2 night, s cover scale, still when the turn has stopped; c if the drone has already left the ring */
    draw(a,m,s,still,c){const i=Math.floor(a),w=a-i,near=w<.5?i:i+1;start(m,s)
      const q=pics(near,m,still);if(q)last=q;if(!last.d)return false;flat(last,c?152/Math.hypot(c.p[0]-1,c.p[1]):1)
      if(!c&&Math.abs(a-near)<.004)return true
      const g=j=>({q:pics(j,m,false),z:get('z/'+id(j)),c:ring(j)});pair(g(i),g(i+1),w*w*(3-2*w),c||ring(a));return true}}
}
