// Una captura de Progreso. Uso: PROP=camino-recorrido W=440 TH=light ST=base [RESTO=otras] [CUAL=a114] [SAL=/ruta.png] node ver.js
// Sin PROP: la v8 de hoy. Imprime el texto visible y los errores de consola.
const { chromium } = require('playwright'); const path = require('path'); const h = require('./h');
(async () => { await h.servir(); const br = await chromium.launch(); const th = process.env.TH || 'light', w = +(process.env.W || 440), prop = process.env.PROP || '', st = process.env.ST || 'base', cual = process.env.CUAL || 'v8';
  const alto = w <= 320 ? 568 : w <= 390 ? 844 : 956;
  const [ctx, pg] = await h.nuevo(br, w, alto, cual); await h.estado(pg, st, th); await h.capa(pg, cual === 'v8' ? prop : '', process.env.RESTO ? { reacResto: process.env.RESTO } : null);
  await pg.evaluate(() => { tab = 'debts'; render(); tab = 'progress'; render(); scrollTo(0, 0); }); await pg.waitForTimeout(900);
  if (process.env.CLIC) { await pg.click(process.env.CLIC); await pg.waitForTimeout(700); }
  const H = await pg.evaluate(() => document.documentElement.scrollHeight); await pg.setViewportSize({ width: w, height: Math.max(alto, H) }); await pg.waitForTimeout(300);
  const sal = process.env.SAL || path.join(h.S0, 'reac-progreso', `ver-${prop || cual}-${st}-${w}-${th === 'light' ? 'dia' : 'noche'}.png`);
  await pg.screenshot({ path: sal, animations: 'disabled' });
  console.log(sal, 'alto', H); console.log(await pg.evaluate(() => document.querySelector('#view .cr-hoja, #view').innerText.replace(/\n+/g, ' | ').slice(0, 1500)));
  console.log('errores', pg._err.length, JSON.stringify(pg._err.slice(0, 3))); await br.close(); h.cerrar(); process.exit(0); })();
