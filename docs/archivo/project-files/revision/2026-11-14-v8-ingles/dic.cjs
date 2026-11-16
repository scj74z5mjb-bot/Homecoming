const fs=require('fs');const src=fs.readFileSync(process.argv[2],'utf8');
const I18N=new Function(src+';return I18N;')();
const ap=fs.readFileSync(process.argv[3],'utf8');
// v8 additions
for (const m of ap.matchAll(/Object\.assign\(\s*I18N\.(es|en)\s*,\s*(\{[\s\S]*?\})\s*\)/g)) Object.assign(I18N[m[1]], new Function('return '+m[2])());
const es=I18N.es,en=I18N.en;const ke=Object.keys(es),kn=Object.keys(en);
const out={nES:ke.length,nEN:kn.length,soloES:ke.filter(k=>!(k in en)),soloEN:kn.filter(k=>!(k in es)),marc:[],iguales:[],acentos:[],vacios:[],tipos:[]};
const ph=s=>typeof s==='string'?[...s.matchAll(/\{([a-zA-Z0-9_]+)\}/g)].map(x=>x[1]).sort().join(','):'';
for(const k of ke){ if(!(k in en))continue; const a=es[k],b=en[k];
  if(typeof a!==typeof b){out.tipos.push(k);continue}
  if(typeof a!=='string')continue;
  if(ph(a)!==ph(b))out.marc.push([k,a,b]);
  if(a===b&&/[a-zA-Z]{3}/.test(a.replace(/\{[^}]*\}|<[^>]*>/g,'')))out.iguales.push([k,a]);
  if(/[áéíóúñ¿¡ÁÉÍÓÚÑ]/.test(b.replace(/<[^>]*>/g,'')))out.acentos.push([k,b]);
  if(!b.trim()&&a.trim())out.vacios.push(k);
}
// palabras españolas en EN
const SW=/\b(de|del|las|los|el|que|tus|con|para|por|una|mes|meses|año|años|hoy|deuda|deudas|ahorro|pagar|cuota|cuotas|semana|quincena|gasto|gastos|plata|sueldo|ya|vos|tocá|anotá|pagá)\b/i;
out.palabras=kn.filter(k=>typeof en[k]==='string'&&SW.test(en[k].replace(/<[^>]*>|\{[^}]*\}/g,''))).map(k=>[k,en[k]]);
fs.writeFileSync(process.argv[4],JSON.stringify({out,es,en}));
console.log(JSON.stringify({nES:out.nES,nEN:out.nEN,soloES:out.soloES,soloEN:out.soloEN,marc:out.marc.length,iguales:out.iguales.length,acentos:out.acentos.length,palabras:out.palabras.length,tipos:out.tipos,vacios:out.vacios}));
