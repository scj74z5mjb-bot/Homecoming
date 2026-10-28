import {contrast, deltaE} from './v.mjs';
function toHex(L,C,h){const a=C*Math.cos(h*Math.PI/180),b=C*Math.sin(h*Math.PI/180);
 const l_=L+0.3963377774*a+0.2158037573*b,m_=L-0.1055613458*a-0.0638541728*b,s_=L-0.0894841775*a-1.2914855480*b;
 const l=l_**3,m=m_**3,s=s_**3;
 let r=4.0767416621*l-3.3077115913*m+0.2309699292*s,g=-1.2684380046*l+2.6097574011*m-0.3413193965*s,bb=-0.0041960863*l-0.7034186147*m+1.7076147010*s;
 const f=x=>x<=0.0031308?12.92*x:1.055*x**(1/2.4)-0.055; const v=[r,g,bb].map(f);
 if(v.some(x=>x<-0.001||x>1.001))return null; return '#'+v.map(x=>Math.round(Math.min(1,Math.max(0,x))*255).toString(16).padStart(2,'0')).join('').toUpperCase();}
const M={light:{S:'#F6F1E7',av:['#304DB5','#B3261E'],L:[0.48,0.52,0.56,0.60,0.63]},dark:{S:'#202532',av:['#B5C6FF','#E32C1E'],L:[0.56,0.60,0.63,0.66]}};
const ok=(x,m)=>x&&contrast(x,M[m].S)>=3&&M[m].av.every(a=>deltaE(x,a)>=15)&&Math.min(deltaE(x,M[m].av[0],'protan'),deltaE(x,M[m].av[0],'deutan'))>=8;
const C=[];
for(let h=0;h<360;h+=6){const lv=[],dv=[];for(const L of M.light.L)for(const c of [0.105,0.12,0.135,0.15,0.17]){const x=toHex(L,c,h);if(ok(x,'light'))lv.push(x);}
 for(const L of M.dark.L)for(const c of [0.105,0.12,0.135,0.15,0.17]){const x=toHex(L,c,h);if(ok(x,'dark'))dv.push(x);}
 const pick=a=>a.filter((_,i)=>i%Math.max(1,Math.floor(a.length/6))==0).slice(0,6);for(const a of pick(lv))for(const b of pick(dv))C.push({h,l:a,d:b});}
console.error('cands',C.length);
const sc=(set,k)=>{let mn=1e9,mnN=1e9;for(let i=0;i<5;i++)for(let j=i+1;j<5;j++){const a=set[i][k],b=set[j][k];mn=Math.min(mn,deltaE(a,b,'protan'),deltaE(a,b,'deutan'));mnN=Math.min(mnN,deltaE(a,b));}return [mn,mnN];};
let best=[];
for(let it=0;it<1500000;it++){const s=[];while(s.length<5){const c=C[Math.floor(Math.random()*C.length)];if(s.some(o=>Math.abs(((o.h-c.h+540)%360)-180)<30))continue;s.push(c);} 
 const [a,an]=sc(s,'l'),[b,bn]=sc(s,'d'); best.push({m:(Math.min(a,b)>=6.5?Math.min(an,bn):-99),a,b,an,bn,s}); if(best.length>3000){best.sort((x,y)=>y.m-x.m);best=best.slice(0,40);}}
best.sort((x,y)=>y.m-x.m);
for(const r of best.slice(0,6)){r.s.sort((x,y)=>x.h-y.h);console.log(r.m.toFixed(1),"cvdL",r.a.toFixed(1),"cvdD",r.b.toFixed(1),"nL",r.an.toFixed(1),"nD",r.bn.toFixed(1),'L:',r.s.map(c=>c.l).join(','),'D:',r.s.map(c=>c.d).join(','),'h:',r.s.map(c=>c.h).join(','));}
