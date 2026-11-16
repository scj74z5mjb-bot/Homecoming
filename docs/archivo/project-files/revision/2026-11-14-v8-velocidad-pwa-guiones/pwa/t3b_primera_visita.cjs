// P: (a) bienvenida sin red después de instalar; (b) primera visita que se corta antes de que el SW termine; (c) un archivo de CORE que falta (404) tumba toda la instalación.
const C = require('./comun.cjs');
const rotas = (p) => p.evaluate(() => [...document.images].filter(i => i.complete && i.naturalWidth === 0 && !i.src.startsWith('data:')).map(i => i.src.replace(location.origin, '')));
(async () => {
  const b = await C.lanzar(); const R = {};
  // (a)
  { await C.publicar('A'); const ctx = await C.contexto(b); const p = await ctx.newPage();
    await p.goto(C.BASE, { waitUntil: 'load' }); await C.esperarSW(p); await C.dormir(1000);
    await C.ctl('down=1'); await p.reload({ waitUntil: 'load' }); await C.dormir(2500);
    R.a_bienvenida_sin_red = { marca: await C.marca(p), onb: await p.evaluate(() => document.body.classList.contains('onb-mode')), imagenes_rotas: await rotas(p), total_imgs: await p.evaluate(() => document.images.length) };
    await C.ctl('down=0'); await ctx.close(); }
  // (b) 3 corridas
  R.b = [];
  for (let i = 0; i < 3; i++) {
    await C.publicar('A'); await C.ctl('delay=1500'); const ctx = await C.contexto(b); const p = await ctx.newPage();
    await p.goto(C.BASE, { waitUntil: 'domcontentloaded', timeout: 60000 });
    // la persona ve la bienvenida y se queda sin señal enseguida
    const estado0 = await p.evaluate(async () => { const r = await navigator.serviceWorker.getRegistration(); return r ? { installing: !!r.installing, waiting: !!r.waiting, active: !!r.active } : 'sin registro'; });
    await C.ctl('down=1'); await C.ctl('delay=0');
    await C.dormir(4000);
    const estado1 = await p.evaluate(async () => { const r = await navigator.serviceWorker.getRegistration(); return r ? { installing: !!r.installing, waiting: !!r.waiting, active: !!r.active, ctrl: !!navigator.serviceWorker.controller } : 'sin registro'; });
    const rec = await p.reload({ waitUntil: 'load', timeout: 15000 }).then(x => ({ ok: true, status: x && x.status() })).catch(e => ({ error: String(e).slice(0, 100) }));
    const titulo = await p.title().catch(() => null); const url = p.url();
    await C.ctl('down=0');
    // vuelve la señal: ¿se instala sola en la próxima apertura?
    await C.dormir(500); for (let k = 0; k < 3; k++) { try { await p.goto(C.BASE, { waitUntil: 'load', timeout: 60000 }); break; } catch (e) { await C.dormir(1000); } } const sw2 = await C.esperarSW(p, 20000).catch(e => String(e));
    R.b.push({ i, estado_al_cortar: estado0, estado_4s_despues: estado1, recarga_sin_red: rec, titulo, url, al_volver_la_senal: sw2, caches: await C.cachesInfo(p) });
    await ctx.close();
  }
  // (c)
  { await C.publicar('F'); const ctx = await C.contexto(b); const p = await ctx.newPage(); const err = []; C.vigilar(p, 'c', err);
    await p.goto(C.BASE, { waitUntil: 'load' }); await C.dormir(4000);
    const est = await p.evaluate(async () => { const r = await navigator.serviceWorker.getRegistration(); return { reg: !!r, active: !!(r && r.active), installing: !!(r && r.installing), ctrl: !!navigator.serviceWorker.controller, caches: await caches.keys() }; });
    await C.ctl('down=1'); const rec = await p.reload({ waitUntil: 'load', timeout: 15000 }).then(x => 'cargó ' + (x && x.status())).catch(e => 'no cargó: ' + String(e).slice(0, 80));
    R.c_falta_encuesta = { sw: est, recarga_sin_red: rec, consola: err.slice(0, 5) };
    await C.ctl('down=0'); await ctx.close(); await C.publicar('A'); }
  console.log(JSON.stringify(R, null, 1)); await b.close();
})();
