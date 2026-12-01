// node cap.js <variante: v8|camino|sub> <ancho> <tema> <salida.png>   (ejemplo de la app «Compras a cuotas»)
const D = '/mnt/project-files/diseno/v8-piloto/tanda5/reacomodo-deudas';
const { chromium } = require('playwright'); const L = require(D + '/lib'); const E = require(D + '/estados'); const fs = require('fs');
(async () => { await L.servir(); const br = await chromium.launch();
 const [v, w, th, out] = [process.argv[2] || 'camino', +(process.argv[3] || 440), process.argv[4] || 'light', process.argv[5]];
 const [ctx, pg] = await L.nuevo(br, w, 900); await E.capa(pg);
 if (fs.existsSync(__dirname + '/sub.css')) await pg.addStyleTag({ content: fs.readFileSync(__dirname + '/sub.css', 'utf8') });
 if (fs.existsSync(__dirname + '/sub.js')) await pg.addScriptTag({ content: fs.readFileSync(__dirname + '/sub.js', 'utf8') });
 await pg.evaluate(th => { loadDemo('cuotas'); S.debts.forEach(d=>{ d.name=d.name.replace(' en Gollo','').replace(' Credix',''); }); S.theme = th; S.toured = true; S.tips = { today: true, debts: true, savings: true, progress: true }; S.swHint = true; save(true); applyTheme(); tab = 'today'; render(); }, th);
 await pg.waitForTimeout(300);
 if (v !== 'v8') await pg.evaluate(v => { const H = document.documentElement; H.dataset.reacOrden = 'lista'; H.dataset.reacPlegar = '1'; if (v === 'sub') H.dataset.reacCuo = 'sub'; }, v);
 await E.deudas(pg, v === 'v8' ? null : 'camino'); await pg.waitForTimeout(700);
 if (process.env.ABRIR) { await pg.evaluate(() => { const b = document.querySelector('#view .cuo-blk [data-action], #view .cuo-blk button, #view .cuo-blk summary'); if (b) b.click(); }); await pg.waitForTimeout(700); }
 const h = await pg.evaluate(() => document.documentElement.scrollHeight); await pg.setViewportSize({ width: w, height: h }); await pg.waitForTimeout(400);
 await pg.screenshot({ path: out });
 if (process.env.DOM) console.log(await pg.evaluate(() => { const c = document.querySelector('#view .cuo-blk'); const s = document.querySelector('#view #splitCard'); return (c ? c.outerHTML : 'sin cuo-blk') + '\n=====\n' + (s ? s.outerHTML : 'sin splitCard'); }));
 console.log('alto', h, 'err', pg._err);
 await br.close(); L.cerrar(); })();
