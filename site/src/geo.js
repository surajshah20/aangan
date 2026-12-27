import cams from './cams.json'
import ways from './fly.json'
import{homes,OUTLINE,toTower,OFF,BL,GH,FH}from './homes.js'
export const N=cams.length,sub=(a,b)=>a.map((v,i)=>v-b[i]),dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],unit=a=>{const l=Math.hypot(...a);return a.map(v=>v/l)}
export function look(p,t,tx,ty=tx*.625){const f=unit(sub(t,p)),r=unit(cross(f,[0,0,1])),u=cross(r,f);return{p,f,r,u,tx,ty,at:t}}
const mod=(a,n)=>((a%n)+n)%n
/** camera on the ring; a in frames, any real number */
export function ring(a){a=mod(a,N);const i=Math.floor(a),w=a-i,z=cams[i][2]*(1-w)+cams[(i+1)%N][2]*w,g=a/N*2*Math.PI;return look([1+152*Math.sin(g),152*Math.cos(g),z],[1,0,40.5],18/32)}
const A=196*Math.PI/180
export const doll=look([31*Math.sin(A),31*Math.cos(A)-0,36],[0,-.6,0],18/24.5)
// ---- the drone: from ring picture GATE in to the storey (key WH), up over it with the floors above lifted off, down to the open plan (key LAST)
export const GATE=33,WH=7,LAST=ways[0].length-1
const hermite=(a,b,c,d,w)=>b.map((_,i)=>{const p=b[i],q=c[i],m=(q-a[i])/2,n=(d[i]-p)/2,w2=w*w,w3=w2*w;return(2*w3-3*w2+1)*p+(w3-2*w2+w)*m+(3*w2-2*w3)*q+(w3-w2)*n})
/** the camera at u keys along the way to floor f, turned about the tower by "turn" ring frames */
export function route(f,u,turn=0){const K=ways[f],i=Math.min(LAST-1,Math.max(0,Math.floor(u))),w=u-i,v=w===0?K[i]:w===1?K[i+1]:hermite(K[i-1]||K[i].map((x,j)=>2*x-K[i+1][j]),K[i],K[i+1],K[i+2]||K[i+1],w);let p=v.slice(0,3),t=v.slice(3,6)
  if(turn){const a=-turn/N*2*Math.PI,c=Math.cos(a),s=Math.sin(a),q=([x,y,z])=>[1+(x-1)*c-y*s,(x-1)*s+y*c,z];p=q(p);t=q(t);p[2]+=ring(GATE+turn).p[2]-ring(GATE).p[2]}
  return look(p,t,v[6])}
/** to picture units: 0..1600, 0..1000 */
export function shot(c,q){const d=sub(q,c.p),z=dot(d,c.f);return[800+800*dot(d,c.r)/z/c.tx,500-500*dot(d,c.u)/z/c.ty,z]}
function hull(p){p=[...p].sort((a,b)=>a[0]-b[0]||a[1]-b[1]);const h=s=>{const o=[];for(const q of s){while(o.length>1&&(o.at(-1)[0]-o.at(-2)[0])*(q[1]-o.at(-2)[1])-(o.at(-1)[1]-o.at(-2)[1])*(q[0]-o.at(-2)[0])<=0)o.pop();o.push(q)}o.pop();return o};return[...h(p),...h(p.reverse())]}
export function band(h,c){const[ox,oy]=OFF[BL[h.f]],z=GH+h.f*FH,p=[];for(const[x,y]of OUTLINE){const[a,b]=toTower(h,x,y);for(const e of[-.3,3.1])p.push(shot(c,[ox+a,oy+b,z+e]))}return hull(p)}
export const inside=(p,x,y)=>{let r=false;for(let i=0,j=p.length-1;i<p.length;j=i++){const[a,b]=p[i],[c,d]=p[j];if(b>y!==d>y&&x<(c-a)*(y-b)/(d-b)+a)r=!r}return r}
/** which home is under the pointer: the nearest one to the camera wins */
export function pick(c,x,y){let best=null,bd=1e9;for(const h of homes){if(!inside(band(h,c),x,y))continue;const[ox,oy]=OFF[BL[h.f]],[a,b]=toTower(h,8,0),d=shot(c,[ox+a,oy+b,GH+h.f*FH+1.5])[2];if(d<bd){bd=d;best=h}}return best}
