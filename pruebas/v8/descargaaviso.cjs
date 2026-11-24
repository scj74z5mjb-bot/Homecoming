// spec 6v8.70 (arreglo de error; hallazgo de Diseño del 24 nov, /mnt/project-files/diseno/v8-piloto/semana-16nov/aviso/maqueta/descarga.log):
// con el teléfono sin poder guardar (localStorage.setItem lanza), «Descargar respaldo» dice «Archivo listo. Guardalo donde lo encontrés.»
// (backup_done) y no «No se pudo guardar en este teléfono.» (save_fail). El archivo lleva lo que no se guardó.
// Controles: con el guardado sano dice backup_done y guarda la fecha de la copia (bkAt); sin poder guardar, «Agregué» sí avisa save_fail
// (el aviso de un guardado que falla no se pierde fuera de la descarga).
// Por los toques: Progreso › «Agregué» › monto › «Guardar»; Ajustes (engranaje) › «Tus datos» › «Descargar respaldo».
// Datos: falta204/pro.json. Uso, desde pruebas/: CHROME=… NODE_PATH=$(npm root -g) node v8/descargaaviso.cjs   (APP=otra/index.html)
// MUTANTE=1 la capa 96 apagada (window.__v8DescargaAviso = false): tiene que fallar. Sale con 1 si algo falla.
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const BASE = JSON.parse(fs.readFileSync(path.join(__dirname, 'falta204', 'pro.json'), 'utf8'));
const MUT = process.env.MUTANTE || '', KEY = 'homecoming.v7.proto';
const TX = { es: { listo: 'Archivo listo. Guardalo donde lo encontrés.', falla: 'No se pudo guardar en este teléfono.', datos: 'Tus datos' },
             en: { listo: 'File ready. Keep it somewhere you can find it.', falla: "Couldn't save on this phone.", datos: 'Your data' } };
const fallas = []; let casos = 0; const ok = (c, m) => { casos++; if (!c) fallas.push(m); };

async function abrir(br, { W, tema, lang }) {
  const d = JSON.parse(JSON.stringify(BASE)); d.lang = lang; d.theme = tema;
  const ctx = await br.newContext({ viewport: { width: W, height: W === 320 ? 568 : 956 }, colorScheme: tema, serviceWorkers: 'block', reducedMotion: 'reduce', locale: 'es-CR', timezoneId: 'America/Costa_Rica', acceptDownloads: true });
  await ctx.addInitScript(({ v, mut }) => { if (!sessionStorage.getItem('f')) { sessionStorage.setItem('f', '1'); localStorage.clear(); localStorage.setItem('homecoming.v7.proto', v); } if (mut) window.__v8DescargaAviso = false; },
    { v: JSON.stringify(d), mut: MUT === '1' });
  const pg = await ctx.newPage(); pg._err = []; pg.on('pageerror', e => pg._err.push(String(e).slice(0, 200)));
  pg.on('console', m => { if (m.type() === 'error' && !/QuotaExceeded|no se puede guardar/.test(m.text())) pg._err.push(m.text().slice(0, 200)); });
  // sin reloj fijo: con Date.now() quieto, la regla de 6bq.1 («1,5 s sin otro aviso después de save_fail») no se acaba nunca
  await pg.goto('file://' + APP); await pg.waitForTimeout(1300);
  return pg;
}
const romper = pg => pg.evaluate(() => { Storage.prototype.setItem = function () { throw new DOMException('no se puede guardar (prueba)', 'QuotaExceededError'); }; });
const aviso = pg => pg.evaluate(() => { const t = document.getElementById('toast'); return { txt: t ? t.textContent.trim() : '', on: !!t && t.classList.contains('on') }; });
async function agregue(pg) {
  await pg.locator('nav [data-action=tab][data-tab=progress]').first().click(); await pg.waitForTimeout(700);
  await pg.locator('#view [data-action="fund"][data-k="add"]').filter({ visible: true }).first().click(); await pg.waitForTimeout(700);
  await pg.locator('#sheet.open input').first().fill('12000'); await pg.locator('#sheet.open [data-action=fund-save]').click(); await pg.waitForTimeout(400);
}
async function descargar(pg, lang) {
  await pg.waitForTimeout(2200);   // pasa el 1,5 s de save_fail (6bq.1) para que el aviso de la descarga pueda salir
  await pg.locator('[data-action="settings"]').filter({ visible: true }).first().click(); await pg.waitForTimeout(900);
  await pg.locator('.set-scr button:visible').filter({ hasText: TX[lang].datos }).first().click(); await pg.waitForTimeout(800);
  await pg.evaluate(() => { const o = URL.createObjectURL.bind(URL); window.__bl = null; URL.createObjectURL = x => { window.__bl = x; return o(x); }; });
  const [dl] = await Promise.all([pg.waitForEvent('download', { timeout: 8000 }), pg.locator('[data-action=backup]:visible').first().click()]);
  await pg.waitForTimeout(700);
  const txt = await pg.evaluate(() => window.__bl ? window.__bl.text() : null);
  return { nombre: dl.suggestedFilename(), arch: txt ? JSON.parse(txt) : null };
}

(async () => {
  const br = await chromium.launch({ executablePath: process.env.CHROME || undefined });
  for (const W of [440, 320]) for (const tema of ['dark', 'light']) for (const lang of ['es', 'en']) {
    const k = `${W} ${tema} ${lang}`;
    // 1. sin poder guardar: «Agregué» avisa save_fail (control); la descarga dice backup_done y el archivo lleva los 12,000
    let pg = await abrir(br, { W, tema, lang });
    const f0 = await pg.evaluate(() => S.fund.balance); await romper(pg); await agregue(pg);
    const a1 = await aviso(pg); ok(a1.on && a1.txt === TX[lang].falla, `${k}: control, «Agregué» sin guardar dice «${a1.txt}»`);
    const d1 = await descargar(pg, lang), a2 = await aviso(pg);
    ok(a2.on && a2.txt === TX[lang].listo, `${k}: sin poder guardar, la descarga dice «${a2.txt}»`);
    ok(!!d1.arch && d1.arch.fund && d1.arch.fund.balance === f0 + 12000, `${k}: el archivo lleva ${d1.arch && d1.arch.fund && d1.arch.fund.balance}, esperado ${f0 + 12000}`);
    ok(await pg.evaluate(k => JSON.parse(localStorage.getItem(k)).fund.balance, KEY) === f0, `${k}: control, lo guardado no cambió`);
    ok(pg._err.length === 0, `${k}: consola ${pg._err.slice(0, 2).join(' / ')}`);
    await pg.context().close();
    // 2. con el guardado sano: backup_done y la fecha de la copia guardada (como antes)
    pg = await abrir(br, { W, tema, lang });
    await descargar(pg, lang); const a3 = await aviso(pg);
    ok(a3.on && a3.txt === TX[lang].listo, `${k}: con guardado sano dice «${a3.txt}»`);
    ok(await pg.evaluate(k => JSON.parse(localStorage.getItem(k)).bkAt === localISO(), KEY), `${k}: bkAt guardado`);
    ok(pg._err.length === 0, `${k}: consola ${pg._err.slice(0, 2).join(' / ')}`);
    await pg.context().close();
  }
  await br.close();
  console.log(`${casos - fallas.length} de ${casos} comprobaciones pasan` + (MUT ? ` (MUTANTE=${MUT})` : ''));
  fallas.slice(0, 20).forEach(f => console.log(' - ' + f)); process.exit(fallas.length ? 1 : 0);
})().catch(e => { console.log('ERR', String(e && e.stack || e).slice(0, 600)); process.exit(1); });
