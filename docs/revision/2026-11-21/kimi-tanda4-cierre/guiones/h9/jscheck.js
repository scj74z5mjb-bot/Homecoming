const fs=require('fs');const V=JSON.parse(fs.readFileSync(process.argv[2]));
function fromHex(h){ if(h==='0x0.0p+0')return 0;
  const m=h.match(/^(-?)0x([01])\.([0-9a-f]+)p([+-]\d+)$/); if(!m) throw h;
  const mant=parseInt(m[2],16)+parseInt(m[3],16)/Math.pow(16,m[3].length); return (m[1]?-1:1)*mant*Math.pow(2,+m[4]);}
let bad=0,n=0;
for(const o of V){const a=fromHex(o.a);n++;
  const r=(Math.round(a)||0); const s=r.toLocaleString('en-US');
  const want=BigInt(o.r).toString().replace(/\B(?=(\d{3})+(?!\d))/g,',');
  if(r!==o.r||s!==want){bad++; if(bad<10)console.log('MAL',o.a,a,r,o.r,s,want);}
}
console.log(`Math.round y toLocaleString('en-US') iguales a Python: ${n-bad} de ${n}`);
