GEN = r"""([seed,k])=>{let s=(seed*7919+k*104729)>>>0;const rnd=()=>{s=(Math.imul(s,1664525)+1013904223)>>>0;return s/4294967296;},pick=a=>a[Math.floor(rnd()*a.length)],ri=(a,b)=>a+Math.floor(rnd()*(b-a+1));
 const ym=localISO().slice(0,7),n=ri(1,4),ds=[];
 for(let j=0;j<n;j++){const ty=pick(['card','card','loan','cuotas']);let bal=pick([ri(1,60),ri(60,400),ri(400,2000)])*1000+pick([0,0,0,ri(1,99)/100,ri(1,999)]);
   if(rnd()<.08)bal=pick([0.4,0.75,1.2,3.5]);const apr=ty==='cuotas'?0:pick([0,12,24,36,52]);const min=ty==='cuotas'?Math.max(1000,Math.round(bal/ri(2,10))):Math.max(2000,Math.round(bal*.05));
   ds.push({id:'d'+j,onb:false,name:'Deuda '+j,type:ty,balance:bal,apr,min,due:ri(1,28),ins:ty==='loan'&&rnd()<.2?ri(1,9)*1000:0});}
 const pays=[];ds.forEach((d,j)=>{if(rnd()<.3){const tot=Math.min(d.min,Math.floor(d.balance));if(tot>0){pays.push({id:'r'+j,debt:d.id,date:ym+'-02',total:tot,interest:0,ins:0});d.balance=Math.round((d.balance-tot)*100)/100;}}});
 const mins=ds.reduce((a,d)=>a+d.min+d.ins,0);return {debts:ds,payments:pays,budget:mins+pick([0,5000,30000,150000]),method:pick(['snowball','avalanche'])};}"""
