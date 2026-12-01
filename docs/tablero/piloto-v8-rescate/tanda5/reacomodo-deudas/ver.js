// prueba rápida: node ver.js <estado> <ancho> <tema> <reac|v8> [salida.png]
const { chromium } = require('playwright'); const L = require('./lib'); const E = require('./estados');
(async () => { await L.servir(); const br = await chromium.launch();
 const [st, w, th, r, out] = [process.argv[2] || 'base', +(process.argv[3] || 440), process.argv[4] || 'light', process.argv[5] || 'camino', process.argv[6]];
 const [ctx, pg] = await L.nuevo(br, w, 900); await E.capa(pg);
 if (st === 'vacio') await E.vacio(pg, th); else await E.poner(pg, st, th);
 await E.deudas(pg, r === 'v8' ? null : r); await pg.waitForTimeout(700);
 const h = await pg.evaluate(() => document.documentElement.scrollHeight); await pg.setViewportSize({ width: w, height: h }); await pg.waitForTimeout(400);
 await pg.screenshot({ path: out || `tmp-${st}-${w}-${th}-${r}.png` }); console.log('alto', h, 'err', pg._err);
 await br.close(); L.cerrar(); })();
