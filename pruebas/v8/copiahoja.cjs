// v8 · PASE-V8.md nota 3 (spec 6v8.4): de día, la copia de la hoja de abajo (scrCopy, shadow root) usa los colores de noche,
// igual que la hoja oscura. Abre «Lo que debés, deuda por deuda», toca una deuda y compara el punto de color en la hoja y en la copia.
// Sale con 1 si la copia vuelve al tono de día. Control: sin la clase v8-luz la copia TIENE que cambiar de tono (si no, la prueba no mide nada).
const { chromium } = require('playwright'); const path = require('path');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
(async () => { const br = await chromium.launch(); let mal = 0;
  for (const w of [440, 320]) {
    const pg = await (await br.newContext({ viewport: { width: w, height: 900 }, serviceWorkers: 'block' })).newPage();
    await pg.clock.setFixedTime(new Date('2026-11-11T10:00:00-06:00'));
    await pg.goto('file://' + APP); await pg.waitForTimeout(1500);
    await pg.evaluate(() => { loadDemo('base'); S.toured = true; S.theme = 'light'; save(true); applyTheme(); tab = 'debts'; render(); }); await pg.waitForTimeout(400);
    await pg.evaluate(() => shTotal()); await pg.waitForTimeout(1200);
    const punto = () => pg.evaluate(() => { const cp = document.querySelector('.scr-copy'); const r = cp ? cp.shadowRoot : document; const d = r.querySelector('#sheet .ring-dot'); return d ? getComputedStyle(d).backgroundColor : null; });
    const enHoja = await punto();
    await pg.evaluate(() => document.querySelector('#sheet [data-action=dhist]').click()); await pg.waitForTimeout(200);
    const enCopia = await punto();
    await pg.evaluate(() => document.querySelector('.scr-copy').classList.remove('v8-luz')); const control = await punto();
    const ok = enHoja && enCopia === enHoja && control !== enHoja;
    console.log(JSON.stringify({ ancho: w, enHoja, enCopia, control_sin_clase: control, ok }));
    if (!ok) mal++;
  }
  await br.close(); process.exit(mal ? 1 : 0); })();
