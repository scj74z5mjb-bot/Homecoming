// Votos de Wil del 25 nov (spec 6v8.83 a 6v8.88), por la pantalla, con los datos de la galería (pruebas/galeria-v8/datos, reloj 11 nov 2026):
//  t8  6v8.83 la hoja «Lo básico hasta tu día de pago» cuando no alcanza: arriba «No alcanza por» con la cifra de la franja, debajo «Lo básico: {M}»
//  t5  6v8.84 la deuda de la bienvenida sola: «¿Quitar el total que anotaste al empezar?…», «En total debés …», sin «Te sugiero…»
//  lg  6v8.85 los logros fuera de la beta: sin «Tus logros», sin álbum, sin «Logro nuevo», sin el paso «Tu álbum», S.earned sigue contando
//  t2  6v8.86 «En N deudas» sin las de ₡0; «tocaba pagar el 5» con el día pasado («toca pagar el 15» con el que viene)
//  t3  6v8.87 ¿Y si…? en otra moneda arranca en 600 y 900; el ejemplo «Compras a cuotas» con dos entradas de ahorro que suman el saldo
//  t7  6v8.88 el recorrido de Hoy sin el paso 2 con el mes pagado (4 pasos); con algo por pagar, 5
// Con controles en cada uno (lo que no cambia). ES y EN, 440 de día y de noche. Sale con 1 si algo falla.
// MUTANTE=1..7 apaga un arreglo cada uno y tiene que fallar: 1 t8, 2 t5, 3 logros, 4 t2 (conteo), 5 t2 (tocaba), 6 t3, 7 t7.
const { chromium } = require('playwright');
const fs = require('fs'), os = require('os'), path = require('path');
const G = path.join(__dirname, '../galeria-v8/'); const C = require(G + 'comun.cjs');
const dat = n => { const d = JSON.parse(fs.readFileSync(G + 'datos/' + n + '.json', 'utf8')); return d.S || d; };
const MUT = {
  1: "window.__v8T8NoAlcanza=false", 2: "window.onbSolo=()=>false", 3: "window.__v8Logros=true",
  4: null, 5: "window.dueTxt=(d,k)=>t(k,{day:ordDay(dueThisMonth(d))})", 6: null, 7: "window.__v8Hoy2Pagado=false",
};
const MUTSRC = {
  4: ["(n=>n>1?`<p class=\"money\">${t('debts_hero',{count:n})}</p>`:'')(S.debts.filter(d=>d.balance>.005).length)", "(n=>n>1?`<p class=\"money\">${t('debts_hero',{count:n})}</p>`:'')(S.debts.length)"],
  6: ["(S.cur||'₡')==='₡'?300000:600", "300000"],
};
let APP = C.APP;
const M = process.env.MUTANTE;
if (M && MUTSRC[M]) {
  let src = fs.readFileSync(APP, 'utf8'); const [a, b] = MUTSRC[M];
  if (src.split(a).length !== 2) { console.error('el texto del mutante no aparece una sola vez'); process.exit(2); }
  src = src.replace(a, b);
  const dir = fs.mkdtempSync(path.join(process.env.HC_SCRATCH || os.tmpdir(), 'votos25-')), orig = path.dirname(APP);
  for (const f of fs.readdirSync(orig)) if (f !== 'index.html') fs.symlinkSync(path.join(orig, f), path.join(dir, f));
  fs.writeFileSync(path.join(dir, 'index.html'), src); APP = path.join(dir, 'index.html');
}
if (M) console.log('MUTANTE ' + M);
let bien = 0, total = 0; const malos = [];
const ok = (c, n, d) => { total++; if (c) bien++; else malos.push({ n, d }); };

async function abrir(br, datos, lang, tema) {
  const S0 = JSON.parse(JSON.stringify(datos)); S0.lang = lang;
  const ctx = await br.newContext({ viewport: { width: 440, height: 956 }, locale: 'es-CR', timezoneId: 'America/Costa_Rica', serviceWorkers: 'block', reducedMotion: 'reduce' });
  await ctx.addInitScript(({ key, val, mut }) => {
    if (!sessionStorage.getItem('__v25')) { sessionStorage.setItem('__v25', '1'); try { localStorage.clear(); localStorage.setItem(key, val); } catch (e) {} }
    if (mut) { const f = new Function(mut); window.addEventListener('DOMContentLoaded', () => {}, { once: true }); window.__mut = f; }
  }, { key: C.KEY, val: JSON.stringify(S0), mut: MUT[M] || '' });
  const pg = await ctx.newPage(); pg._err = [];
  pg.on('pageerror', e => pg._err.push(String(e).slice(0, 200)));
  await pg.clock.setFixedTime(new Date(C.RELOJ));
  await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof render === 'function'); await pg.waitForTimeout(900);
  await pg.evaluate(th => { if (window.__mut) window.__mut(); S.theme = th; applyTheme(); render(true); }, tema);
  await pg.waitForTimeout(300);
  return pg;
}
const tabTo = (pg, tb) => pg.evaluate(tb => { const n = document.querySelector('nav [data-action=tab][data-tab=' + tb + ']'); if (n) n.click(); else { tab = tb; render(true); } scrollTo(0, 0); }, tb).then(() => pg.waitForTimeout(500));
const txt = (pg, sel) => pg.evaluate(s => { const e = document.querySelector(s); return e ? e.textContent.trim() : null; }, sel);

(async () => {
  const br = await chromium.launch({ executablePath: process.env.CHROME });
  for (const lang of ['es', 'en']) for (const tema of ['light', 'dark']) {
    const nm = `${lang}/${tema}`, T = (es, en) => lang === 'es' ? es : en;
    // t8 · fila-mayor: Tu plata dice «No alcanza por»
    { const pg = await abrir(br, dat('fila-mayor'), lang, tema); await tabTo(pg, 'savings');
      const franja = await pg.evaluate(() => { const c = document.querySelector('#view #moneyCard'); return c ? { eb: c.querySelector('.eyebrow').textContent.trim(), big: c.querySelector('.big').textContent.trim() } : null; });
      await pg.locator('#view [data-action=ess]').first().click(); await pg.waitForTimeout(700);
      const h = await pg.evaluate(() => { const s = document.querySelector('#sheet.open'); if (!s) return null; const q = x => { const e = s.querySelector(x); return e ? e.textContent.trim() : null; };
        return { rot: q('.p196-rot'), big: q('.tp-num .big'), bas: q('.p196-bas'), dias: q('.tp-num p.money') }; });
      const M0 = await pg.evaluate(() => money(bgState().M));
      ok(franja && franja.eb === T('No alcanza por', 'Short by'), nm + ' t8: control, la franja dice «No alcanza por»', franja);
      ok(h && h.rot === T('No alcanza por', 'Short by') && h.big === franja.big, nm + ' t8: arriba «No alcanza por» con la cifra de la franja', { h, franja });
      ok(h && h.bas === T('Lo básico: ', 'Basics: ') + M0, nm + ' t8: debajo «Lo básico: {M}»', { h, M0 });
      ok(h && /hasta el|until the/.test(h.dias || ''), nm + ' t8: la línea de los días sigue', h);
      ok(pg._err.length === 0, nm + ' t8: sin errores', pg._err); await pg.context().close(); }
    { const pg = await abrir(br, dat('base'), lang, tema); await tabTo(pg, 'savings');
      await pg.locator('#view [data-action=ess]').first().click(); await pg.waitForTimeout(700);
      const h = await pg.evaluate(() => { const s = document.querySelector('#sheet.open'); return s ? { rot: (s.querySelector('.p196-rot') || {}).textContent, bas: !!s.querySelector('.p196-bas') } : null; });
      ok(h && h.rot === T('Te quedan', 'You have left') && !h.bas, nm + ' t8: control, con plata que alcanza sigue «Te quedan» sin la línea', h);
      await pg.context().close(); }
    // t5 · faltan-de-anotar: la deuda de la bienvenida sola
    { const pg = await abrir(br, dat('faltan-de-anotar'), lang, tema); await tabTo(pg, 'debts');
      await pg.evaluate(() => shDebt(S.debts[0].id)); await pg.waitForTimeout(500);
      await pg.locator('#sheet.open [data-action=debt-remove]').click(); await pg.waitForTimeout(500);
      const cf = await txt(pg, '#confirmText');
      ok(cf === T('¿Quitar el total que anotaste al empezar? No anota ningún pago.', 'Remove the total you wrote down at the start? This saves no payment.'), nm + ' t5: la pregunta de «Quitar»', cf);
      await pg.locator('#confirmNo').click(); await pg.waitForTimeout(400);
      await pg.evaluate(() => { closeSheet(true); }); await tabTo(pg, 'today');
      await pg.evaluate(() => shExtra()); await pg.waitForTimeout(500);
      const tip = await pg.evaluate(() => [...document.querySelectorAll('#sheet.open p.hint')].map(p => p.textContent).filter(x => /Te sugiero|I suggest/.test(x)));
      ok(tip.length === 0, nm + ' t5: sin «Te sugiero…» con una sola deuda', tip);
      const inp = pg.locator('#xAmt'); await inp.click(); await inp.pressSequentially('600000', { delay: 20 });
      await pg.locator('#sheet.open button', { hasText: T('De otro lado', 'Somewhere else') }).first().click().catch(() => {});
      await pg.locator('#xBtn').click(); await pg.waitForTimeout(500);
      const pr = await txt(pg, '#xPrev'), bal = await pg.evaluate(() => money(S.debts[0].balance));
      ok(pr === T('En total debés ', 'In total you owe ') + bal + '.', nm + ' t5: más que el saldo, «En total debés …»', { pr, bal });
      ok(!/Todas mis deudas|All my debts/.test(cf + pr), nm + ' t5: el nombre no queda a media frase', { cf, pr });
      ok(pg._err.length === 0, nm + ' t5: sin errores', pg._err); await pg.context().close(); }
    { const pg = await abrir(br, dat('base'), lang, tema); await tabTo(pg, 'debts');
      await pg.evaluate(() => shDebt(S.debts[0].id)); await pg.waitForTimeout(500);
      await pg.locator('#sheet.open [data-action=debt-remove]').click(); await pg.waitForTimeout(500);
      const cf = await txt(pg, '#confirmText'), n0 = await pg.evaluate(() => S.debts[0].name);
      ok(cf === T(`¿Quitar ${n0} de tu plan? No anota ningún pago.`, `Remove ${n0} from your plan? This saves no payment.`), nm + ' t5: control, una deuda propia sigue con su nombre', cf);
      await pg.locator('#confirmNo').click(); await pg.waitForTimeout(300); await pg.evaluate(() => closeSheet(true));
      await pg.evaluate(() => shExtra()); await pg.waitForTimeout(500);
      const tip = await pg.evaluate(() => [...document.querySelectorAll('#sheet.open p.hint')].some(p => /Te sugiero|I suggest/.test(p.textContent)));
      ok(tip, nm + ' t5: control, con varias deudas sigue «Te sugiero…»', tip);
      await pg.context().close(); }
    // logros · base con pagos
    { const pg = await abrir(br, dat('base'), lang, tema); await tabTo(pg, 'progress');
      const p = await pg.evaluate(() => ({ album: document.querySelectorAll('[data-action=album]').length, card: !!document.querySelector('#view #stkCard'), hist: !!document.querySelector('#view #stkCard #paysRow'), row: [...document.querySelectorAll('#view .door')].some(d => /Tus logros|Your achievements/.test(d.textContent)) }));
      ok(p.album === 0 && !p.row, nm + ' logros: Progreso sin «Tus logros» ni la puerta del álbum', p);
      ok(p.card && p.hist, nm + ' logros: «Historial de pagos» queda en la tarjeta de arriba', p);
      const al = await pg.evaluate(() => { shAlbum(); return !!document.querySelector('#sheet.open'); });
      ok(!al, nm + ' logros: el álbum no se abre', al);
      // un pago de verdad por los toques: el logro se cuenta en silencio
      // al abrir, los logros que ya se tenían se cuentan sin aviso
      const g0 = await pg.evaluate(() => ({ earned: [...(S.earned || [])], ok: achievements().filter(a => a.ok).map(a => a.id) }));
      ok(g0.ok.length > 0 && g0.ok.every(x => g0.earned.includes(x)), nm + ' logros: al abrir, S.earned tiene los logros ganados', g0);
      await tabTo(pg, 'today'); const e0 = await pg.evaluate(() => [...(S.earned || [])]);
      await pg.evaluate(() => { const b = document.querySelector('#view [data-action=pay]'); if (b) b.click(); }); await pg.waitForTimeout(600);
      await pg.locator('#sheet.open [data-action=pay-confirm]').first().click().catch(() => {}); await pg.waitForTimeout(900);
      await pg.evaluate(() => { const b = [...document.querySelectorAll('#sheet.open button,#confirm.open button')].find(x => /Sí, era todo|Yes, that was all/.test(x.textContent)); if (b) b.click(); }); await pg.waitForTimeout(1500);
      const r = await pg.evaluate(() => { const e = document.getElementById('toast'); return { earned: [...(S.earned || [])], wait: [...(S.achWait || [])], achOn: !!(e && e.classList.contains('on') && e._ach), tx: e ? e.textContent : '', pagos: S.payments.length }; });
      const nuevos = r.earned.filter(x => !e0.includes(x));
      const okA = await pg.evaluate(() => achievements().filter(a => a.ok).map(a => a.id));
      ok(r.pagos > 5 && okA.every(x => r.earned.includes(x)), nm + ' logros: después del pago, S.earned sigue al día', { nuevos, pagos: r.pagos });
      ok(!r.achOn && !/Logro nuevo|New achievement/.test(r.tx) && r.wait.length === 0, nm + ' logros: sin «Logro nuevo» y la fila de espera vacía', r);
      // el recorrido de Progreso
      await tabTo(pg, 'progress');
      const L = await pg.evaluate(() => TIPS.progress().map(x => ({ sel: x.sel, b: typeof x.b === 'string' ? x.b : '' })));
      ok(!L.some(x => x.sel === '#stkCard'), nm + ' logros: el recorrido de Progreso sin el paso «Tu álbum»', L);
      const b1 = await pg.evaluate(k => t(k), (L[0] || {}).b);
      ok(b1 === T('Las horas que traés de vuelta a casa.', 'The hours you bring back home.'), nm + ' logros: el paso 1 sin la frase del sticker', b1);
      ok(pg._err.length === 0, nm + ' logros: sin errores', pg._err); await pg.context().close(); }
    // t2 · muchas-deudas: «En N deudas» sin la de ₡0
    { const pg = await abrir(br, dat('muchas-deudas'), lang, tema); await tabTo(pg, 'debts');
      const r = await pg.evaluate(() => ({ tx: (document.querySelector('#view #totalCard p.money') || {}).textContent, vivas: S.debts.filter(d => d.balance > .005).length, todas: S.debts.length }));
      const esp = await pg.evaluate(n => t('debts_hero', { count: n }), r.vivas);
      ok(r.todas > r.vivas && r.tx === esp, nm + ' t2: «En N deudas» cuenta solo las que deben', { r, esp });
      await pg.context().close(); }
    // t2 · base: «tocaba pagar el 5» (día 5 ya pasó, sin pagar) y «toca pagar el 15»
    { const pg = await abrir(br, dat('base'), lang, tema); await tabTo(pg, 'debts');
      const filas = await pg.evaluate(() => [...document.querySelectorAll('#view .row, #view .dl-row, #view [data-action=dhist], #view [data-action=debt]')].map(e => e.textContent.replace(/\s+/g, ' ')).filter(x => /pagar|due/.test(x)));
      const pas = T('tocaba pagar el 5', 'was due the 5th'), [vie, vie5] = await pg.evaluate(() => [t('due_on', { day: ordDay(15) }), t('due_on', { day: ordDay(5) })]);
      ok(filas.some(x => x.includes(pas)), nm + ' t2: Deudas dice «tocaba pagar el 5»', filas.slice(0, 6));
      ok(filas.some(x => x.includes(vie)) && !filas.some(x => x.includes(vie5) && !x.includes(pas)), nm + ' t2: control, «toca pagar el 15» y nunca «toca pagar el 5»', filas.slice(0, 6));
      await pg.evaluate(() => { tab = 'today'; render(true); }); await pg.waitForTimeout(300);
      const mp = await pg.evaluate(() => { const b = document.querySelector('#view [data-action=month]'); if (b) b.click(); return !!b; }); await pg.waitForTimeout(600);
      const rows = await pg.evaluate(() => [...document.querySelectorAll('#sheet.open .mp-l small')].map(e => e.textContent.trim()));
      ok(mp && rows.includes(pas) && rows.includes(vie), nm + ' t2: «Pagos de este mes» con «tocaba» y «toca»', rows);
      ok(pg._err.length === 0, nm + ' t2: sin errores', pg._err); await pg.context().close(); }
    // t3 · ¿Y si…? en dólares y en colones
    for (const [dn, ex, su] of [['dolares', '600', '900'], ['base', '300,000', '450,000']]) {
      const pg = await abrir(br, dat(dn), lang, tema);
      const v = await pg.evaluate(() => { const o = {}; for (const k of ['extra', 'surprise']) { shWhatIf ? null : 0; } return o; }).catch(() => ({}));
      const leer = async k => { await pg.evaluate(k => { try { closeSheet(true); } catch (e) {} shWhatIf(k); }, k); await pg.waitForTimeout(500); return pg.evaluate(() => { const f = document.getElementById('wAmt'); return f ? f.value : null; }); };
      const e1 = await leer('extra'), s1 = await leer('surprise');
      ok(e1 === ex && s1 === su, nm + ` t3: ¿Y si…? en ${dn} arranca en ${ex} y ${su}`, { e1, s1 });
      await pg.context().close();
    }
    // t3 · el ejemplo «Compras a cuotas»: entradas que suman el saldo; los demás ejemplos como antes
    { const pg = await abrir(br, dat('base'), lang, tema);
      const r = await pg.evaluate(() => { const o = {}; for (const k of ['cuotas', 'house', 'small', 'cards']) { try { const D = demoData ? demoData(k) : null; o[k] = D ? { n: D.fund.log.length, s: D.fund.log.reduce((a, x) => a + x.amount, 0), b: D.fund.balance, m: D.fund.monthly } : null; } catch (e) { o[k] = String(e); } } return o; }).catch(e => String(e));
      ok(r && r.cuotas && r.cuotas.n === 2 && r.cuotas.s === r.cuotas.b, nm + ' t3: «Compras a cuotas» con dos entradas que suman el ahorro', r);
      ok(r && ['house', 'small', 'cards'].every(k => r[k] && (r[k].m <= 0 || r[k].n === 3)), nm + ' t3: control, los otros ejemplos con sus tres entradas', r);
      await pg.context().close(); }
    // t7 · el recorrido de Hoy con el mes pagado
    for (const pagado of [true, false]) {
      const S0 = dat('base');
      if (pagado) { const ym = C.RELOJ.slice(0, 7); S0.debts.forEach((d, i) => S0.payments.push({ id: 'pm' + i, debt: d.id, date: ym + '-0' + (2 + i), total: d.min * 3, interest: 0, ins: 0 })); }
      const pg = await abrir(br, S0, lang, tema); await tabTo(pg, 'today');
      const r = await pg.evaluate(() => ({ boton: !!document.querySelector('#view .focus-card [data-action=pay]'), pasos: TIPS.today().length, t2: TIPS.today().some(x => x && x.t === 'ct_today2_t') }));
      if (pagado) ok(!r.boton && r.pasos === 4 && !r.t2, nm + ' t7: con el mes pagado, 4 pasos sin el paso 2', r);
      else ok(r.boton && r.pasos === 5 && r.t2, nm + ' t7: control, con algo por pagar, 5 pasos con el paso 2', r);
      await pg.evaluate(() => startTour('today')); await pg.waitForTimeout(800);
      const n = await txt(pg, '#tourN');
      ok(n && n.endsWith(pagado ? '4' : '5'), nm + ` t7: el contador del recorrido dice de ${pagado ? 4 : 5}`, n);
      ok(pg._err.length === 0, nm + ' t7: sin errores', pg._err); await pg.context().close();
    }
  }
  await br.close();
  malos.forEach(m => console.log('FALLA', m.n, JSON.stringify(m.d).slice(0, 300)));
  console.log(`${bien} de ${total}${malos.length ? ' · ' + malos.length + ' fallas' : ''}`);
  process.exitCode = bien === total ? 0 : 1;
})();
