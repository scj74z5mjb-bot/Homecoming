// F · prueba 1b: ¿el arreglo propuesto aguanta el corte? En el mismo origen se escribe lo mismo en localStorage y en IndexedDB
// (durability 'strict' y 'relaxed'), se espera a que IndexedDB diga «completo» y se mata el navegador (SIGKILL a su PID propio)
// a los 0 ms. Se reabre el perfil y se mira qué sobrevivió. 10 vueltas.
const L = require('./f-lib.cjs');
(async () => {
  const srv = await L.server(); const dir = L.SCR + '/perfil-idb'; const res = [];
  for (let i = 0; i < 10; i++) {
    L.limpiaDir(dir); let o = await L.abrir(dir); let pg = o.ctx.pages()[0] || await o.ctx.newPage(); await pg.goto(srv.url + 'no-existe');
    // una escritura vieja, ya en disco (cierre normal)
    await pg.evaluate(() => localStorage.setItem('k', 'viejo')); await o.ctx.close(); o = await L.abrir(dir); pg = o.ctx.pages()[0] || await o.ctx.newPage(); await pg.goto(srv.url + 'no-existe');
    const ms = await pg.evaluate(async v => { const t0 = performance.now(); localStorage.setItem('k', v);
      const db = await new Promise((res, rej) => { const q = indexedDB.open('hc', 1); q.onupgradeneeded = () => q.result.createObjectStore('s'); q.onsuccess = () => res(q.result); q.onerror = rej; });
      for (const d of ['strict', 'relaxed']) await new Promise((res, rej) => { const tx = db.transaction('s', 'readwrite', { durability: d }); tx.objectStore('s').put(v, d); tx.oncomplete = res; tx.onerror = rej; });
      return Math.round(performance.now() - t0); }, 'nuevo-' + i);
    const cerrado = new Promise(r => o.ctx.once('close', r)); process.kill(o.pid, 'SIGKILL'); await Promise.race([cerrado, new Promise(r => setTimeout(r, 5000))]);
    o = await L.abrir(dir); pg = o.ctx.pages()[0] || await o.ctx.newPage(); await pg.goto(srv.url + 'no-existe');
    const r = await pg.evaluate(async () => { const ls = localStorage.getItem('k');
      const db = await new Promise((res, rej) => { const q = indexedDB.open('hc', 1); q.onupgradeneeded = () => q.result.createObjectStore('s'); q.onsuccess = () => res(q.result); q.onerror = rej; });
      const g = k => new Promise(res => { const q = db.transaction('s').objectStore('s').get(k); q.onsuccess = () => res(q.result); q.onerror = () => res('ERR'); });
      return { localStorage: ls, idbStrict: await g('strict'), idbRelaxed: await g('relaxed') }; });
    await o.ctx.close(); r.msEscritura = ms; res.push(r); console.log(i, JSON.stringify(r));
  }
  const n = k => res.filter(r => String(r[k]).startsWith('nuevo')).length;
  console.log('sobrevivió el dato nuevo, de 10: localStorage', n('localStorage'), '· IndexedDB strict', n('idbStrict'), '· IndexedDB relaxed', n('idbRelaxed'));
  await srv.close();
})().catch(e => { console.error('FALLA', e); process.exit(1); });
