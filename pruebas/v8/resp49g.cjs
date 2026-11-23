// spec 6v8.49 2 g, lado del teléfono (v8/js/73-respaldo-cliente.js), contra servidor/local.mjs:
//  g1 «Borrar todo» con el respaldo encendido: el aviso con sy_reset_note (ES y EN), el POST marca la copia (b = hoy + 9, día UTC), el teléfono queda borrado y apagado.
//  g2 con una vuelta del respaldo en camino: el POST sale después de su PUT y ningún PUT sale después del POST (la marca queda).
//  g3 la app se cerró entre (2) y (4): al abrir termina el borrado antes de mostrar nada y no habla con el servidor.
//  g4 el POST no contesta: a los 10 s (tope) el teléfono se borra igual.
//  g5 sin internet al borrar: el teléfono se borra y la copia queda sin marca.
//  g6 (R1) otro teléfono la trae con la clave de rescate: 5 s después la marca ya no está, sin que corra otra vuelta.
//  g7 (H8) un teléfono que solo lee ve b en el GET y la sube una vez: la marca se va y sus datos no cambian. Control: sin marca no sube.
// Uso (desde pruebas/): NODE_PATH=$(npm root -g) node v8/resp49g.cjs · MUTANTE=1 (window.__v8Resp49 = false) tiene que fallar · SOLO=g3 corre uno
const { chromium } = require('playwright');
const path = require('path'), { spawn } = require('child_process');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const CHROME = process.env.CHROME || '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome';
const PORT = 8796, API = 'http://127.0.0.1:' + PORT, V = API + '/api/sync/v/';
const dia = d => new Date(Date.now() + d * 864e5).toISOString().slice(0, 10);
(async () => {
  const srv = spawn('node', [path.join(__dirname, '..', '..', 'servidor', 'local.mjs'), String(PORT)], { stdio: ['ignore', 'pipe', 'inherit'] });
  await new Promise(r => srv.stdout.once('data', r));
  const fallas = []; let n = 0; const ok = (c, m) => { n++; if (!c) fallas.push(m); };
  const br = await chromium.launch({ executablePath: CHROME });
  const quien = x => (process.env.SOLO ? process.env.SOLO.split(',').includes(x) : true);
  const leer = async (k) => { const g = await fetch(V + k.vid, { headers: { authorization: 'Bearer ' + k.tok } }); return { s: g.status, d: g.status === 200 ? await g.json() : null }; };
  const marcarNodo = async k => fetch(V + k.vid, { method: 'POST', headers: { authorization: 'Bearer ' + k.tok } });
  async function tel(lang) {
    const ctx = await br.newContext({ serviceWorkers: 'block', locale: 'es-CR', timezoneId: 'America/Costa_Rica', viewport: { width: 390, height: 844 } });
    await ctx.addInitScript(`window.HC_RESPALDO=true;window.HC_API='${API}';${process.env.MUTANTE === '1' ? 'window.__v8Resp49=false;' : ''}`);
    const pg = await ctx.newPage(); const err = [], red = []; pg.on('pageerror', e => err.push(e.message));
    pg.on('request', q => { if (q.url().startsWith(V)) red.push(q.method()); });
    await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof syncNow === 'function' && typeof S === 'object');
    return { ctx, pg, err, red, lang };
  }
  async function conDatos(T, r) {   // datos, respaldo encendido con la clave r (o una nueva) y la primera subida
    return T.pg.evaluate(async ([r, lang]) => { S = sample(); S.onboarded = true; S.toured = true; S.lang = lang || 'es'; S.salary = 512345; save(); render();
      SY = { r: r || b32(rnd(20)), ver: null, base: null }; syncSave(); await syncNow(); clearTimeout(syncT); const K = await syncKeys(SY.r);
      return { r: SY.r, vid: K.vid, tok: K.tok, ver: SY.ver, deudas: S.debts.length }; }, [r || null, T.lang]);
  }
  async function borrarTodo(T, conf = true) {   // el botón «Borrar todo» de Ajustes (data-action=reset) y «Borrar» en la confirmación
    await T.pg.evaluate(() => { const b = document.createElement('button'); b.dataset.action = 'reset'; document.body.appendChild(b); b.click(); b.remove(); });
    await T.pg.waitForSelector('#confirm.open'); const txt = await T.pg.textContent('#confirmText');
    if (conf) await T.pg.click('#confirmYes');
    return txt;
  }
  const borrado = T => T.pg.evaluate(() => ({ onb: onb(), deudas: S.debts.length, sal: S.salary, sy: SY, guardada: localStorage.getItem(SYNC_KEY), marca: localStorage.getItem(KEY + '.borrar') }));
  const esperaBorrado = (T, ms = 25000) => T.pg.waitForFunction(() => onb() && S.salary !== 512345, null, { timeout: ms }).then(() => true, () => false);
  try {
    if (quien('g1')) for (const lang of ['es', 'en']) {
      const T = await tel(lang); const a = await conDatos(T);
      ok(a.ver === 1 && a.deudas > 0, `g1 ${lang}: control, respaldada con datos`);
      const txt = await borrarTodo(T);
      const esperado = lang === 'es' ? '¿Borrar todo? Tus datos se borran de este celular y volvés a la bienvenida. También se borra la copia cerrada del servidor dentro de 8 días. Mientras tanto la podés recuperar con tu clave de rescate.'
        : 'Erase everything? Your data is removed from this phone and you go back to the welcome screen. The locked copy on the server is also deleted in 8 days. Until then you can get it back with your rescue key.';
      ok(txt === esperado, `g1 ${lang}: el aviso dice sy_reset_note (${JSON.stringify(txt)})`);
      ok(await esperaBorrado(T), `g1 ${lang}: el teléfono queda borrado`);
      const b = await borrado(T), s = await leer(a);
      ok(!b.sy && !b.guardada && !b.marca, `g1 ${lang}: respaldo apagado y sin «borrado pendiente» (${JSON.stringify({ sy: !!b.sy, g: !!b.guardada, m: b.marca })})`);
      ok(s.s === 200 && s.d.b === dia(9), `g1 ${lang}: la copia queda marcada con b = hoy + 9 (${s.s}, ${s.d && s.d.b})`);
      ok(T.red.includes('POST') && T.red.lastIndexOf('POST') === T.red.length - 1, `g1 ${lang}: el POST es lo último que habla con el servidor (${T.red.join(',')})`);
      ok(!T.err.length, `g1 ${lang}: consola ` + T.err.join(' | '));
      await T.ctx.close();
    }
    if (quien('g2')) {
      const T = await tel('es'); const a = await conDatos(T);
      await T.pg.route(V + '**', async route => { if (route.request().method() === 'GET') await new Promise(r => setTimeout(r, 1500)); return route.continue(); });
      await T.pg.evaluate(() => { S.salary = 650000; save(); clearTimeout(syncT); syncNow(); });   // una vuelta en camino, con un cambio que subir
      await T.pg.waitForTimeout(200);
      await borrarTodo(T);
      ok(await esperaBorrado(T), 'g2: el teléfono queda borrado');
      const i = T.red.indexOf('POST'), puts = T.red.map((m, k) => m === 'PUT' ? k : -1).filter(k => k >= 0);
      ok(i > 0 && puts.length && puts.every(k => k < i), `g2: el PUT de la vuelta en camino sale antes del POST y ninguno después (${T.red.join(',')})`);
      const s = await leer(a);
      ok(s.s === 200 && s.d.b === dia(9), `g2: la copia queda marcada (${s.d && s.d.b})`);
      await T.ctx.close();
    }
    if (quien('g3')) {
      const T = await tel('es'); await conDatos(T);
      await T.pg.evaluate(() => { SY = null; syncSave(); localStorage.setItem(KEY + '.borrar', '1'); });   // como si se cerró después de (2)
      const antes = T.red.length; let pinto;
      await T.pg.reload(); await T.pg.waitForFunction(() => typeof syncNow === 'function');
      await T.pg.waitForTimeout(400);
      const b = await borrado(T);
      ok(b.onb && b.sal !== 512345, `g3: al abrir el teléfono termina borrado (${JSON.stringify({ onb: b.onb, sal: b.sal })})`);
      ok(!b.marca, 'g3: la marca de «borrado pendiente» se quita');
      ok(T.red.length === antes, `g3: no habla con el servidor al abrir (${T.red.slice(antes).join(',')})`);
      pinto = await T.pg.evaluate(() => { const l = JSON.parse(localStorage.getItem(KEY) || 'null'); return !l || l.salary !== 512345; });
      ok(pinto, 'g3: lo guardado ya no tiene los datos de antes');
      ok(!T.err.length, 'g3: consola ' + T.err.join(' | '));
      await T.ctx.close();
    }
    if (quien('g4')) {
      const T = await tel('es'); const a = await conDatos(T);
      await T.pg.route(V + '**', route => route.request().method() === 'POST' ? new Promise(() => {}) : route.continue());   // el POST nunca contesta
      const t0 = Date.now(); await borrarTodo(T);
      const fue = await esperaBorrado(T, 20000), ms = Date.now() - t0;
      ok(fue && ms >= 9000 && ms < 14000, `g4: con el POST sin respuesta se borra a los 10 s (${ms} ms)`);
      ok(!(await borrado(T)).marca, 'g4: sin «borrado pendiente» al final');
      await T.ctx.close();
    }
    if (quien('g5')) {
      const T = await tel('es'); const a = await conDatos(T);
      await T.pg.route(V + '**', route => route.abort('internetdisconnected'));
      await borrarTodo(T);
      ok(await esperaBorrado(T), 'g5: sin internet el teléfono se borra igual');
      const s = await leer(a);
      ok(s.s === 200 && !s.d.b, `g5: la copia queda sin marca (se va a los 90 días sin uso) (${s.d && s.d.b})`);
      await T.ctx.close();
    }
    if (quien('g6')) {
      const A = await tel('es'); const a = await conDatos(A);
      await marcarNodo(a); ok((await leer(a)).d.b === dia(9), 'g6: control, la copia está marcada');
      await A.ctx.close();
      const B = await tel('es');
      const j = await B.pg.evaluate(async r => { document.body.insertAdjacentHTML('beforeend', '<input id="syIn" style="position:fixed;left:-99px">'); $('syIn').value = r; await syncJoin(); clearTimeout(syncT); return { con: !!SY, d: S.debts.length }; }, a.r);
      ok(j.con && j.d === a.deudas, 'g6: B la trae con la clave de rescate');
      await B.pg.waitForTimeout(5000);
      const s = await leer(a);
      ok(s.s === 200 && !s.d.b, `g6 (R1): 5 s después de traerla la marca ya no está (${s.d && s.d.b})`);
      ok(!B.err.length, 'g6: consola ' + B.err.join(' | '));
      await B.ctx.close();
    }
    if (quien('g7')) {
      const C = await tel('es'); const a = await conDatos(C);
      const antes = await C.pg.evaluate(() => JSON.stringify(shared()));
      let p0 = C.red.filter(m => m === 'PUT').length;
      await C.pg.evaluate(async () => { await syncNow(); clearTimeout(syncT); });
      ok(C.red.filter(m => m === 'PUT').length === p0, 'g7: control, sin marca y sin cambios no sube nada');
      await marcarNodo(a);
      p0 = C.red.filter(m => m === 'PUT').length;
      await C.pg.evaluate(async () => { await syncNow(); clearTimeout(syncT); });
      const s = await leer(a);
      ok(C.red.filter(m => m === 'PUT').length === p0 + 1, 'g7 (H8): con la marca sube una vez');
      ok(s.s === 200 && !s.d.b, `g7 (H8): la marca se va (${s.d && s.d.b})`);
      ok(await C.pg.evaluate(() => JSON.stringify(shared())) === antes, 'g7: los datos del teléfono no cambian');
      await C.pg.evaluate(async () => { await syncNow(); clearTimeout(syncT); });
      ok(C.red.filter(m => m === 'PUT').length === p0 + 1, 'g7: la vuelta siguiente, ya sin marca, no sube otra vez');
      ok(!C.err.length, 'g7: consola ' + C.err.join(' | '));
      await C.ctx.close();
    }
  } finally { await br.close(); srv.kill(); }
  console.log(JSON.stringify({ total: `${n - fallas.length} de ${n}`, fallas, mutante: process.env.MUTANTE || null }, null, 1));
  process.exit(fallas.length ? 1 : 0);
})();
