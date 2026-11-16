// Par que el autor no cruzó: el .ics que baja «Recordatorios» (archivo real, descargado por la interfaz) contra Progreso «Tu lista», «Tus cuotas» y la hoja de cada compra a cuotas.
// Para cada compra a cuotas: último mes con aviso en el .ics vs el mes en que queda en cero según cada pantalla. Ejemplo «cuotas» y, con PAGO=1, con la cuota de Lentes a medias.
const { abrir, recargar } = require('./rc-lib.cjs'); const fs = require('fs');
const MES = ['ene', 'feb', 'mar', 'abr', 'may', 'jun', 'jul', 'ago', 'set', 'oct', 'nov', 'dic'];
const mesAnio = s => { s = String(s || '').toLowerCase().replace(/setiembre|septiembre|sept/g, 'set').replace(/enero/g,'ene').replace(/febrero/g,'feb').replace(/marzo/g,'mar').replace(/abril/g,'abr').replace(/mayo/g,'may').replace(/junio/g,'jun').replace(/julio/g,'jul').replace(/agosto/g,'ago').replace(/octubre/g,'oct').replace(/noviembre/g,'nov').replace(/diciembre/g,'dic');
  const re = /(ene|feb|mar|abr|may|jun|jul|ago|set|oct|nov|dic)[a-z.]*\s*(?:de\s*)?(\d{4})/g; let m, o = []; while ((m = re.exec(s))) o.push(m[2] + '-' + String(MES.indexOf(m[1]) + 1).padStart(2, '0')); return o; };
(async () => {
  const { br, pg, errs, listo } = await abrir(); const out = {};
  try {
    await pg.evaluate(() => { loadDemo('cuotas'); S.toured = true; save(true); }); await recargar(pg, listo);
    if (process.env.PAGO) { // Lentes a medias por la interfaz
      await pg.click('#view [data-action=month]'); await pg.waitForTimeout(900);
      await pg.click('#payList .mp-row[data-id="k5"] [data-action=mp-pick]'); await pg.waitForTimeout(500);
      await pg.locator('#sheet [data-action=pay]:visible').first().click(); await pg.waitForTimeout(1000);
      await pg.fill('#pTotal', ''); await pg.type('#pTotal', '10000'); await pg.click('#sheet [data-action=pay-confirm]'); await pg.waitForTimeout(1500); await pg.evaluate(() => { try { closeSheet(true); } catch (e) {} });
      await recargar(pg, listo);
    }
    // .ics por la interfaz
    await pg.click('#view [data-action=month]'); await pg.waitForTimeout(900);
    const [dl] = await Promise.all([pg.waitForEvent('download', { timeout: 15000 }), pg.locator('#sheet [data-action=reminders]:visible').first().click()]);
    const p = 'rc-6.ics'; await dl.saveAs(p); const ics = fs.readFileSync(p, 'utf8');
    const evs = ics.split('BEGIN:VEVENT').slice(1).map(b => { const g = k => { const m = b.match(new RegExp('\\n' + k + '[:;]([^\\r\\n]*)')); return m ? m[1] : null; };
      const uid = g('UID'), ds = g('DTSTART'), rr = g('RRULE'), cnt = rr && /COUNT=(\d+)/.test(rr) ? +rr.match(/COUNT=(\d+)/)[1] : (rr ? Infinity : 1);
      const y = +ds.slice(0, 4), mo = +ds.slice(4, 6) - 1; const last = cnt === Infinity ? null : (k => { const yy = y + Math.floor((mo + k) / 12), mm = (mo + k) % 12; return yy + '-' + String(mm + 1).padStart(2, '0'); })(cnt - 1);
      return { id: (uid.match(/homecoming-([^-@]+)/) || [])[1], ds: ds.slice(0, 8), cnt, last, desc: (g('DESCRIPTION') || '').slice(0, 60) }; });
    out.ics = {}; evs.forEach(e => { const o = out.ics[e.id] = out.ics[e.id] || { eventos: [], ultimo: null }; o.eventos.push([e.ds, e.cnt, e.desc]); if (e.last && (!o.ultimo || e.last > o.ultimo)) o.ultimo = e.last; });
    await pg.evaluate(() => { try { closeSheet(true); } catch (e) {} }); await pg.waitForTimeout(800);
    // Progreso › Tu lista
    await pg.click('nav [data-action=tab][data-tab=progress]'); await pg.waitForTimeout(2500);
    out.tuLista = await pg.evaluate(() => [...document.querySelectorAll('#tuLista .tl-row')].filter(r => r.checkVisibility()).map(r => r.innerText.replace(/\s+/g, ' ').trim()));
    // Deudas › Tus cuotas
    await pg.click('nav [data-action=tab][data-tab=debts]'); await pg.waitForTimeout(2000);
    out.bloqueCuotas = await pg.evaluate(() => { const e = document.querySelector('#view .cuo-blk'); return e && e.checkVisibility() ? e.innerText.replace(/\s+/g, ' ').trim() : null; });
    await pg.locator('#view [data-action=cuotas]:visible').first().click(); await pg.waitForTimeout(1500);
    out.tusCuotas = await pg.evaluate(() => [...document.querySelectorAll('#cuoList .row-btn')].map(r => [r.dataset.id, r.innerText.replace(/\s+/g, ' ').trim()]));
    // hoja de cada compra a cuotas
    out.hojas = {};
    for (const id of ['k2', 'k3', 'k4', 'k5']) { await pg.locator(`#cuoList .row-btn[data-id="${id}"]`).first().click(); await pg.waitForTimeout(1500);
      out.hojas[id] = await pg.evaluate(() => document.querySelector('#sheetBody').innerText.replace(/\s+/g, ' ').trim().slice(0, 500));
      await pg.locator('#sheet [data-action=sheet-back]:visible, #sheet [data-action=full-back]:visible').first().click().catch(async () => { await pg.evaluate(() => shCuotas()); }); await pg.waitForTimeout(900);
      if (!(await pg.locator('#cuoList').count())) { await pg.evaluate(() => { closeSheet(true); }); await pg.waitForTimeout(500); await pg.locator('#view [data-action=cuotas]:visible').first().click(); await pg.waitForTimeout(1200); } }
    const nombres = await pg.evaluate(() => Object.fromEntries(S.debts.map(d => [d.id, d.name])));
    out.cruce = Object.keys(nombres).filter(id => /^k[2-5]$/.test(id)).map(id => { const nm = nombres[id]; const tl = out.tuLista.find(r => r.includes(nm));
      return { id, nombre: nm, icsUltimo: out.ics[id] && out.ics[id].ultimo, tuLista: tl ? mesAnio(tl) : null, hoja: mesAnio(out.hojas[id]) }; });
    out.errores = errs; console.log(JSON.stringify(out, null, 1));
  } finally { await br.close(); }
})().catch(e => { console.error(e); process.exit(2); });
