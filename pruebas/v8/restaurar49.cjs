// spec 6v8.49 punto 5 con 6v8.50 punto 4: con el respaldo encendido, restaurar un archivo pregunta antes. La base ya lo hace (restore_confirm),
// así que esta prueba es de control: no hay capa nueva que pueda fallar. Mide: sale la pregunta antes de tocar nada; «Cancelar» deja los datos y no
// sube nada; «Restaurar» cambia los datos y los sube a la copia del servidor. ES y EN, contra servidor/local.mjs.
// Uso (desde pruebas/): NODE_PATH=$(npm root -g) node v8/restaurar49.cjs · MUTANTE=1 (restaurar sin preguntar) tiene que fallar
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs'), os = require('os'), { spawn } = require('child_process');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const CHROME = process.env.CHROME || '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome';
const PORT = 8799, API = 'http://127.0.0.1:' + PORT, V = API + '/api/sync/v/';
(async () => {
  const srv = spawn('node', [path.join(__dirname, '..', '..', 'servidor', 'local.mjs'), String(PORT)], { stdio: ['ignore', 'pipe', 'inherit'] });
  await new Promise(r => srv.stdout.once('data', r));
  const fallas = []; let n = 0; const ok = (c, m) => { n++; if (!c) fallas.push(m); };
  const br = await chromium.launch({ executablePath: CHROME });
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'rest49-'));
  try {
    for (const lang of ['es', 'en']) {
      const ctx = await br.newContext({ serviceWorkers: 'block', viewport: { width: 390, height: 844 } });
      await ctx.addInitScript(`window.HC_RESPALDO=true;window.HC_API='${API}';`);
      const pg = await ctx.newPage(); const err = [], red = []; pg.on('pageerror', e => err.push(e.message));
      pg.on('request', q => { if (q.url().startsWith(V)) red.push(q.method()); });
      await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof syncNow === 'function');
      if (process.env.MUTANTE === '1') await pg.evaluate(() => { ask = () => Promise.resolve(true); });   // sabotaje: restaurar sin preguntar
      const archivo = await pg.evaluate(async l => { S = sample(); S.onboarded = true; S.toured = true; S.lang = l; S.salary = 512345; save(); render();
        SY = { r: b32(rnd(20)), ver: null, base: null }; syncSave(); await syncNow(); clearTimeout(syncT);
        return JSON.stringify(Object.assign(JSON.parse(JSON.stringify(S)), { salary: 777777 })); }, lang);
      const f = path.join(dir, 'respaldo-' + lang + '.json'); fs.writeFileSync(f, archivo);
      const elegir = async () => { await pg.setInputFiles('#restoreFile', f); return pg.waitForSelector('#confirm.open', { timeout: 5000 }).then(() => true, () => false); };
      const p0 = red.filter(m => m === 'PUT').length;
      const pregunto = await elegir();
      ok(pregunto, `${lang}: con el respaldo encendido, restaurar pregunta antes`);
      ok(await pg.textContent('#confirmText') === await pg.evaluate(() => t('restore_confirm')), `${lang}: la pregunta es restore_confirm`);
      ok(await pg.evaluate(() => S.salary) === 512345, `${lang}: mientras pregunta, nada cambió`);
      if (pregunto) await pg.click('#confirmNo'); await pg.waitForTimeout(2600);
      ok(await pg.evaluate(() => S.salary) === 512345 && red.filter(m => m === 'PUT').length === p0, `${lang}: «Cancelar» deja los datos y no sube nada`);
      await pg.setInputFiles('#restoreFile', []);
      if (await elegir()) await pg.click('#confirmYes');
      await pg.waitForFunction(() => S.salary === 777777, null, { timeout: 5000 }).catch(() => {});
      await pg.waitForTimeout(3000);
      const s = await pg.evaluate(async () => { const K = await syncKeys(SY.r), g = await fetch(API + '/v/' + K.vid, { headers: { authorization: 'Bearer ' + K.tok } }); return (await unseal(K.key, await g.json(), K.vid)).salary; });
      ok(await pg.evaluate(() => S.salary) === 777777 && s === 777777, `${lang}: «Restaurar» cambia los datos y los sube a la copia (${s})`);
      ok(!err.length, `${lang}: consola ` + err.join(' | '));
      await ctx.close();
    }
  } finally { await br.close(); srv.kill(); fs.rmSync(dir, { recursive: true, force: true }); }
  console.log(JSON.stringify({ total: `${n - fallas.length} de ${n}`, fallas, mutante: process.env.MUTANTE || null }, null, 1));
  process.exit(fallas.length ? 1 : 0);
})();
