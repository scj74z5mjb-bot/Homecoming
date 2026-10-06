import * as s from '../S1/sellado.mjs';
const te=new TextEncoder(), td=new TextDecoder();
const a=await s.generarPar(1), b=await s.generarPar(1);
const aad=te.encode('hc-buzon-v1|abc|1');
const sobre=await s.sellar(1,a.pub,te.encode('Monto: CRC 22,000.00'),aad);
const r=[];
try{ r.push(['llave buena', td.decode(await s.abrir(a.priv,a.pub,sobre,aad))]); }catch(e){ r.push(['llave buena','FALLA '+e.name]); }
try{ await s.abrir(b.priv,b.pub,sobre,aad); r.push(['llave ajena','ABRIÓ (mal)']); }catch(e){ r.push(['llave ajena','no abre: '+e.name]); }
try{ await s.abrir(a.priv,a.pub,sobre,te.encode('hc-buzon-v1|otro|1')); r.push(['otro buzón','ABRIÓ (mal)']); }catch(e){ r.push(['otro buzón','no abre: '+e.name]); }
console.log(JSON.stringify(r));
