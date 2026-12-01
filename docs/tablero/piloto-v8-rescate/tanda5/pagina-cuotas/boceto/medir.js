// Medidas del camino con compras a cuotas (ejemplo «Compras a cuotas» de la app): nada fuera de pantalla, toques de 44, consola. Variantes: camino y sub; anchos 320, 360, 390, 440; día y noche.
const D = '/mnt/project-files/diseno/v8-piloto/tanda5/reacomodo-deudas';
const { chromium } = require('playwright'); const L = require(D + '/lib'); const E = require(D + '/estados'); const fs = require('fs');
(async () => { await L.servir(); const br = await chromium.launch(); let mal = 0, n = 0;
 for (const v of ['camino', 'sub']) for (const w of [320, 360, 390, 440]) for (const th of ['light', 'dark']) {
  const [ctx, pg] = await L.nuevo(br, w, 900); await E.capa(pg);
  await pg.addStyleTag({ content: fs.readFileSync(__dirname + '/sub.css', 'utf8') }); await pg.addScriptTag({ content: fs.readFileSync(__dirname + '/sub.js', 'utf8') });
  await pg.evaluate(([th, v]) => { loadDemo('cuotas'); S.theme = th; S.toured = true; S.tips = { today: true, debts: true, savings: true, progress: true }; S.swHint = true; save(true); applyTheme(); tab = 'today'; render(); const H = document.documentElement; H.dataset.reacOrden = 'lista'; H.dataset.reacPlegar = '1'; if (v === 'sub') H.dataset.reacCuo = 'sub'; }, [th, v]);
  if (process.env.SABOTAJE === '1') await pg.addStyleTag({ content: '#view .rc-ruta .cuo-blk{margin-right:-60px!important}' });
  if (process.env.SABOTAJE === '2') await pg.addStyleTag({ content: '#view .rc-ruta .cuo-blk .door{min-height:0!important;height:30px!important;padding:0!important}' });
  await E.deudas(pg, 'camino'); await pg.waitForTimeout(600);
  const r = await pg.evaluate(() => { const W = innerWidth; const out = { fuera: [], toques: [], sub: document.querySelectorAll('#view .rc-sub .wz-row').length, cuo: !!document.querySelector('#view .rc-ruta .cuo-blk'), scroll: document.documentElement.scrollWidth - W };
   document.querySelectorAll('#view .rc-ruta *, #view .rc-acciones *').forEach(e => { if (e.closest('.rc-fuera')) return; const b = e.getBoundingClientRect(); if (!b.width || !b.height) return; if (b.right > W + .5 || b.left < -.5) out.fuera.push(e.className + ' ' + Math.round(b.left) + '-' + Math.round(b.right)); });
   document.querySelectorAll('#view .rc-ruta button, #view .rc-acciones button').forEach(e => { if (e.closest('.rc-fuera')) return; const b = e.getBoundingClientRect(); if (b.width && b.height < 44) out.toques.push((e.innerText || '').slice(0, 20) + ' ' + Math.round(b.height)); });
   return out; });
  n++; const ok = !r.fuera.length && !r.toques.length && r.scroll <= 0 && !pg._err.length && r.cuo && (v === 'sub' ? r.sub === 4 : r.sub === 0);
  if (!ok || process.env.FALLA) { if (!ok) mal++; console.log(v, w, th, JSON.stringify(r), pg._err); }
  await ctx.close(); }
 console.log('casos', n, 'con falla', mal); await br.close(); L.cerrar(); process.exit(mal ? 1 : 0); })();
