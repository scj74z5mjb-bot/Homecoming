// ver.js · exploración: fotos rápidas de Ajustes en la v8 de hoy. Uso: node ver.js <estado> <ancho> <tema> [prop] [salida.png]
const { chromium } = require('playwright'); const h = require('./h');
(async () => { const [st = 'base', w = '440', th = 'light', prop = '', out = ''] = process.argv.slice(2);
  await h.servir(); const br = await chromium.launch();
  const [ctx, pg] = await h.nuevo(br, +w, +w === 320 ? 568 : 956, 'v8', { respaldo: st === 'respaldo' });
  await h.estado(pg, st, th); if (st === 'respaldo') console.log('activado', await h.activar(pg));
  await h.capa(pg, prop || null); await h.entrar(pg);
  if (process.env.ABRIR) await pg.evaluate(a => { window.AJ_ABIERTOS = a; document.querySelectorAll('#view .aj-cab').forEach(b => { if (b.getAttribute('aria-expanded') !== 'true') b.click(); }); }, ['num', 'app', 'datos', 'ayuda']);
  if (process.env.EVAL) console.log(JSON.stringify(await pg.evaluate(process.env.EVAL), null, 1));
  await pg.waitForTimeout(400);
  const fin = await pg.evaluate(() => document.documentElement.scrollHeight);
  if (out) { await pg.setViewportSize({ width: +w, height: Math.max(+w === 320 ? 568 : 956, fin) }); await pg.waitForTimeout(300); await pg.screenshot({ path: out }); }
  console.log('alto', fin, 'err', JSON.stringify(pg._err)); await br.close(); h.cerrar(); })();
