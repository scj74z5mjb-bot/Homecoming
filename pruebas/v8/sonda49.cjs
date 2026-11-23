// Sonda de Revisión (23 nov) para el respaldo 6v8.49 (capa v8/js/73-respaldo-cliente.js), contra servidor/local.mjs.
// No es del constructor: la escribió Revisión para las tres preguntas del constructor. Cada caso dice qué espera el spec.
//  s1  H8 + respuesta perdida + «Deshacer»: la vuelta ve b, su PUT entra pero la respuesta se pierde, subirIgual sube la copia vieja
//      (409) y en el camino pisa SY.pend. Espera (2 b): el «Deshacer» se queda. Control s1c: lo mismo sin la marca b.
//  s2  la vuelta al abrir la app: hay un SY.pend de la sesión anterior y un «Deshacer» hecho después. Espera (2 b): el «Deshacer» se queda.
//  s3  un teléfono que solo lee abre la app en frío con la copia marcada. Espera (H8): la marca se va. Control s3c: una vuelta llamada
//      después de abrir sí la quita.
//  s4  (pregunta 1) otro teléfono escribe entre el GET que ve b y la subida de subirIgual. Espera: el cambio del otro teléfono queda.
//      SONDA_MUT=base (sabotaje de la sonda: la subida usa la versión del servidor como base) tiene que fallar.
//  s7  como s2 y s7h como s1, con dos pagos a la misma deuda: el saldo no puede contar el primero dos veces.
//  s6  (pregunta 3) un servidor que contesta la copia vieja con un número de versión nuevo. Espera (si se cerrara con vid:ver): no se aplica.
//      Abierto en el spec para P187: con 5a8cec84 se espera que falle.
//  s5  (pregunta 2) «Borrar todo» con una vuelta en camino que tarda RETRASO ms en llegar al servidor. Mide si la copia queda con b.
// Uso: NODE_PATH=$(npm root -g) APP=<app>/index.html SRV=<rev>/servidor/local.mjs node sonda49.cjs · SOLO=s1,s2
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const crypto = require('crypto'), fs = require('fs');
const path = require('path');   // copiada al repo por el constructor el 23 nov, de /mnt/project-files/revision/2026-11-23-respaldo49/; solo se agregaron estas rutas por defecto
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html'), SRV = process.env.SRV || path.join(__dirname, '..', '..', 'servidor', 'local.mjs');
const CHROME = process.env.CHROME || '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome';
const PORT = Number(process.env.PORT || 8811), API = 'http://127.0.0.1:' + PORT, V = API + '/api/sync/v/';
const quien = x => (process.env.SOLO ? process.env.SOLO.split(',').includes(x) : true);
const md5 = crypto.createHash('md5').update(fs.readFileSync(APP)).digest('hex').slice(0, 8);
(async () => {
  const srv = spawn('node', [SRV, String(PORT)], { stdio: ['ignore', 'pipe', 'inherit'] });
  await new Promise(r => srv.stdout.once('data', r));
  const res = [];
  const ok = (caso, c, m) => res.push({ caso, ok: !!c, m });
  const br = await chromium.launch({ executablePath: CHROME });
  const leer = async k => { const g = await fetch(V + k.vid, { headers: { authorization: 'Bearer ' + k.tok } }); return { s: g.status, d: g.status === 200 ? await g.json() : null }; };
  const marcar = k => fetch(V + k.vid, { method: 'POST', headers: { authorization: 'Bearer ' + k.tok } });
  const q = 'clearTimeout(syncT);';
  async function tel() {
    const ctx = await br.newContext({ serviceWorkers: 'block', locale: 'es-CR', timezoneId: 'America/Costa_Rica', viewport: { width: 390, height: 844 } });
    await ctx.addInitScript(`window.HC_RESPALDO=true;window.HC_API='${API}';`);
    const pg = await ctx.newPage(); const err = [], red = [];
    pg.on('pageerror', e => err.push(e.message));
    pg.on('request', x => { if (x.url().startsWith(V)) red.push(x.method()); });
    const T = { ctx, pg, err, red, cortar: false, retener: null, retraso: 0, falso: null };
    await pg.route(V + '**', async route => {
      const x = route.request();
      if (x.method() === 'PUT' && T.retener) { const f = T.retener; T.retener = null; return f(route); }
      if (x.method() === 'PUT' && T.retraso) { const ms = T.retraso; T.retraso = 0; await new Promise(r => setTimeout(r, ms)); return route.continue().catch(() => {}); }
      if (x.method() === 'GET' && T.falso) { const f = T.falso; T.falso = null; return route.fulfill({ status: 200, contentType: 'application/json', headers: { 'access-control-allow-origin': '*' }, body: JSON.stringify(f) }); }
      if (x.method() === 'PUT' && T.cortar) { T.cortar = false; await route.fetch(); return route.abort('failed'); }   // entra al servidor, la respuesta no llega
      return route.continue();
    });
    await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof syncNow === 'function' && typeof S === 'object');
    return T;
  }
  const activar = (T, sal, r) => T.pg.evaluate(async ([sal, r, q]) => {
    S = sample(); S.onboarded = true; S.toured = true; S.salary = sal; save();
    SY = { r: r || b32(rnd(20)), ver: null, base: null }; syncSave(); await syncNow(); eval(q);
    const K = await syncKeys(SY.r); return { r: SY.r, vid: K.vid, tok: K.tok, ver: SY.ver };
  }, [sal, r || null, q]);
  const plan = (T) => T.pg.evaluate(async () => { const K = await syncKeys(SY.r), g = await fetch(API + '/v/' + K.vid, { headers: { authorization: 'Bearer ' + K.tok }, cache: 'no-store' }), d = await g.json(); const p = await unseal(K.key, d, K.vid); return { ver: d.ver, b: d.b || null, sal: p.salary }; });
  const quietoAbrir = T => T.pg.waitForFunction(() => typeof syncBusy !== 'undefined' && !syncBusy && SY && (SY.at || syncMsg), null, { timeout: 15000 }).then(() => true, () => false);
  try {
    // s1 y s1c
    for (const conMarca of [true, false]) {
      if (!quien(conMarca ? 's1' : 's1c')) continue;
      const c = conMarca ? 's1' : 's1c';
      const T = await tel(); const k = await activar(T, 500000);
      ok(c, k.ver === 1, `activar: ver 1 (${k.ver})`);
      if (conMarca) { await marcar(k); ok(c, (await leer(k)).d.b, 'la copia queda marcada (b)'); }
      await T.pg.evaluate(async q => { S.salary = 111000; save(); eval(q); }, q);
      T.cortar = true; await T.pg.evaluate(async q => { await syncNow(); eval(q); }, q);
      const s = await plan(T), p = await T.pg.evaluate(() => SY.pend ? { base: SY.pend.base } : null);
      ok(c, s.ver === 2 && s.sal === 111000, `la subida cortada entró (ver ${s.ver}, salario ${s.sal})`);
      ok(c, !!p, `2 b: el teléfono todavía tiene la subida pendiente después de la vuelta (${JSON.stringify(p)})`);
      await T.pg.evaluate(async q => { S.salary = 500000; save(); eval(q); await syncNow(); eval(q); }, q);   // «Deshacer» y la vuelta siguiente
      const t = await T.pg.evaluate(() => S.salary), s2 = await plan(T);
      ok(c, t === 500000, `2 b: el «Deshacer» se queda en el teléfono (salario ${t}, tiene que ser 500000)`);
      ok(c, s2.sal === 500000, `2 b: el servidor termina con el «Deshacer» (salario ${s2.sal})`);
      ok(c, !T.err.length, 'consola: ' + T.err.join(' | '));
      await T.ctx.close();
    }
    // s2: la vuelta al abrir
    if (quien('s2')) {
      const T = await tel(); const k = await activar(T, 500000);
      await T.pg.evaluate(async q => { S.salary = 111000; save(); eval(q); }, q);
      T.cortar = true; await T.pg.evaluate(async q => { await syncNow(); eval(q); }, q);
      const p = await T.pg.evaluate(() => !!SY.pend);
      ok('s2', p, 'quedó una subida pendiente (control de la sonda)');
      await T.pg.evaluate(async q => { S.salary = 500000; save(); eval(q); }, q);   // «Deshacer» sin internet: no corre ninguna vuelta
      await T.pg.reload(); await T.pg.waitForFunction(() => typeof syncNow === 'function' && typeof S === 'object');
      ok('s2', await quietoAbrir(T), 'la vuelta al abrir terminó');
      const t = await T.pg.evaluate(() => S.salary), s = await plan(T);
      ok('s2', t === 500000, `2 b al abrir: el «Deshacer» se queda en el teléfono (salario ${t}, tiene que ser 500000)`);
      ok('s2', s.sal === 500000, `2 b al abrir: el servidor termina con el «Deshacer» (salario ${s.sal})`);
      ok('s2', !T.err.length, 'consola: ' + T.err.join(' | '));
      await T.ctx.close();
    }
    // s3 y s3c: solo lee, abre en frío
    for (const llamar of [false, true]) {
      const c = llamar ? 's3c' : 's3'; if (!quien(c)) continue;
      const T = await tel(); const k = await activar(T, 500000);
      for (let i = 0; i < 2; i++) {   // abrir dos veces sin marca: la segunda vuelta al abrir ya no tiene nada que subir
        const n0 = T.red.length; await T.pg.reload(); await T.pg.waitForFunction(() => typeof syncNow === 'function' && typeof S === 'object');
        await quietoAbrir(T); await T.pg.waitForTimeout(1500);
        if (i === 1) ok(c, !T.red.slice(n0).includes('PUT'), `control: al abrir sin cambios no sube nada (${T.red.slice(n0).join(',')})`);
      }
      await marcar(k); ok(c, (await leer(k)).d.b, 'la copia queda marcada (b)');
      T.red.length = 0;
      await T.pg.reload(); await T.pg.waitForFunction(() => typeof syncNow === 'function' && typeof S === 'object');
      ok(c, await quietoAbrir(T), 'la vuelta al abrir terminó');
      await T.pg.waitForTimeout(1500);
      if (llamar) await T.pg.evaluate(async q => { eval(q); await syncNow(); eval(q); }, q);
      const s = await leer(k);
      ok(c, s.s === 200 && !s.d.b, `H8: la marca se fue (${s.s}, b ${s.d && s.d.b}, ver ${s.d && s.d.ver}; pedidos ${T.red.join(',')})${llamar ? ' con una vuelta llamada después de abrir' : ' solo con la vuelta al abrir'}`);
      ok(c, !T.err.length, 'consola: ' + T.err.join(' | '));
      await T.ctx.close();
    }
    // s4: otro teléfono escribe entre el GET que ve b y la subida de subirIgual
    if (quien('s4')) {
      const A = await tel(); const k = await activar(A, 500000);
      const B = await tel(); const kb = await activar(B, 1, k.r);   // B se conecta con la misma clave: trae lo de A
      ok('s4', (await B.pg.evaluate(() => S.salary)) === 500000 && kb.ver === 1, 'B trae los datos de A (control)');
      await marcar(k);
      let enMedio = null;
      A.retener = async route => {   // la primera subida de A (la de subirIgual, porque A no tiene cambios) espera a que B escriba
        await B.pg.evaluate(async q => { S.salary = 777000; save(); eval(q); await syncNow(); eval(q); }, q);
        enMedio = await leer(k);
        if (process.env.SONDA_MUT === 'base') { const o = JSON.parse(route.request().postData()); o.base = enMedio.d.ver; return route.continue({ postData: JSON.stringify(o) }); }
        return route.continue();
      };
      const r0 = A.red.length;
      await A.pg.evaluate(async q => { eval(q); await syncNow(); eval(q); }, q);
      const putsA = A.red.filter(m => m === 'PUT').length, vuelta = A.red.slice(r0);
      ok('s4', vuelta.join(',') === 'GET,PUT', `la vuelta de A es GET y un solo PUT, sin otro GET: como A no tiene cambios, el PUT es el de subirIgual (${vuelta.join(',')})`);
      ok('s4', enMedio && enMedio.d.ver === 2 && !enMedio.d.b, `B escribió en medio (ver ${enMedio && enMedio.d.ver}, sin b) y A mandó su subida después (${putsA} PUT)`);
      const s = await plan(B);
      ok('s4', s.sal === 777000, `pregunta 1: el cambio de B queda en el servidor (salario ${s.sal}, ver ${s.ver})`);
      await A.pg.evaluate(async q => { eval(q); await syncNow(); eval(q); }, q);
      const ta = await A.pg.evaluate(() => S.salary);
      ok('s4', ta === 777000, `A recibe el cambio de B en la vuelta siguiente (salario ${ta})`);
      ok('s4', !A.err.length && !B.err.length, 'consola: ' + A.err.concat(B.err).join(' | '));
      await A.ctx.close(); await B.ctx.close();
    }
    // s7 y s7h: lo mismo que s2 y s1, pero con dos pagos a la misma deuda (el saldo se junta sumando: merge3 hace l + r − b)
    for (const via of ['abrir', 'h8']) {
      const c = via === 'abrir' ? 's7' : 's7h'; if (!quien(c)) continue;
      const T = await tel(); const k = await activar(T, 500000);
      const d0 = await T.pg.evaluate(() => { const d = S.debts.slice().sort((a, b) => b.balance - a.balance)[0]; return { id: d.id, bal: d.balance }; });
      const paso = Math.round(d0.bal / 10);
      if (via === 'h8') await marcar(k);
      await T.pg.evaluate(async ([id, p, q]) => { S.debts.find(d => d.id === id).balance -= p; save(); eval(q); }, [d0.id, paso, q]);   // primer pago (a mano en S, sin la hoja «Ya pagué»)
      T.cortar = true; await T.pg.evaluate(async q => { await syncNow(); eval(q); }, q);
      await T.pg.evaluate(async ([id, p, q]) => { S.debts.find(d => d.id === id).balance -= p; save(); eval(q); }, [d0.id, paso, q]);   // segundo pago, todavía sin otra vuelta
      if (via === 'abrir') { await T.pg.reload(); await T.pg.waitForFunction(() => typeof syncNow === 'function' && typeof S === 'object'); await quietoAbrir(T); await T.pg.waitForTimeout(1500); }
      else await T.pg.evaluate(async q => { await syncNow(); eval(q); }, q);
      const b = await T.pg.evaluate(id => S.debts.find(d => d.id === id).balance, d0.id);
      ok(c, b === d0.bal - 2 * paso, `dos pagos de ${paso}: el saldo queda en ${d0.bal - 2 * paso} (queda en ${b}; ${b === d0.bal - 2 * paso ? 'bien' : b === d0.bal - 3 * paso ? 'el primer pago se contó dos veces' : 'otro valor'})`);
      ok(c, !T.err.length, 'consola: ' + T.err.join(' | '));
      await T.ctx.close();
    }
    // s6 (pregunta 3, abierto en el spec para P187): un servidor que contesta la copia de la versión 1 con un número de versión nuevo
    if (quien('s6')) {
      const T = await tel(); const k = await activar(T, 500000);
      const v1 = (await leer(k)).d;
      await T.pg.evaluate(async q => { S.salary = 600000; save(); eval(q); await syncNow(); eval(q); }, q);
      const sv = await T.pg.evaluate(() => SY.ver);
      ok('s6', sv === 2, `control: el cambio subió (ver ${sv})`);
      T.falso = { ver: sv + 7, ct: v1.ct, iv: v1.iv };
      await T.pg.evaluate(async q => { eval(q); await syncNow(); eval(q); }, q);
      const t = await T.pg.evaluate(() => ({ sal: S.salary, ver: SY.ver, msg: syncMsg }));
      ok('s6', t.sal === 600000, `2 c con vid:ver: la copia vieja con número nuevo no se aplica (salario ${t.sal}, ver del teléfono ${t.ver}, estado «${t.msg}»)`);
      await T.pg.evaluate(async q => { S.salary = 650000; save(); eval(q); await syncNow(); eval(q); await syncNow(); eval(q); }, q);   // un cambio nuevo y dos vueltas más
      const t2 = await T.pg.evaluate(() => ({ ver: SY.ver, msg: syncMsg })), s6 = await leer(k);
      const s6sal = await T.pg.evaluate(async d => (await unseal((await syncKeys(SY.r)).key, d, (await syncKeys(SY.r)).vid)).salary, s6.d);
      ok('s6', s6sal === 650000, `después: un cambio nuevo sube (servidor ${s6sal}, ver ${s6.d.ver}; teléfono ver ${t2.ver}, estado «${t2.msg}»)`);
      await T.ctx.close();
    }
    // s5: «Borrar todo» con una vuelta en camino de RETRASO ms
    if (quien('s5')) for (const ms of (process.env.RETRASOS || '1500,12000').split(',').map(Number)) {
      const c = 's5-' + ms;
      const T = await tel(); const k = await activar(T, 512345);
      T.retraso = ms;
      await T.pg.evaluate(async q => { S.salary = 650000; save(); eval(q); syncNow(); }, q);   // vuelta en camino con un cambio que subir
      await T.pg.waitForTimeout(300);
      await T.pg.evaluate(() => { const b = document.createElement('button'); b.dataset.action = 'reset'; document.body.appendChild(b); b.click(); b.remove(); });
      await T.pg.waitForSelector('#confirm.open'); const t0 = Date.now(); await T.pg.click('#confirmYes');
      const borrado = await T.pg.waitForFunction(() => onb() && S.salary !== 512345 && S.salary !== 650000, null, { timeout: 30000 }).then(() => true, () => false);
      const tb = Date.now() - t0;
      await T.pg.waitForTimeout(Math.max(0, ms - tb) + 2500);
      const s = await leer(k);
      ok(c, borrado, `el teléfono queda borrado (${tb} ms después de «Borrar»)`);
      ok(c, s.s === 200 && !!s.d.b, `«dentro de 8 días»: la copia queda con b (${s.s}, b ${s.d && s.d.b}, ver ${s.d && s.d.ver}; pedidos ${T.red.join(',')})`);
      await T.ctx.close();
    }
  } finally { await br.close(); srv.kill(); }
  const casos = [...new Set(res.map(r => r.caso))].map(c => { const x = res.filter(r => r.caso === c); return { caso: c, total: `${x.filter(r => r.ok).length} de ${x.length}`, fallas: x.filter(r => !r.ok).map(r => r.m), ...(process.env.DETALLE ? { pasan: x.filter(r => r.ok).map(r => r.m) } : {}) }; });
  console.log(JSON.stringify({ app_md5: md5, sabotaje: process.env.SONDA_MUT || null, total: `${res.filter(r => r.ok).length} de ${res.length}`, casos }, null, 1));
  process.exit(res.every(r => r.ok) ? 0 : 1);
})();
