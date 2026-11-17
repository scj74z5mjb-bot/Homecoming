// spec 6v8.29 (fila 39) · arnés copiado de la maqueta de Diseño (semana-16nov/recorrido/maqueta/hm.js): la app de esta rama (o APP=), abierta como archivo,
// reloj fijo, datos de pruebas/galeria-v8/datos/.
const fs = require('fs'), path = require('path');
const RAIZ = path.resolve(__dirname, '../../..'), APP = process.env.APP || RAIZ + '/app/index.html', DATOS = RAIZ + '/pruebas/galeria-v8/datos/';
const KEY = 'homecoming.v7.proto', RELOJ = '2026-11-11T10:00:00-06:00';
async function abrir(br, o) {
  o = Object.assign({ estado: 'base', tema: 'dark', w: 440, h: 956, escala: 2, reduce: false }, o || {});
  const datos = o.estado === 'vacio' ? null : JSON.parse(fs.readFileSync(DATOS + o.estado + '.json', 'utf8')).S;
  if (datos && o.cambia) o.cambia(datos);
  const ctx = await br.newContext({ viewport: { width: o.w, height: o.h }, deviceScaleFactor: o.escala, locale: 'es-CR', timezoneId: 'America/Costa_Rica', serviceWorkers: 'block', reducedMotion: o.reduce ? 'reduce' : 'no-preference' });
  await ctx.addInitScript(({ key, val }) => { if (sessionStorage.getItem('__g')) return; sessionStorage.setItem('__g', '1'); try { localStorage.clear(); if (val !== null) localStorage.setItem(key, val); } catch (e) {} }, { key: KEY, val: datos ? JSON.stringify(datos) : null });
  const pg = await ctx.newPage(); pg._err = [];
  pg.on('console', m => { if (m.type() === 'error') pg._err.push(m.text().slice(0, 300)); }); pg.on('pageerror', e => pg._err.push(String(e).slice(0, 300)));
  await pg.clock.setFixedTime(new Date(RELOJ));
  await pg.goto('file://' + APP); await pg.waitForTimeout(1500);
  await pg.addStyleTag({ content: '#toast{display:none!important}' });
  await pg.evaluate(th => { try { S.theme = th; applyTheme(); render(); } catch (e) {} }, o.tema);
  await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(400);
  return [ctx, pg];
}
async function pestana(pg, tb) { await pg.evaluate(tb => { const n = document.querySelector('nav [data-action=tab][data-tab=' + tb + ']'); if (n) n.click(); else { tab = tb; render(); } scrollTo(0, 0); }, tb); await pg.waitForTimeout(700); }
module.exports = { abrir, pestana, APP, RAIZ, DATOS };
