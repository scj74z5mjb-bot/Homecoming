// spec 6v8.70 (arreglo de error; hallazgo de Diseño del 24 nov, /mnt/project-files/diseno/v8-piloto/semana-16nov/aviso/maqueta/descarga.log):
// con el teléfono sin poder guardar (localStorage.setItem lanza), «Descargar respaldo» dice «Archivo listo. Guardalo donde lo encontrés.»
// (backup_done) y no «No se pudo guardar en este teléfono.» (save_fail). El archivo lleva lo que no se guardó.
// Controles: con el guardado sano dice backup_done y guarda la fecha de la copia (bkAt); sin poder guardar, «Agregué» sí avisa save_fail
// (el aviso de un guardado que falla no se pierde fuera de la descarga).
// Por los toques: Progreso › «Agregué» › monto › «Guardar»; Ajustes (engranaje) › «Tus datos» › «Descargar respaldo».
// Datos: falta204/pro.json. Uso, desde pruebas/: CHROME=… NODE_PATH=$(npm root -g) node v8/descargaaviso.cjs   (APP=otra/index.html)
// Con la caja de 6v8.75 (P205, capa 99) el aviso tiene dos líneas: la primera sigue siendo save_fail y lo que dice la descarga es la
// segunda (6v8.75 punto 2: «su segunda línea pasa a backup_done»). Sin la caja (window.__v8CajaGuardar = false) es el aviso de una línea.
// MUTANTE=sincaja apaga la caja de 6v8.75 (control: tiene que pasar igual, con el aviso de una línea).
// MUTANTE=1 la capa 96 apagada (window.__v8DescargaAviso = false): tiene que fallar. Sale con 1 si algo falla.
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const BASE = JSON.parse(fs.readFileSync(path.join(__dirname, 'falta204', 'pro.json'), 'utf8'));
const MUT = process.env.MUTANTE || '', KEY = 'homecoming.v7.proto';
const TX = { es: { listo: 'Archivo listo. Guardalo donde lo encontrés.', falla: 'No se pudo guardar en este teléfono.', l2: 'Si cerrás la app ahora, lo que acabás de hacer se pierde.', datos: 'Tus datos' },
             en: { listo: 'File ready. Keep it somewhere you can find it.', falla: "Couldn't save on this phone.", l2: "If you close the app now, you'll lose what you just did.", datos: 'Your data' } };
const fallas = []; let casos = 0; const ok = (c, m) => { casos++; if (!c) fallas.push(m); };

async function abrir(br, { W, tema, lang }) {
  const d = JSON.parse(JSON.stringify(BASE)); d.lang = lang; d.theme = tema;
  const ctx = await br.newContext({ viewport: { width: W, height: W === 320 ? 568 : 956 }, colorScheme: tema, serviceWorkers: 'block', reducedMotion: 'reduce', locale: 'es-CR', timezoneId: 'America/Costa_Rica', acceptDownloads: true });
  await ctx.addInitScript(({ v, mut }) => { if (!sessionStorage.getItem('f')) { sessionStorage.setItem('f', '1'); localStorage.clear(); localStorage.setItem('homecoming.v7.proto', v); } if (mut === '1') window.__v8DescargaAviso = false; if (mut === 'sincaja') window.__v8CajaGuardar = false; },
    { v: JSON.stringify(d), mut: MUT });
  const pg = await ctx.newPage(); pg._err = []; pg.on('pageerror', e => pg._err.push(String(e).slice(0, 200)));
  pg.on('console', m => { if (m.type() === 'error' && !/QuotaExceeded|no se puede guardar/.test(m.text())) pg._err.push(m.text().slice(0, 200)); });
  // sin reloj fijo: con Date.now() quieto, la regla de 6bq.1 («1,5 s sin otro aviso después de save_fail») no se acaba nunca
  await pg.goto('file://' + APP); await pg.waitForTimeout(1300);
  return pg;
}
const romper = pg => pg.evaluate(() => { Storage.prototype.setItem = function () { throw new DOMException('no se puede guardar (prueba)', 'QuotaExceededError'); }; });
// caja de 6v8.75: l1 = la primera línea (el texto de .cg-t sin .cg-2), l2 = .cg-2; sin caja: l1 = todo el aviso, l2 = ''
const aviso = pg => pg.evaluate(() => { const t = document.getElementById('toast'), on = !!t && t.classList.contains('on');
  if (!t) return { txt: '', l1: '', l2: '', caja: false, on };
  const c = t.classList.contains('cg-caja') && t.querySelector('.cg-t'), l2 = c ? (t.querySelector('.cg-2') || {}).textContent || '' : '';
  const l1 = c ? [...c.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent).join('').trim() : t.textContent.trim();
  return { txt: t.textContent.trim(), l1, l2: l2.trim(), caja: !!c, on }; });
const dice = (a, lang, que) => que === 'falla' ? (a.l1 === TX[lang].falla && (!a.caja || a.l2 === TX[lang].l2)) : (a.caja ? a.l2 === TX[lang].listo : a.l1 === TX[lang].listo);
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
    const a1 = await aviso(pg); ok(a1.on && dice(a1, lang, 'falla'), `${k}: control, «Agregué» sin guardar dice «${a1.txt}»`);
    const d1 = await descargar(pg, lang), a2 = await aviso(pg);
    ok(a2.on && dice(a2, lang, 'listo'), `${k}: sin poder guardar, la descarga dice «${a2.txt}»`);
    ok(!!d1.arch && d1.arch.fund && d1.arch.fund.balance === f0 + 12000, `${k}: el archivo lleva ${d1.arch && d1.arch.fund && d1.arch.fund.balance}, esperado ${f0 + 12000}`);
    ok(await pg.evaluate(k => JSON.parse(localStorage.getItem(k)).fund.balance, KEY) === f0, `${k}: control, lo guardado no cambió`);
    ok(pg._err.length === 0, `${k}: consola ${pg._err.slice(0, 2).join(' / ')}`);
    await pg.context().close();
    // 2. con el guardado sano: backup_done y la fecha de la copia guardada (como antes)
    pg = await abrir(br, { W, tema, lang });
    await descargar(pg, lang); const a3 = await aviso(pg);
    ok(a3.on && !a3.caja && dice(a3, lang, 'listo'), `${k}: con guardado sano tiene que decir backup_done sin la caja roja; dice «${a3.txt}»${a3.caja ? ' y sale la caja roja' : ''}`);   // sin caja: Revisión, P205, mutante A8 (30 nov)
    ok(await pg.evaluate(k => JSON.parse(localStorage.getItem(k)).bkAt === localISO(), KEY), `${k}: bkAt guardado`);
    ok(pg._err.length === 0, `${k}: consola ${pg._err.slice(0, 2).join(' / ')}`);
    await pg.context().close();
  }
  await br.close();
  console.log(`${casos - fallas.length} de ${casos} comprobaciones pasan` + (MUT ? ` (MUTANTE=${MUT})` : ''));
  fallas.slice(0, 20).forEach(f => console.log(' - ' + f)); process.exit(fallas.length ? 1 : 0);
})().catch(e => { console.log('ERR', String(e && e.stack || e).slice(0, 600)); process.exit(1); });
