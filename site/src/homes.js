// Forty homes, each named after the tree that would grow in its courtyard.
// The trees are real Nepali names. The homes, prices and who has taken them are invented.
export const FH=3.5,GH=6.6,NF=20,HX=14,HY=10,NX=6.6,NY=6,OUT=1.7,AX=HX-NX,AY=HY-NY
export const OFF=[[0,0],[2.6,-1.6],[-2.4,1.2],[1.8,1.8],[-1.2,-1.4]],BL=[0,0,0,0,0,1,1,1,1,2,2,2,2,3,3,3,3,4,4,4],TURN=[0,1,0,1,0]
const T=`Champa,magnolia|Parijat,night jasmine|Koiralo,orchid tree|Painyu,wild Himalayan cherry|Simal,red silk cotton|Palash,flame of the forest|Rajbriksha,golden shower|Siris,silk tree|Bakaino,Persian lilac|Ashok,ashoka|Kapur,camphor|Tejpat,cinnamon leaf|Lapsi,hog plum|Amala,Indian gooseberry|Kafal,bayberry|Jamun,black plum|Katus,chestnut|Chilaune,needlewood|Tooni,red cedar|Utis,alder|Rudraksha,bead tree|Neem,neem|Kadam,burflower|Bel,wood apple|Bar,banyan|Pipal,sacred fig|Dumri,cluster fig|Khanyu,fodder fig|Aru,peach|Naspati,pear|Anar,pomegranate|Amba,guava|Kagati,lime|Suntala,mandarin|Bhogate,pomelo|Haluwabed,persimmon|Nibuwa,citron|Aalubakhada,plum|Okhar,walnut|Laliguras,rhododendron`.split('|').map(s=>s.split(','))
//  b buy, r rent, 2 either, x taken: floor 1 east, floor 1 west, floor 2 east ...
const S='xrbx2xrbxxrbx2xrbrxbrx2xbr2xxbr2xb2rbx2b'
const DIR=['north','north-east','east','south-east','south','south-west','west','north-west']
export const compass=a=>DIR[Math.round((((a%360)+360)%360)/45)%8]
export const homes=T.map(([name,tree],i)=>{
  const f=i>>1,side=i%2?-1:1,odd=f%2,turn=TURN[BL[f]],k=S[i]
  // compass bearing of the home's own +x and of its courtyard corner
  const live=(side>0?90:270)-90*turn,ys=(odd?1:-1)*side,bed=(ys>0?0:180)-90*turn,yard=live+(((bed-live+540)%360)-180)/2
  const buy=Math.round((3.15+f*.105+(compass(live)==='north'||compass(bed)==='north'?.35:0)+(side>0?.08:0))*20)/20
  return{i,name,tree,f,floor:f+1,side,odd,turn,live:compass(live),bed:compass(bed),yard:compass(yard),lake:[live,bed].some(d=>compass(d)==='north'),up:Math.round(GH+f*FH),
    status:k==='x'?'taken':k==='b'?'buy':k==='r'?'rent':'both',buy:buy*1e7,rent:Math.round(buy*1e7*.0043/5000)*5000}
})
export const forBuy=h=>h.status==='buy'||h.status==='both',forRent=h=>h.status==='rent'||h.status==='both'
export const crore=n=>`Rs ${(n/1e7).toFixed(2).replace(/0$/,'')} crore`
export const lakh=n=>n>=1e7?crore(n):`Rs ${(n/1e5).toFixed(2).replace(/\.?0+$/,'')} lakh`
export const price=h=>h.status==='taken'?'Taken':[forBuy(h)&&crore(h.buy),forRent(h)&&`${lakh(h.rent)} a month`].filter(Boolean).join(' or ')
export const word=h=>({buy:'To buy',rent:'To rent',both:'Buy or rent',taken:'Taken'})[h.status]
export const light={east:'Morning sun in the living room',west:'Evening sun in the living room',south:'Sun in the living room through the day',north:'Even light, no glare, the lake in front'}
/** paying rent for n years against buying: same assumptions shown on the page */
export function stay(h,n){let rent=0,r=h.rent*12;for(let y=0;y<n;y++){rent+=r;r*=1.05}
  const down=h.buy*.3,loan=h.buy-down,m=.1/12,k=240,emi=loan*m/(1-(1+m)**-k);let bal=loan,int=0;for(let q=0;q<n*12&&q<k;q++){const i=bal*m;int+=i;bal-=emi-i}
  return{rent,emi,interest:int,owned:h.buy-Math.max(0,bal),upkeep:h.buy*.006*n}}
/** a point of the plan, in the home's own metres, to the tower's metres on its floor */
export function toTower(h,x,y){if(!h.odd)y=-y;if(h.side<0){x=-x;y=-y}return h.turn?[-y,x]:[x,y]}
/** outline of one home with its courtyard, own metres (as the show home: courtyard to the north-east) */
export const OUTLINE=[[0,-HY-OUT],[AX,-HY-OUT],[AX,-AY],[HX+OUT,-AY],[HX+OUT,AY],[16.2,AY],[16.2,12.2],[AX,12.2],[AX,HY+OUT],[0,HY+OUT]]
