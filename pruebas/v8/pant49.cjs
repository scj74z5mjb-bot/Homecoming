// spec 6v8.49 punto 3 (v8/js/72b-respaldo-pantallas.js), contra servidor/local.mjs, ES y EN:
//  p1 la hoja del respaldo encendido sin «Conectar otro teléfono» (y con «Ver mi clave», «Crear una clave nueva», apagar y borrar)
//  p2 la bienvenida («Ya uso Homecoming en otro teléfono») lleva a «Traer tus datos» con el rótulo «Clave de rescate»; un código de 10 da sy_err_fmt sin pedir nada
//  p3 ui-01: sin internet y con un 500 dice sy_err_net; una clave sin datos dice sy_err_key; control: la clave buena trae los datos
//  p4 ui-08: dos toques en «Seguir» con el servidor lento: ningún error a la vista, el botón apagado mientras busca, y llegan los datos
//  p5 ui-09: activar sin internet: el aviso dice sy_st_off, igual que el estado
//  p6 ui-15: «Ver mi clave» › «Entendido» vuelve a la hoja del respaldo (control: la base ya lo cumple)
//  p7 ui-06: «Respaldado hoy a las 1:19 a. m.» con un solo punto al final
// Uso (desde pruebas/): NODE_PATH=$(npm root -g) node v8/pant49.cjs · MUTANTE=1 (window.__v8Pant49 = false) tiene que fallar
const { chromium } = require('playwright');
const path = require('path'), { spawn } = require('child_process');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const CHROME = process.env.CHROME || '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome';
const PORT = 8798, API = 'http://127.0.0.1:' + PORT, V = API + '/api/sync/v/';
(async () => {
  const srv = spawn('node', [path.join(__dirname, '..', '..', 'servidor', 'local.mjs'), String(PORT)], { stdio: ['ignore', 'pipe', 'inherit'] });
  await new Promise(r => srv.stdout.once('data', r));
  const fallas = []; let n = 0; const ok = (c, m) => { n++; if (!c) fallas.push(m); };
  const br = await chromium.launch({ executablePath: CHROME });
  async function tel(lang) {
    const ctx = await br.newContext({ serviceWorkers: 'block', locale: lang === 'en' ? 'en-US' : 'es-CR', timezoneId: 'America/Costa_Rica', viewport: { width: 390, height: 844 } });
    await ctx.addInitScript(`window.HC_RESPALDO=true;window.HC_API='${API}';${process.env.MUTANTE === '1' ? 'window.__v8Pant49=false;' : ''}`);
    const pg = await ctx.newPage(); const err = [], red = []; pg.on('pageerror', e => err.push(e.message));
    pg.on('request', q => { if (q.url().startsWith(API)) red.push(q.method() + ' ' + q.url().slice(API.length)); });
    await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof syncNow === 'function' && typeof S === 'object');
    await pg.evaluate(l => { S.lang = l; save(); render(); }, lang);
    return { ctx, pg, err, red };
  }
  const T = (pg, k) => pg.evaluate(k => t(k), k);
  async function respaldada(lang) {   // un teléfono con datos y el respaldo encendido: la clave para traerlos
    const A = await tel(lang);
    const r = await A.pg.evaluate(async l => { S = sample(); S.onboarded = true; S.toured = true; S.lang = l; S.salary = 512345; save(); render(); SY = { r: b32(rnd(20)), ver: null, base: null }; syncSave(); await syncNow(); clearTimeout(syncT); return SY.r; }, lang);
    return { A, r };
  }
  async function traerHoja(pg) {   // «Ya uso Homecoming en otro teléfono» de la bienvenida (sync-join) › «Traer tus datos»
    await pg.evaluate(() => { const b = document.createElement('button'); b.dataset.action = 'sync-join'; document.body.appendChild(b); b.click(); b.remove(); });
    await pg.waitForSelector('#sheet #syIn');
  }
  const seguir = pg => pg.click('#sheet [data-action="sync-join-go"]');
  const err = pg => pg.evaluate(() => (document.getElementById('syErr') || {}).textContent || '');
  try {
    for (const lang of ['es', 'en']) {
      const { A, r } = await respaldada(lang);
      // p1
      await A.pg.evaluate(() => { closeSheet(true); shSettings(); shSync(); }); await A.pg.waitForTimeout(400);
      const p1 = await A.pg.evaluate(() => ['sync-pair', 'sync-show', 'sync-rot', 'sync-stop', 'sync-del'].map(a => !!document.querySelector(`#sheet [data-action="${a}"]`)));
      ok(!p1[0], `p1 ${lang}: sin «Conectar otro teléfono»`);
      ok(p1.slice(1).every(Boolean), `p1 ${lang}: control, las otras cuatro filas siguen (${p1})`);
      ok(!(await A.pg.textContent('#sheet')).includes(await T(A.pg, 'sy_pair_btn')), `p1 ${lang}: el texto de «Conectar otro teléfono» no está en la hoja`);
      // p6 ui-15
      await A.pg.click('#sheet [data-action="sync-show"]'); await A.pg.waitForSelector('#sheet #syncKey');
      await A.pg.click('#sheet .btnrow:last-child .btn'); await A.pg.waitForTimeout(500);
      const h3 = await A.pg.evaluate(() => { const h = document.querySelector('#sheet h3'); return sheetOpen() && h ? h.textContent : null; });
      ok(h3 === await T(A.pg, 'set_sync_door'), `p6 ${lang}: «Entendido» vuelve a la hoja del respaldo (${h3})`);
      // p7 ui-06
      const st = await A.pg.evaluate(() => { const d = new Date(); d.setHours(1, 19, 0, 0); SY.at = d.getTime(); syncMsg = ''; return syncStatus(); });
      ok(st.endsWith('.') && !/\.\.$/.test(st) && st.includes('1:19'), `p7 ${lang}: un solo punto al final (${JSON.stringify(st)})`);
      await A.ctx.close();

      const B = await tel(lang);
      // p2
      await traerHoja(B.pg);
      ok((await B.pg.textContent('#sheet label[for=syIn]')).trim() === await T(B.pg, 'sy_join_l') && await T(B.pg, 'sy_join_l') === (lang === 'es' ? 'Clave de rescate' : 'Rescue key'), `p2 ${lang}: «Traer tus datos» pide la clave de rescate`);
      const r0 = B.red.length;
      await B.pg.fill('#syIn', 'ABCDE-FGHJK'); await seguir(B.pg); await B.pg.waitForTimeout(400);
      ok(await err(B.pg) === await T(B.pg, 'sy_err_fmt'), `p2 ${lang}: un código de 10 dice sy_err_fmt (${await err(B.pg)})`);
      ok(B.red.length === r0, `p2 ${lang}: un código no pide nada al servidor (${B.red.slice(r0)})`);
      // p3 ui-01
      await B.pg.fill('#syIn', r); await B.ctx.setOffline(true); await seguir(B.pg); await B.pg.waitForTimeout(600); await B.ctx.setOffline(false);
      ok(await err(B.pg) === await T(B.pg, 'sy_err_net'), `p3 ${lang}: sin internet con la clave buena dice sy_err_net (${await err(B.pg)})`);
      await B.pg.route(V + '**', route => route.fulfill({ status: 500, contentType: 'application/json', headers: { 'access-control-allow-origin': '*' }, body: '{"error":"x"}' }));
      await seguir(B.pg); await B.pg.waitForTimeout(600); await B.pg.unroute(V + '**');
      ok(await err(B.pg) === await T(B.pg, 'sy_err_net'), `p3 ${lang}: con un 500 dice sy_err_net (${await err(B.pg)})`);
      await B.pg.fill('#syIn', await B.pg.evaluate(() => b32(rnd(20)))); await seguir(B.pg); await B.pg.waitForTimeout(600);
      ok(await err(B.pg) === await T(B.pg, 'sy_err_key'), `p3 ${lang}: una clave sin datos dice sy_err_key (${await err(B.pg)})`);
      // p4 ui-08 (y control de p3: la clave buena trae los datos)
      await B.pg.route(V + '**', async route => { await new Promise(x => setTimeout(x, 900)); return route.continue(); });
      await B.pg.fill('#syIn', r);
      await B.pg.evaluate(() => { window.__errs = []; const o = new MutationObserver(() => { const e = document.getElementById('syErr'); if (e && e.textContent) window.__errs.push(e.textContent); }); o.observe(document.body, { subtree: true, childList: true, characterData: true }); });
      const bt = await B.pg.$('#sheet [data-action="sync-join-go"]');
      await bt.click(); await B.pg.waitForTimeout(60);
      const apagado = await B.pg.evaluate(() => { const b = document.querySelector('#sheet [data-action="sync-join-go"]'); return !!b && b.disabled && b.getAttribute('aria-busy') === 'true'; });
      await B.pg.evaluate(() => { const b = document.querySelector('#sheet [data-action="sync-join-go"]'); if (b) { b.disabled = false; b.click(); } });   // el segundo toque (aunque el botón esté apagado)
      await B.pg.waitForFunction(() => !!SY, null, { timeout: 10000 }).catch(() => {});
      await B.pg.waitForTimeout(1500);
      const fin = await B.pg.evaluate(() => ({ sy: !!SY, sal: S.salary, errs: window.__errs || [] }));
      ok(apagado, `p4 ${lang}: el botón «Seguir» queda apagado mientras busca`);
      ok(!fin.errs.length, `p4 ${lang}: dos toques no muestran ningún error (${JSON.stringify(fin.errs)})`);
      ok(fin.sy && fin.sal === 512345, `p3/p4 ${lang}: control, la clave buena trae los datos`);
      ok(!B.err.length, `${lang}: consola ` + B.err.join(' | '));
      await B.ctx.close();

      // p5 ui-09
      const C = await tel(lang);
      await C.pg.evaluate(l => { S = sample(); S.onboarded = true; S.toured = true; S.lang = l; save(); render(); syncPend = { r: b32(rnd(20)) }; shSyncConf(); document.getElementById('syConf').value = syncPend.r.slice(-4); }, lang);
      await C.ctx.setOffline(true);
      await C.pg.evaluate(async () => { await syncConfirm(); clearTimeout(syncT); });
      const aviso = await C.pg.evaluate(() => document.getElementById('toast').textContent);
      const estado = await C.pg.evaluate(() => syncStatus());
      ok(aviso === await T(C.pg, 'sy_st_off') && estado === aviso, `p5 ${lang}: el aviso dice lo mismo que el estado, sy_st_off (${aviso} / ${estado})`);
      await C.ctx.setOffline(false); await C.ctx.close();
    }
  } finally { await br.close(); srv.kill(); }
  console.log(JSON.stringify({ total: `${n - fallas.length} de ${n}`, fallas, mutante: process.env.MUTANTE || null }, null, 1));
  process.exit(fallas.length ? 1 : 0);
})();
