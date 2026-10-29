import {contrast, deltaE, oklab} from './v.mjs';
// OKLCH -> hex
function toHex(L,C,h){const a=C*Math.cos(h*Math.PI/180),b=C*Math.sin(h*Math.PI/180);
 const l_=L+0.3963377774*a+0.2158037573*b,m_=L-0.1055613458*a-0.0638541728*b,s_=L-0.0894841775*a-1.2914855480*b;
 const l=l_**3,m=m_**3,s=s_**3;
 let r=4.0767416621*l-3.3077115913*m+0.2309699292*s,g=-1.2684380046*l+2.6097574011*m-0.3413193965*s,bb=-0.0041960863*l-0.7034186147*m+1.7076147010*s;
 const f=x=>x<=0.0031308?12.92*x:1.055*x**(1/2.4)-0.055; const v=[r,g,bb].map(f);
 if(v.some(x=>x<-0.001||x>1.001))return null; return '#'+v.map(x=>Math.round(Math.min(1,Math.max(0,x))*255).toString(16).padStart(2,'0')).join('').toUpperCase();}
const mode=process.argv[2]||'light';
const SURF=mode==='light'?'#F6F1E7':'#202532', AV=mode==='light'?['#304DB5','#B3261E','#F1B38C']:['#B5C6FF','#E32C1E','#F1B38C'];
const Ls=mode==='light'?[0.50,0.53,0.56,0.59,0.62]:[0.58,0.62,0.66];
const cands=[];
for(const L of Ls)for(let C=0.10;C<=0.17;C+=0.035)for(let h=0;h<360;h+=8){const x=toHex(L,C,h);if(!x)continue;
 if(contrast(x,SURF)<3)continue;
 const cvd=k=>deltaE(x,k); if(AV.some(a=>cvd(a)<15))continue;
 // keep away from blue cta hue in CVD too
 if(Math.min(deltaE(x,AV[0],'protan'),deltaE(x,AV[0],'deutan'))<8)continue;
 cands.push({x,L,C,h});}
console.error('cands',cands.length);
const score=(set)=>{let mn=1e9,mnN=1e9;for(let i=0;i<set.length;i++)for(let j=i+1;j<set.length;j++){const a=set[i].x,b=set[j].x;mn=Math.min(mn,deltaE(a,b,'protan'),deltaE(a,b,'deutan'));mnN=Math.min(mnN,deltaE(a,b));}return {mn,mnN};};
let best=[];
for(let it=0;it<200000;it++){const set=[];const used=new Set();while(set.length<5){const c=cands[Math.floor(Math.random()*cands.length)];if(used.has(c.x))continue;used.add(c.x);set.push(c);} const s=score(set); if(s.mnN<15)continue; best.push({s,set}); if(best.length>4000){best.sort((a,b)=>b.s.mn-a.s.mn);best=best.slice(0,50);}}
best.sort((a,b)=>b.s.mn-a.s.mn);
const seen=new Set();let k=0;
for(const b of best){const key=b.set.map(c=>c.x).sort().join();if(seen.has(key))continue;seen.add(key);console.log(b.s.mn.toFixed(1),b.s.mnN.toFixed(1),b.set.sort((a,c)=>a.h-c.h).map(c=>`${c.x}(h${c.h},L${c.L})`).join(' '));if(++k>=8)break;}
