// Ajustes agrupado · ¿los grupos aguantan lo que hace la app? Con clics reales a 390 de día, en agrupado:
// 1) «Datos de ejemplo» → «‹ Atrás»: vuelve a Ajustes con los 4 grupos; 2) Tema → «Oscuro»: la app vuelve a pintar Ajustes y los grupos siguen;
// 3) Idioma → «English»: los grupos siguen (los 3 rótulos nuevos quedan en español: no hay inglés); 4) «‹ Atrás» de Ajustes vuelve a Hoy.
// Sale con 1 si algo no se cumple. Uso: HC_PUERTO=8127 bash ./con-servidor-p.sh node tanda2/ajustes/vuelta.js
const { chromium } = require('playwright'); const C = require('./comun');
(async () => { const br = await chromium.launch(); const [ctx, pg] = await C.abrir(br, 390, 844, 'light', 'agrupado'); const mal = [], log = [];
  const grupos = () => pg.evaluate(() => [...document.querySelectorAll('#view .aj-grupo .aj-rot')].map(h => h.textContent));
  const paso = async (n, f, ok) => { await f(); await pg.waitForTimeout(1500); const g = await grupos(); const s = await pg.evaluate(() => ({ hoja: !!document.querySelector('#sheet.open'), tema: document.documentElement.classList.contains('light') ? 'día' : 'noche', ajustes: document.body.classList.contains('set-mode'), llaves: !!document.querySelector('#view .set-scr>.card-art') && getComputedStyle(document.querySelector('#view .set-scr>.card-art')).display !== 'none' }));
    const r = ok(g, s); log.push(`${n}: grupos ${JSON.stringify(g)} ${JSON.stringify(s)} → ${r ? 'sí' : 'NO'}`); if (!r) mal.push(n); };
  await paso('abrir Ajustes', async () => {}, (g, s) => g.length === 4 && s.ajustes && !s.llaves);
  await paso('Datos de ejemplo y ‹ Atrás', async () => { await C.segunda(pg); await pg.click('#sheet.open #fullBar [data-action=full-back]'); }, (g, s) => g.length === 4 && !s.hoja && s.ajustes);
  await paso('Tema → Oscuro', async () => { await pg.click('#view [data-action=set-f][data-k=theme]'); await pg.waitForTimeout(1200); await pg.click('#sheet.open [data-action=theme-set][data-t=dark]'); await pg.waitForTimeout(800); await pg.click('#sheet.open [data-action=set-back]'); }, (g, s) => g.length === 4 && s.tema === 'noche' && !s.hoja);
  await paso('Idioma → English', async () => { await pg.click('#view [data-action=set-f][data-k=lang]'); await pg.waitForTimeout(1200); await pg.click('#sheet.open [data-action=lang][data-l=en]'); await pg.waitForTimeout(800); const b = await pg.$('#sheet.open [data-action=set-back]'); if (b) await b.click(); }, (g, s) => g.length === 4);
  log.push('textos en inglés: ' + JSON.stringify(await pg.evaluate(() => [...document.querySelectorAll('#view .aj-grupo')].map(g => g.innerText.replace(/\s+/g, ' ').slice(0, 90)))));
  await paso('‹ Atrás de Ajustes', async () => { await pg.click('#view [data-action=set-close]'); }, (g, s) => !s.ajustes && g.length === 0);
  log.push('errores de consola: ' + JSON.stringify(pg._err)); if (pg._err.length) mal.push('errores');
  console.log(log.join('\n')); await ctx.close(); await br.close(); if (mal.length) { console.log('FALLA: ' + mal.join(', ')); process.exit(1); } console.log('PASA');
})();
