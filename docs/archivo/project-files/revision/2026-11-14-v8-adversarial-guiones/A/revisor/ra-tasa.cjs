// Revisor A · A3 y A4 por un camino real: bienvenida completa por la interfaz, luego Deudas → «Agregar una deuda».
// No usa lib.cjs del autor. Solo lee la app (file://).
const { chromium } = require('playwright');
const APP = 'file:///home/user/Homecoming/app/index.html';
const W = +(process.env.W || 390), H = +(process.env.H || 844);
(async () => {
  const br = await chromium.launch(); const out = {};
  try {
    const ctx = await br.newContext({ viewport: { width: W, height: H }, serviceWorkers: 'block', reducedMotion: 'reduce', locale: 'es-CR', timezoneId: 'America/Costa_Rica' });
    const pg = await ctx.newPage(); const errs = [];
    pg.on('pageerror', e => errs.push(e.message.slice(0, 160))); pg.on('console', m => { if (m.type() === 'error') errs.push('c:' + m.text().slice(0, 160)); });
    await pg.clock.setFixedTime(new Date('2026-11-14T10:00:00-06:00'));
    const ready = () => pg.waitForFunction(() => typeof render === 'function' && typeof onbStep !== 'undefined', null, { timeout: 30000 });
    await pg.goto(APP); await ready(); await pg.evaluate(() => localStorage.clear()); await pg.goto('about:blank'); await pg.goto(APP); await ready(); await pg.waitForTimeout(600);
    const tap = async sel => { const ok = await pg.evaluate(s => { const b = [...document.querySelectorAll(s)].find(b => b.checkVisibility()); if (b) b.click(); return !!b; }, sel); await pg.waitForTimeout(400); return ok; };
    const next = () => tap('[data-action=onb-next]');
    // Bienvenida por la interfaz
    await next(); await pg.fill('#onbName', 'Prueba'); await next();
    await pg.fill('#onbIn', '2000000'); await next(); if (await pg.evaluate(() => onbStep) === 2) await next();
    await pg.fill('#onbIn', '80000'); await next(); if (await pg.evaluate(() => onbStep) === 3) await next();
    await pg.fill('#onbIn', '500000'); await pg.fill('#onbDay', '15'); await next(); if (await pg.evaluate(() => onbStep) === 4) await next();
    await tap('[data-action=onb-hw][data-h="40"]'); await next(); await pg.waitForTimeout(2500);
    await tap('[data-action=th-sig]'); await pg.waitForTimeout(1300); await tap('[data-action=onb-finish]'); await pg.waitForTimeout(1500);
    const estado = async etq => pg.evaluate(etq => {
      const r = simulate(S.debts, S.budget, S.method); const v = document.querySelector('#view').innerText;
      return { etq, deudas: S.debts.map(d => ({ name: d.name, type: d.type, bal: d.balance, apr: d.apr, unk: !!d.aprUnknown, assumed: !!d.aprAssumed, onb: !!d.onb, min: d.min })),
        budget: S.budget, meses: r.months, intereses: Math.round(r.interest), termina: (v.match(/Terminás[^\n]*/) || [''])[0], supuse: (v.match(/Supuse[^\n]*/) || [''])[0], maximoLegal: /máximo legal/.test(v), revisaTasa: /Revisá una tasa/.test(document.body.innerText) };
    }, etq);
    const goTab = async t => { await pg.evaluate(t => { try { closeSheet(true); } catch (e) {} document.querySelector('nav [data-action=tab][data-tab=' + t + ']').click(); }, t); await pg.waitForTimeout(500); };
    await tap('[data-action=tour-skip]'); out.tourSaltado = true; await goTab('debts'); out.trasBienvenida = await estado('tras bienvenida');
    await goTab('today'); out.hoyTrasBienvenida = await pg.evaluate(() => (document.querySelector('#view').innerText.match(/Supuse[^\n]*/) || [''])[0]);
    const snap = await pg.evaluate(() => JSON.stringify(Object.entries(localStorage)));
    const restore = async () => { await pg.evaluate(s => { localStorage.clear(); for (const [a, b] of JSON.parse(s)) localStorage.setItem(a, b); }, snap); await pg.goto('about:blank'); await pg.goto(APP); await ready(); await pg.waitForTimeout(700); await goTab('debts'); };
    // Botón visible «Agregar una deuda» en Deudas
    const abrirAgregar = async () => {
      const info = await pg.evaluate(() => { const b = [...document.querySelectorAll('#view [data-action=edit]')].filter(e => !e.dataset.id && e.checkVisibility() && /Agregar una deuda/i.test(e.textContent)); if (b[0]) b[0].click(); return b.map(e => e.textContent.trim().slice(0, 40) + ' [' + e.dataset.action + ']'); });
      await pg.waitForSelector('#sheet.open #dName', { timeout: 5000 }).catch(() => {}); return info;
    };
    await goTab('debts'); out.botonAgregar = await abrirAgregar();
    out.hoja = await pg.evaluate(() => { const s = document.querySelector('#sheet.open'); if (!s) return null; const a = $('dApr'); return { titulo: s.querySelector('h3').textContent, campos: [...s.querySelectorAll('input')].filter(i => i.checkVisibility()).map(i => i.id + (i.required ? '*' : '') + (i.placeholder ? '(' + i.placeholder + ')' : '')), noLaSe: /No la sé/.test(s.innerText), dondeLaEncuentro: /encuentro/i.test(s.innerText), aprValor: a && a.value, aprLabel: a && a.labels[0] && a.labels[0].textContent }; });
        // A3: tasa en blanco
    await tap('#sheet [data-action=dtype][data-v=card]');
    await pg.fill('#dName', 'BAC'); await pg.fill('#dBal', '2000000'); await pg.fill('#dMin', '80000'); await pg.fill('#dDue', '10');
    await tap('#sheet [data-action=debt-save]'); await pg.waitForTimeout(800);
    out.hojaSigueAbierta = await pg.evaluate(() => !!document.querySelector('#sheet.open'));
    out.errVisible = await pg.evaluate(() => ($('dErr') && $('dErr').checkVisibility()) ? $('dErr').textContent : '');
    await goTab('debts'); out.trasAgregarSinTasa = await estado('tras agregar BAC sin tasa');
    // ¿qué ve en la hoja de la deuda?
    await pg.evaluate(() => { const id = S.debts.find(d => d.name === 'BAC').id; const e = [...document.querySelectorAll('#view [data-id]')].find(x => x.dataset.id === id && x.checkVisibility()); if (e) e.click(); }).catch(() => {});
    await pg.waitForTimeout(800);
    out.hojaDeLaDeuda = await pg.evaluate(() => { const s = document.querySelector('#sheet.open'); return s ? s.innerText.replace(/\s+/g, ' ').slice(0, 400) : null; });
    await goTab('today'); out.hoyTexto = await pg.evaluate(() => ({ supuse: (document.querySelector('#view').innerText.match(/Supuse[^\n]*/) || [''])[0], revisa: /Revisá una tasa/.test(document.querySelector('#view').innerText) }));
    await pg.reload(); await ready(); await pg.waitForTimeout(700); await goTab('debts'); out.trasRecargar = await estado('tras recargar');
    // A4: Guardar sin escribir nada
    await restore(); await abrirAgregar(); await tap('#sheet [data-action=debt-save]'); await pg.waitForTimeout(800);
    out.A4 = { hojaAbierta: await pg.evaluate(() => !!document.querySelector('#sheet.open')), err: await pg.evaluate(() => ($('dErr') && $('dErr').checkVisibility()) ? $('dErr').textContent : '') };
    await goTab('debts'); out.A4.estado = await estado('A4 vacío');
    out.A4.fila = await pg.evaluate(() => (document.querySelector('#view').innerText.match(/Nueva deuda[^\n]*\n?[^\n]*/) || [''])[0]);
    out.errores = errs; await ctx.close();
  } finally { await br.close(); }
  console.log(JSON.stringify(out, null, 1));
})();
