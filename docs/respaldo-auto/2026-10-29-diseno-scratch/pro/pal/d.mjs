import {contrast, deltaE, oklab} from './v.mjs';
function toHex(L,C,h){const a=C*Math.cos(h*Math.PI/180),b=C*Math.sin(h*Math.PI/180);
 const l_=L+0.3963377774*a+0.2158037573*b,m_=L-0.1055613458*a-0.0638541728*b,s_=L-0.0894841775*a-1.2914855480*b;
 const l=l_**3,m=m_**3,s=s_**3;
 let r=4.0767416621*l-3.3077115913*m+0.2309699292*s,g=-1.2684380046*l+2.6097574011*m-0.3413193965*s,bb=-0.0041960863*l-0.7034186147*m+1.7076147010*s;
 const f=x=>x<=0.0031308?12.92*x:1.055*x**(1/2.4)-0.055; const v=[r,g,bb].map(f);
 if(v.some(x=>x<-0.001||x>1.001))return null; return '#'+v.map(x=>Math.round(Math.min(1,Math.max(0,x))*255).toString(16).padStart(2,'0')).join('').toUpperCase();}
const sets=JSON.parse(process.argv[2]); // [[L,C,h],...] for light; dark derived
const light=sets.map(([L,C,h])=>toHex(L,C,h));
const dark=sets.map(([L,C,h])=>{for(const Ld of [0.62,0.64,0.66,0.60,0.58,0.67]){for(let c=C;c>=0.08;c-=0.01){const x=toHex(Ld,c,h);if(x&&contrast(x,'#202532')>=3.2)return x;}}return null;});
console.log(light.join(','));console.log(dark.join(','));
