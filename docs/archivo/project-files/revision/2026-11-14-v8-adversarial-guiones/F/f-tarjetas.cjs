// F · prueba 6b: en un iPhone con Safari (sin instalar), ¿cuándo sale la tarjeta de copia («Guardar copia»)?
// Persona que termina el plan el día 0 y abre la app TODOS los días durante 75 días; cada vez que sale una tarjeta toca «Ahora no».
// Variante «guarda»: en la tarjeta de copia toca «Guardar» (baja el respaldo). Spec U3 regla 6: con las dos pendientes sale la de instalar
// y la de copia espera 7 días desde el «Ahora no» de la de instalar. Se anota qué tarjeta sale cada día.
const L = require('./f-lib.cjs'), fs = require('fs');
const UA = 'Mozilla/5.0 (iPhone; CPU iPhone OS 18_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.5 Mobile/15E148 Safari/604.1';
const DIAS = +(process.env.DIAS || 75);
(async () => {
  const srv = await L.server(); const br = await L.chromium.launch(); const out = {};
  for (const ua of ['iphone-safari', 'escritorio']) {
    const ctx = await br.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block', locale: 'es-CR', timezoneId: 'America/Costa_Rica', hasTouch: true, reducedMotion: 'reduce', acceptDownloads: true, userAgent: ua === 'iphone-safari' ? UA : undefined });
    const pg = await ctx.newPage(); const err = []; pg.on('pageerror', e => err.push(e.message));
    const d0 = new Date('2026-11-14T10:00:00-06:00');
    await pg.clock.setFixedTime(d0); await pg.goto(srv.url); await L.listo(pg);
    await pg.evaluate(() => { loadDemo('base'); delete S.demo; delete S.demoSig; S.toured = true; S.nameAsked = true; S.planDone = true; S.bkAt = localISO(); save(true); });
    const linea = [];
    for (let dia = 1; dia <= DIAS; dia++) {
      await pg.clock.setFixedTime(new Date(d0.getTime() + dia * 864e5)); await pg.reload(); await L.listo(pg); await pg.waitForTimeout(250);
      // el aviso del día 1 («k36», sale si el mes pasado una deuda no tuvo pago): «Entendido», como haría la persona
      let k36 = false; if (await pg.$('#view [data-action=k36-ok]')) { k36 = true; await pg.click('#view [data-action=k36-ok]'); await pg.waitForTimeout(300); }
      const c = await pg.evaluate(() => { const b = document.querySelector('#view [data-action=nudge-later]'); return { k: b ? b.dataset.k : null, card: typeof nudgeCard === 'function' ? nudgeCard() : '?', bkDue: bkDue(), bkAt: S.bkAt }; });
      if (c.k) { await pg.click('#view [data-action=nudge-later]'); await pg.waitForTimeout(300); }
      if (k36 && !c.k) c.k = 'k36';
      linea.push(dia + ':' + (c.k || '-'));
    }
    out[ua] = { linea, err: err.slice(0, 3) };
    const prim = k => { const x = linea.find(s => s.endsWith(':' + k)); return x ? +x.split(':')[0] : null; };
    console.log(ua, '| tarjeta de instalar los días', linea.filter(s => s.endsWith(':inst')).map(s => s.split(':')[0]).join(','), '| tarjeta de copia los días', linea.filter(s => s.endsWith(':bk')).map(s => s.split(':')[0]).join(',') || 'NUNCA', '| aviso k36 los días', linea.filter(s => s.endsWith(':k36')).map(s => s.split(':')[0]).join(','), '| primera copia: día', prim('bk'), '| err', err.length);
    await ctx.close();
  }
  fs.writeFileSync(__dirname + '/tarjetas.json', JSON.stringify(out, null, 1)); await br.close(); await srv.close();
})().catch(e => { console.error('FALLA', e); process.exit(1); });
