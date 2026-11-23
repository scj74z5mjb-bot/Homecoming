// spec 6v8.49 puntos 2 b y 2 c, lado del teléfono (v8/js/73-respaldo-cliente.js), contra servidor/local.mjs (la lógica de la función de Netlify).
// 2 b: cada PUT lleva w (32 hex); una subida que entró pero cuya respuesta se perdió se manda otra vez con el mismo w, y un «Deshacer» hecho
//      después no se revierte solo (syn-02). 2 c: un GET con una versión más vieja que la última vista no se aplica (cri-04).
// Control: una vuelta normal sube el cambio y la copia del servidor dice lo mismo que el teléfono.
// Uso (desde pruebas/): NODE_PATH=$(npm root -g) node v8/resp49bc.cjs · MUTANTE=1 (window.__v8Resp49 = false) tiene que fallar · APP= otra index.html
const { chromium } = require('playwright');
const path = require('path'), { spawn } = require('child_process');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const CHROME = process.env.CHROME || '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome';
const PORT = 8795, API = 'http://127.0.0.1:' + PORT;
(async () => {
  const srv = spawn('node', [path.join(__dirname, '..', '..', 'servidor', 'local.mjs'), String(PORT)], { stdio: ['ignore', 'pipe', 'inherit'] });
  await new Promise(r => srv.stdout.once('data', r));
  const fallas = []; let n = 0; const ok = (c, m) => { n++; if (!c) fallas.push(m); };
  const br = await chromium.launch({ executablePath: CHROME });
  try {
    const ctx = await br.newContext({ serviceWorkers: 'block', locale: 'es-CR', timezoneId: 'America/Costa_Rica' });
    await ctx.addInitScript(`window.HC_RESPALDO=true;window.HC_API='${API}';${process.env.MUTANTE === '1' ? 'window.__v8Resp49=false;' : ''}`);
    const pg = await ctx.newPage(); const err = []; pg.on('pageerror', e => err.push(e.message));
    let cortar = false, viejo = null, cortarDel = 0; const puts = [];
    await pg.route(API + '/api/sync/v/**', async route => {
      const q = route.request();
      if (q.method() === 'PUT') { try { puts.push(JSON.parse(q.postData()).w); } catch (e) { puts.push(undefined); } }
      if (q.method() === 'DELETE' && cortarDel) { cortarDel--; return route.abort('failed'); }   // 2 f: el borrado no sale
      if (q.method() === 'PUT' && cortar) { cortar = false; await route.fetch(); return route.abort('failed'); }   // entra al servidor, la respuesta no llega
      if (q.method() === 'GET' && viejo) return route.fulfill({ status: 200, contentType: 'application/json', headers: { 'access-control-allow-origin': '*' }, body: JSON.stringify(viejo) });
      return route.continue();
    });
    await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof syncNow === 'function' && typeof S === 'object');
    const quieto = 'clearTimeout(syncT);';
    const servidor = () => pg.evaluate(async () => { const K = await syncKeys(SY.r), g = await fetch(API + '/v/' + K.vid, { headers: { authorization: 'Bearer ' + K.tok }, cache: 'no-store' }), d = await g.json(); return { ver: d.ver, plan: await unseal(K.key, d, K.vid), d }; });
    await pg.evaluate(async q => { S = sample(); S.onboarded = true; S.toured = true; S.salary = 500000; save(); SY = { r: b32(rnd(20)), ver: null, base: null }; syncSave(); await syncNow(); eval(q); }, quieto);
    const a = await pg.evaluate(() => ({ ver: SY.ver, pend: SY.pend || null }));
    ok(a.ver === 1 && !a.pend, 'activar: ver 1 sin subida pendiente (' + JSON.stringify(a) + ')');
    const v1 = (await servidor()).d;

    // control: un cambio sube y el servidor dice lo mismo
    await pg.evaluate(async q => { S.salary = 600000; save(); eval(q); await syncNow(); eval(q); }, quieto);
    let s = await servidor();
    ok(s.ver === 2 && s.plan.salary === 600000, 'control: el cambio llega al servidor (' + s.ver + ', ' + s.plan.salary + ')');
    ok(puts.length >= 2 && puts.every(w => /^[0-9a-f]{32}$/.test(w || '')) && new Set(puts).size === puts.length, '2 b: cada PUT lleva un w nuevo de 32 hex (' + JSON.stringify(puts) + ')');

    // 2 b: la subida entra pero la respuesta se pierde; después «Deshacer»
    const antes = puts.length;
    await pg.evaluate(async q => { S.salary = 111000; save(); eval(q); }, quieto);
    cortar = true; await pg.evaluate(async q => { await syncNow(); eval(q); }, quieto);
    s = await servidor();
    ok(s.ver === 3 && s.plan.salary === 111000, '2 b: la subida cortada sí entró al servidor (' + s.ver + ')');
    const p = await pg.evaluate(() => SY.pend ? { base: SY.pend.base, w: SY.pend.w } : null);
    ok(!!p && p.base === 2 && p.w === puts[antes], '2 b: el teléfono guarda la subida pendiente con su w (' + JSON.stringify(p) + ')');
    await pg.evaluate(async q => { S.salary = 600000; save(); eval(q); await syncNow(); eval(q); }, quieto);   // «Deshacer» y la vuelta siguiente
    ok(puts[antes + 1] === puts[antes], '2 b: la vuelta siguiente repite la subida con el mismo w (' + JSON.stringify(puts.slice(antes)) + ')');
    const t1 = await pg.evaluate(() => ({ sal: S.salary, pend: SY.pend || null }));
    s = await servidor();
    ok(t1.sal === 600000, '2 b: el «Deshacer» se queda en el teléfono (salario ' + t1.sal + ', tiene que ser 600000)');
    ok(s.plan.salary === 600000, '2 b: el servidor termina con el «Deshacer» (salario ' + s.plan.salary + ')');
    ok(!t1.pend, '2 b: no queda subida pendiente');

    // 2 c: el servidor contesta una versión más vieja (la 1) que la última vista
    const sv = await pg.evaluate(() => SY.ver);
    viejo = v1; await pg.evaluate(async q => { S.hours = 160; save(); eval(q); await syncNow(); eval(q); }, quieto); viejo = null;
    const t2 = await pg.evaluate(() => ({ sal: S.salary, h: S.hours, ver: SY.ver, msg: syncMsg }));
    ok(t2.sal === 600000 && t2.h === 160, '2 c: lo de la versión vieja no se aplica (salario ' + t2.sal + ', horas ' + t2.h + ')');
    ok(t2.ver === sv, '2 c: el teléfono no baja su versión (' + t2.ver + ' contra ' + sv + ')');
    ok(t2.msg === 'err', '2 c: queda como error, sin aplicar (' + t2.msg + ')');
    await pg.evaluate(async q => { await syncNow(); eval(q); }, quieto);
    s = await servidor();
    ok(s.plan.hours === 160 && s.plan.salary === 600000, '2 c: con el servidor bien, la vuelta siguiente sube lo de aquí');
    // 2 f: «Crear una clave nueva» con el DELETE de la bóveda vieja cortado tres veces
    const vieja = await pg.evaluate(async () => { const K = await syncKeys(SY.r); return { vid: K.vid, tok: K.tok, r: SY.r }; });
    const existe = async x => (await fetch(API + '/api/sync/v/' + x.vid, { headers: { authorization: 'Bearer ' + x.tok } })).status;
    cortarDel = 3;   // el DELETE de syncConfirm, el de la vuelta que corre al final de syncConfirm y el de la vuelta siguiente
    await pg.evaluate(async q => { syncPend = { r: b32(rnd(20)), old: SY.r }; shSyncConf(); document.getElementById('syConf').value = syncPend.r.slice(-4); await syncConfirm(); eval(q); }, quieto);
    ok(await existe(vieja) === 200, '2 f: con el borrado cortado la bóveda vieja sigue (control de la prueba)');
    const d1 = await pg.evaluate(() => (SY.del || []).map(x => x.vid));
    ok(d1.length === 1 && d1[0] === vieja.vid, '2 f: el teléfono guarda la bóveda vieja por borrar (' + JSON.stringify(d1) + ')');
    ok(!(await pg.evaluate(() => localStorage.getItem(SYNC_KEY))).includes(vieja.r), '2 f: la clave vieja no se guarda en el teléfono (solo el vid y el permiso)');
    await pg.evaluate(async q => { await syncNow(); eval(q); }, quieto);   // sigue cortado (3.er corte)
    ok(await existe(vieja) === 200 && (await pg.evaluate(() => (SY.del || []).length)) === 1, '2 f: si el borrado vuelve a fallar, queda pendiente');
    await pg.evaluate(async q => { S.hours = 150; save(); eval(q); await syncNow(); eval(q); }, quieto);
    ok(await existe(vieja) === 404, '2 f: la vuelta siguiente borra la bóveda vieja (' + await existe(vieja) + ')');
    ok(await pg.evaluate(() => !SY.del), '2 f: no queda nada por borrar');
    s = await servidor();
    ok(s.plan.salary === 600000 && s.plan.hours === 150, '2 f: la bóveda nueva tiene lo de aquí');
    ok(!err.length, 'consola: ' + err.join(' | '));
  } finally { await br.close(); srv.kill(); }
  console.log(JSON.stringify({ total: `${n - fallas.length} de ${n}`, fallas, mutante: process.env.MUTANTE || null }, null, 1));
  process.exit(fallas.length ? 1 : 0);
})();
