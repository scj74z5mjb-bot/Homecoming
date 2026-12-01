// Hilo de diseño, 13 nov: los grupos que se abren, con clics reales a 440 de día. Parte de «todo cerrado».
// 1) tocar «La app» la abre y no abre las demás; 2) abrir Tema y volver con «Atrás»: «La app» sigue abierta; 3) Tema → Oscuro y volver: sigue abierta;
// 4) tocar «La app» otra vez la cierra. Sale con 1 si algo no se cumple. PLEG_JS=<otro plegable.js> para verla fallar con la versión que no recordaba. Uso: HC_PUERTO=8127 SALIDA=<carpeta> bash ./con-servidor-p.sh node tanda2/ajustes/plegable-toque.js
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'); const C = require('./comun');
(async () => { const br = await chromium.launch(); const [ctx, pg] = await C.abrir(br, 440, 956, 'light', 'agrupado', 'normal'); const mal = [], log = [];
  await pg.addStyleTag({ content: fs.readFileSync(path.join(__dirname, 'plegable.css'), 'utf8') });
  await pg.evaluate(() => { window.AJ_ABIERTOS = []; });
  await pg.addScriptTag({ content: fs.readFileSync(process.env.PLEG_JS || path.join(__dirname, 'plegable.js'), 'utf8') }); await pg.waitForTimeout(500);
  const est = () => pg.evaluate(() => ({ cab: [...document.querySelectorAll('#view .aj-cab')].map(b => b.getAttribute('aria-expanded') === 'true' ? 1 : 0).join(''), hoja: !!document.querySelector('#sheet.open'), tema: document.documentElement.classList.contains('light') ? 'día' : 'noche' }));
  const paso = async (n, f, ok) => { await f(); await pg.waitForTimeout(1500); const s = await est(); const r = ok(s); log.push(`${n}: ${JSON.stringify(s)} → ${r ? 'sí' : 'NO'}`); if (!r) mal.push(n); };
  const app = () => pg.click('#view .aj-grupo[data-g=app] .aj-cab');
  await paso('entra todo cerrado', async () => {}, s => s.cab === '0000');
  await paso('tocar «La app»', app, s => s.cab === '0100');
  if (process.env.SALIDA) await pg.screenshot({ path: path.join(process.env.SALIDA, 'plegable-toque-app-440-dia.png') });
  await paso('Tema y Atrás sin cambiar', async () => { await pg.click('#view [data-action=set-f][data-k=theme]'); await pg.waitForTimeout(1200); await pg.click('#sheet.open [data-action=set-back]'); }, s => s.cab === '0100' && !s.hoja);
  await paso('Tema → Oscuro y Atrás', async () => { await pg.click('#view [data-action=set-f][data-k=theme]'); await pg.waitForTimeout(1200); await pg.click('#sheet.open [data-action=theme-set][data-t=dark]'); await pg.waitForTimeout(800); const b = await pg.$('#sheet.open [data-action=set-back]'); if (b) await b.click(); }, s => s.cab === '0100' && s.tema === 'noche' && !s.hoja);
  await paso('tocar «La app» otra vez', app, s => s.cab === '0000');
  log.push('errores de consola: ' + JSON.stringify(pg._err)); if (pg._err.length) mal.push('errores');
  console.log(log.join('\n')); await ctx.close(); await br.close(); if (mal.length) { console.log('FALLA: ' + mal.join(', ')); process.exit(1); } console.log('PASA');
})();
