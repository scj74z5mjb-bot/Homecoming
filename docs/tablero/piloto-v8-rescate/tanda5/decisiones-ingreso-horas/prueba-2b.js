// Prueba de las cifras de 2B. Puede fallar: sale con 1 si lo que PINTÓ la app en «Como está» no es la regla de hoy (÷ 173 y semana de 40 h),
// o si lo que pinta la capa en «Propuesta» no es la regla propuesta (÷ S.hours y semana de hoursW()), o si la capa no halla dónde pintar (nulo).
// «Como está» se lee del texto de la pantalla antes de tocarla; lo esperado se calcula AQUÍ (en node), no en la capa.
// Sabotajes: MES=174 node prueba-2b.js  (la regla de hoy mal escrita: tiene que fallar en el estado «filo»)
//            SEM=41 node prueba-2b.js   (la semana de hoy mal escrita: tiene que fallar)
//            CAPA=173 node prueba-2b.js (la capa pinta la propuesta con 173 en vez de S.hours: tiene que fallar)
const { chromium } = require('playwright'); const H = require('./h');
const MES = +(process.env.MES || 173), SEM = +(process.env.SEM || 40), CAPA = process.env.CAPA ? +process.env.CAPA : null;
(async () => { await H.servir(); const br = await chromium.launch(); const F = []; const ok = (n, c, d) => { console.log((c ? 'ok    ' : 'FALLA ') + n + ' · ' + JSON.stringify(d)); if (!c) F.push(n); };
  const [ctx, pg] = await H.nuevo(br, 440, 956); await H.capa(pg);
  for (const st of ['marce', 'filo']) {
    await H.estado(pg, st, 'light'); await H.ir(pg, 'today');
    const antes = await pg.evaluate(() => { const c = document.querySelector('#view #hoursCard'); return { texto: c.querySelector('.sub').textContent.trim(), th: +c.querySelector('[data-roll]').dataset.roll, mes: S.hours }; });
    const n0 = +(antes.texto.match(/\d+/) || [NaN])[0];
    ok(st + ' · como está: «' + antes.texto + '» = round(' + antes.th + ' ÷ ' + MES + ')', n0 === Math.round(antes.th / MES), { pintado: n0, esperado: Math.round(antes.th / MES) });
    const r = await pg.evaluate(capa => { if (capa) { const real = S.hours; S.hours = capa; const x = DIH.meses(); S.hours = real; return x; } return DIH.meses(); }, CAPA);
    const n1 = r ? +(r.pintadoDespues.match(/\d+/) || [NaN])[0] : NaN;
    ok(st + ' · propuesta: «' + (r && r.pintadoDespues) + '» = round(' + antes.th + ' ÷ ' + antes.mes + ')', !!r && n1 === Math.round(antes.th / antes.mes), { pintado: n1, esperado: Math.round(antes.th / antes.mes) });
  }
  // la semana: Marce con sus dos pagos anotados por «Ya pagué»
  await H.estado(pg, 'marce', 'light');
  for (const [id, monto] of [['m1', 210000], ['m2', 40000]]) { await pg.evaluate(([id, monto]) => { shPay(id, monto); }, [id, monto]); await pg.waitForTimeout(900); await pg.evaluate(() => document.querySelector('#sheet.open [data-action=pay-confirm]').click()); await pg.waitForTimeout(1500); await pg.evaluate(() => { if (sheetOpen()) closeSheet(true); }); await pg.waitForTimeout(300); }
  await H.ir(pg, 'progress');
  const a = await pg.evaluate(() => ({ h: hoursFloor(), sem: hoursW(), texto: ([...document.querySelectorAll('#view p')].find(x => /\d+\s*h\b/.test(x.textContent)) || { textContent: '' }).textContent.trim() }));
  const f0 = +(a.texto.match(/\d+/) || [NaN])[0];
  ok('como está: «' + a.texto + '» = ' + SEM + ' − ' + a.h, f0 === SEM - a.h, { pintado: f0, esperado: SEM - a.h });
  const s = await pg.evaluate(() => DIH.semana());
  ok('la capa halló la frase de la semana (nulo cuenta como falla)', !!s, s);
  const f1 = s ? +(s.pintadoDespues.match(/\d+/) || [NaN])[0] : NaN;
  ok('propuesta: «' + (s && s.pintadoDespues) + '» = ' + a.sem + ' − ' + a.h, !!s && f1 === a.sem - a.h, { pintado: f1, esperado: a.sem - a.h });
  await br.close(); H.cerrar(); console.log(F.length ? 'FALLAS: ' + F.length : 'todo ok (7 de 7)'); process.exit(F.length ? 1 : 0); })().catch(e => { console.error(e); H.cerrar(); process.exit(2); });
