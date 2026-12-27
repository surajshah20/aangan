// Standing in a room: six square pictures round you, by day and at dusk.
import{program,image}from './ring.js'
const V=`#version 300 es
in vec2 a;out vec2 v;void main(){v=a;gl_Position=vec4(a,0,1);}`
const F=`#version 300 es
precision highp float;uniform samplerCube d,e,D,E;uniform float m,x;uniform vec2 yp,t;uniform vec2 yp2;in vec2 v;out vec4 o;
// after dusk only the sky outside goes darker; blue or pink, it has more blue than green, and nothing lit by a lamp does
vec3 room(vec3 c){return c*mix(vec3(.94,.91,.88),vec3(.2,.25,.4),smoothstep(-.036,.02,c.b-c.g)*(1.-smoothstep(.84,.95,min(c.g,c.b))));}
vec3 dir(vec2 q,float k){vec3 c=vec3(v.x*t.x*k,1.,v.y*t.y*k);float s=sin(q.y),h=cos(q.y);c=vec3(c.x,c.y*h-c.z*s,c.y*s+c.z*h);s=sin(q.x);h=cos(q.x);c=vec3(c.x*h+c.y*s,-c.x*s+c.y*h,c.z);return c.xzy;}
vec3 lit(vec3 a,vec3 b){vec3 c=mix(a,b,clamp(m,0.,1.));return mix(c,room(b),clamp(m-1.,0.,1.));}
void main(){vec3 g=dir(yp,1.);vec3 c=lit(texture(d,g).rgb,texture(e,g).rgb);if(x<1.){vec3 h=dir(yp2,1.-.28*x);c=mix(lit(texture(D,h).rgb,texture(E,h).rgb),c,smoothstep(0.,1.,x));}o=vec4(c,1);}`
const FACE={e:0,w:1,u:2,d:3,n:4,s:5}
export function makePano(gl,dirty){
  const pr=program(gl,V,F),va=gl.createVertexArray(),b=gl.createBuffer();gl.bindVertexArray(va);gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);gl.enableVertexAttribArray(pr.a('a'));gl.vertexAttribPointer(pr.a('a'),2,gl.FLOAT,false,0,0);gl.bindVertexArray(null)
  const cubes=new Map
  const par=()=>{for(const[k,v]of[[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]])gl.texParameteri(gl.TEXTURE_CUBE_MAP,k,v)}
  function fill(im){const t=gl.createTexture();gl.bindTexture(gl.TEXTURE_CUBE_MAP,t);for(const f in FACE)gl.texImage2D(gl.TEXTURE_CUBE_MAP_POSITIVE_X+FACE[f],0,gl.RGBA8,gl.RGBA,gl.UNSIGNED_BYTE,im[f]);par();return t}
  function open(key){let c=cubes.get(key);if(c){c.used=performance.now();return c}
    c={used:performance.now(),t:null};cubes.set(key,c)
    c.low=image(`./v/p/${key}_low.webp`).then(im=>{const o={};'neswud'.split('').forEach((f,i)=>{const k=document.createElement('canvas');k.width=k.height=im.height;k.getContext('2d').drawImage(im,-i*im.height,0);o[f]=k});if(!c.t){c.t=fill(o);dirty()}})
    c.low.catch(()=>cubes.delete(key));return c}
  function sharp(key){const c=open(key);if(c.hi)return c.hi
    return c.hi=Promise.all('neswud'.split('').map(f=>image(`./v/p/${key}_${f}.webp`).then(i=>[f,i]))).then(l=>{const n=fill(Object.fromEntries(l));if(c.t)gl.deleteTexture(c.t);c.t=n;c.big=true;const big=[...cubes].filter(([,q])=>q.big).sort((a,b)=>a[1].used-b[1].used);while(big.length>(innerWidth<800?3:5)){const[k,q]=big.shift();if(q===c)break;gl.deleteTexture(q.t);cubes.delete(k)}dirty()}).catch(()=>{c.hi=null})}
  const tex=(s,l)=>{const c=open(`${s}_${l}`);return c.t}
  return{open,sharp,
    draw(s,yaw,pitch,tx,ty,m,from,x){const l=q=>{const a=m<1&&tex(q,'day'),b=m>0&&tex(q,'dusk');return[a||b,b||a]};const[a,b]=l(s);if(!a)return false;let p=[a,b];if(from&&x<1){const q=l(from.s);if(q[0])p=q;else x=1}
      pr.use();gl.bindVertexArray(va);gl.disable(gl.DEPTH_TEST);gl.disable(gl.BLEND);[a,b,...p].forEach((t,i)=>{gl.activeTexture(gl.TEXTURE0+i);gl.bindTexture(gl.TEXTURE_CUBE_MAP,t);gl.uniform1i(pr.u('deDE'[i]),i)});gl.activeTexture(gl.TEXTURE0)
      gl.uniform1f(pr.u('m'),m);gl.uniform1f(pr.u('x'),from?x:1);gl.uniform2f(pr.u('yp'),yaw,pitch);gl.uniform2f(pr.u('yp2'),from?from.yaw:yaw,from?from.pitch:pitch);gl.uniform2f(pr.u('t'),tx,ty);gl.drawArrays(gl.TRIANGLES,0,3);return true}}
}
