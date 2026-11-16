// D · abrir la app en fechas filosas y en tres zonas horarias. En cada caso: las 4 pestañas y las hojas «Ya pagué» y «Tus cuotas»,
// buscando NaN/undefined/Invalid/Infinity, días imposibles; las filas del mes («toca pagar el N» / «pagado el N»); y el .ics de recordatorios
// (cada DTSTART tiene que ser una fecha real, no antes de hoy).
const { abrir, URL0 } = require('./lib.cjs');
const FECHAS = (process.env.FECHAS || '2026-10-31T10:00,2026-11-30T10:00,2026-12-31T23:30,2027-01-01T00:30,2028-02-29T10:00,2027-02-28T10:00,2026-11-24T08:00').split(',');
const ZONAS = (process.env.ZONAS || 'America/Costa_Rica,UTC,Pacific/Kiritimati').split(',');
const DEMOS = (process.env.DEMOS || 'base,cuotas').split(',');
const MALO = /NaN|undefined|Invalid|Infinity|null\b|\[object/;
(async () => { const out = []; let malos = 0;
  for (const zona of ZONAS) { const { br, pg, errores, listo } = await abrir({ ctx: { timezoneId: zona }, clock: false });
    for (const f of FECHAS) for (const demo of DEMOS) {
      await pg.clock.setFixedTime(new Date(f + ':00-06:00')); // el mismo instante de Costa Rica, visto desde cada zona
      await pg.goto(URL0); await listo(); await pg.evaluate(k => { localStorage.clear(); loadDemo(k); S.toured = true; save(true); }, demo); await pg.reload(); await listo(); await pg.waitForTimeout(900);
      const e0 = errores.length; const r = { zona, f, demo, hoy: await pg.evaluate(() => localISO()), malo: [] };
      for (const tb of ['today', 'debts', 'savings', 'progress']) { await pg.evaluate(tb => document.querySelector('nav [data-action=tab][data-tab=' + tb + ']').click(), tb); await pg.waitForTimeout(700);
        const tx = await pg.evaluate(() => document.querySelector('#view').innerText); const m = tx.match(MALO); if (m) r.malo.push(tb + ': «' + tx.slice(Math.max(0, m.index - 40), m.index + 30).replace(/\s+/g, ' ') + '»'); }
      r.filas = await pg.evaluate(() => monthPayments().map(x => x.d.name + ' ' + (x.paid ? 'pagado ' + x.paid.date : 'toca el ' + dueThisMonth(x.d) + ' (₡' + x.amount + ')')));
      const ics = await pg.evaluate(() => { try { return remindersICS(false) || ''; } catch (e) { return 'ERROR ' + e.message; } });
      const ds = [...ics.matchAll(/DTSTART[^:]*:(\d{8})/g)].map(m => m[1]); const hoy = r.hoy.replace(/-/g, '');
      const raras = ds.filter(d => { const y = +d.slice(0, 4), mo = +d.slice(4, 6), da = +d.slice(6, 8), D = new Date(y, mo - 1, da); return D.getMonth() !== mo - 1 || D.getDate() !== da; });
      r.ics = { n: ds.length, primeras: ds.slice(0, 6), raras, antesDeHoy: ds.filter(d => d < hoy) };
      if (raras.length) r.malo.push('ics con fecha imposible ' + raras.join(','));
      if (ics.startsWith('ERROR')) r.malo.push(ics);
      if (errores.length > e0) r.malo.push('errores ' + errores.slice(e0).join(' | '));
      out.push(r); if (r.malo.length) malos++;
      console.log(zona, f, demo, 'hoy', r.hoy, '| filas', JSON.stringify(r.filas), '| ics', JSON.stringify(r.ics), r.malo.length ? '  <<< ' + r.malo.join('; ') : '');
    }
    await br.close(); }
  require('fs').writeFileSync(__dirname + '/fechas.json', JSON.stringify(out, null, 1)); console.log('casos', out.length, 'con algo', malos); })();
