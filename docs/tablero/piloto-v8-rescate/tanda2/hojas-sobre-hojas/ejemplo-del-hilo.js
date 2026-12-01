const { chromium } = require('playwright'); const fs=require('fs'),path=require('path'); const D='/mnt/project-files/diseno/v8-piloto'; const L=require(D+'/lib'); const p=x=>path.join(D,x); const O=__dirname;
const CSS=['vidrio.css','vidrio-espacios.css','vidrio-ayuda.css','vidrio-hojas.css','vidrio-hoja-fondo.css','vidrio-encabezado-390.css','vidrio-anillo.css','vidrio-anillo-centro.css','vidrio-fila-resaltada.css','vidrio-titulo-gasto.css','vidrio-gasto-estados.css','vidrio-titulo-hojas.css'];
async function abrir(br,w,h,th,pant){const [ctx,pg]=await L.nuevo(br,w,h); await L.estado(pg,'base',th);
 await pg.evaluate(()=>{const r=document.documentElement.dataset;r.fondo='brillo-de-noche-tambien-de-dia';r.anillo='colores-de-noche';r.encabezado='titulo-grande-bajo-la-barra';r.encabezadoEn='todas';});
 await L.maqueta(pg,{css:p('corredor.css'),js:p('corredor.js'),extra:CSS.map(p)}); for(const j of['hojas-detalle.js','ayuda.js','anillo-centro.js'])await pg.addScriptTag({content:fs.readFileSync(p(j),'utf8')});
 if(pant) await pg.evaluate(a=>{a.forEach(x=>PANT.push(x));},pant);
 await pg.waitForTimeout(1200); await pg.click('nav [data-action=tab][data-tab=savings]'); await pg.waitForTimeout(1500); await pg.click('#view [data-action=yr-list]'); await pg.waitForTimeout(1500);
 await pg.click('#sheet [data-action=yearly-view][data-id=y1]'); await pg.waitForTimeout(2000); return [ctx,pg];}
(async()=>{const br=await chromium.launch();
 for(const [n,pant] of [['hoja',null],['pantalla',['yv','yvw','yva']]]){ const [ctx,pg]=await abrir(br,440,956,'light',pant);
  await pg.screenshot({path:path.join(O,`marchamo-${n}.png`)}); console.log(n, await pg.evaluate(()=>({clase:document.querySelector('#sheet').className, nombres:[...new Set(SH.map(x=>x.k))], cur:SHCUR&&SHCUR.k, err:0})), pg._err.length);
  await pg.click('#sheet [data-action=yearly][data-id=y1]'); await pg.waitForTimeout(1600); await pg.screenshot({path:path.join(O,`cambiar-${n}.png`)}); console.log(' cambiar', await pg.evaluate(()=>({clase:document.querySelector('#sheet').className,cur:SHCUR&&SHCUR.k})));
  await pg.click('#sheet [data-action=yearly-remove]',{timeout:4000}).catch(e=>console.log(' sin boton quitar',String(e).slice(0,80))); await pg.waitForTimeout(1200); await pg.screenshot({path:path.join(O,`quitar-${n}.png`)}); console.log(' confirm', await pg.evaluate(()=>{const c=document.querySelector('#confirm');const r=c.getBoundingClientRect();return c?c.className+' | '+c.innerText.replace(/\s+/g,' ').slice(0,160)+' | '+[r.top,r.height].map(Math.round):null}));
  await ctx.close(); }
 await br.close();})();
