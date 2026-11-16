// Atacante C · «Armá tu plan» (Revisar mi plan) contra lo que ya muestra la app con el mismo estado.
// Para cada semilla: lee Deudas (Tu plan: Al mes, Tus pagos, Lo de más, «Terminás todo», «Este mes» de cada parada) y Progreso (Tu lista: fecha de cada deuda);
// después abre Armá tu plan, pasa los pasos sin tocar nada (Siguiente ×3, elige el mismo orden que ya tenés) y lee el paso 5.
// Uso: NODE_PATH=$(npm root -g) node wizcruce.cjs   (N=60 SEED0=1)
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const APP = process.env.APP || '/home/user/Homecoming/app/index.html', GEN = fs.readFileSync(path.join(__dirname, 'gen.js'), 'utf8');
const N = +(process.env.N || 60), SEED0 = +(process.env.SEED0 || 1);
const money = s => { const m = String(s || '').match(/₡\s?([\d,]+(?:\.\d+)?)/); return m ? +m[1].replace(/,/g, '') : null; };
function meses(s) { if (s == null) return null; s = String(s).toLowerCase(); if (/este mes/.test(s)) return 0;
  const y = s.match(/(\d+)\s*años?/), m = s.match(/(\d+)\s*mes(?:es)?\b/); if (!y && !m) return null; return (y ? +y[1] * 12 : 0) + (m ? +m[1] : 0); }
const MES = ['ene', 'feb', 'mar', 'abr', 'may', 'jun', 'jul', 'ago', 'set', 'oct', 'nov', 'dic'];
const mesAnio = s => { s = String(s || '').toLowerCase().replace(/setiembre|septiembre|sept/g, 'set'); const re = /(ene|feb|mar|abr|may|jun|jul|ago|set|oct|nov|dic)[a-z.]*\s*(?:de\s*)?(\d{4})/g; let m, last = null; while ((m = re.exec(s))) last = m[2] + '-' + String(MES.indexOf(m[1]) + 1).padStart(2, '0'); return last; };
(async () => {
  const br = await chromium.launch(); const ctx = await br.newContext({ viewport: { width: 440, height: 956 }, deviceScaleFactor: 1, serviceWorkers: 'block', reducedMotion: 'reduce', locale: 'es-CR', timezoneId: 'America/Costa_Rica' });
  const pg = await ctx.newPage(); const errs = []; pg.on('pageerror', e => errs.push(e.message)); pg.on('dialog', d => d.dismiss().catch(() => {}));
  await pg.clock.setFixedTime(new Date('2026-11-14T10:00:00-06:00'));
  const listo = () => pg.waitForFunction(() => typeof render === 'function' && typeof loadDemo === 'function', null, { timeout: 30000 });
  const out = { casos: 0, saltados: [], cuentas: {}, dif: [], errores: errs };
  const cmp = (seed, k, a, b, extra) => { out.cuentas[k] = (out.cuentas[k] || 0) + 1; if (a !== b) out.dif.push(Object.assign({ seed, k, a, b }, extra || {})); };
  for (let s = SEED0; s < SEED0 + N; s++) {
    await pg.goto('file://' + APP); await pg.evaluate(() => { try { localStorage.clear(); sessionStorage.clear(); } catch (e) {} }); await pg.goto('about:blank');
    await pg.goto('file://' + APP); await listo(); await pg.evaluate(GEN); const info = await pg.evaluate(sd => window.__gen(sd, { lang: 'es' }), s);
    await pg.goto('about:blank'); await pg.goto('file://' + APP); await listo(); await pg.waitForTimeout(400);
    await pg.click('nav [data-action=tab][data-tab=debts]'); await pg.waitForTimeout(500);
    const D = await pg.evaluate(() => { const T = e => e ? e.innerText.replace(/\s+/g, ' ').trim() : null, q = s => document.querySelector(s);
      const po = q('#planOrder'); let fin = null; if (po) { const c = po.cloneNode(true); c.querySelectorAll('.rc-fuera').forEach(x => x.remove()); fin = c.textContent.replace(/\s+/g, ' ').trim(); }
      return { brk: [...document.querySelectorAll('#planSum .brk-row')].map(r => [T(r.querySelector('span')), T(r.querySelector('strong'))]), fin,
        paradas: [...document.querySelectorAll('#dList .rc-parada')].map(f => ({ name: T(f.querySelector('.rc-nombre') || f.querySelector('.name')), mes: T(f.querySelector('.rc-este-mes strong')) })),
        method: S.method, budget: S.budget }; });
    await pg.click('nav [data-action=tab][data-tab=progress]'); await pg.waitForTimeout(500);
    const P = await pg.evaluate(() => [...document.querySelectorAll('#tuLista .tl-row')].map(r => ({ name: (r.querySelector('.tl-name') || {}).textContent, txt: r.innerText.replace(/\s+/g, ' ') })));
    await pg.click('nav [data-action=tab][data-tab=debts]'); await pg.waitForTimeout(400);
    const abre = await pg.evaluate(() => { const b = document.querySelector('#view [data-action=wiz-open]'); if (!b) return false; b.click(); return true; });
    if (!abre) { out.saltados.push({ s, por: 'sin botón Armá/Revisar' }); continue; }
    await pg.waitForTimeout(600);
    let paso = null, trabado = null;
    for (let i = 0; i < 8; i++) { paso = await pg.evaluate(() => wiz && wiz.step); if (paso >= 4) break;
      const ok = await pg.evaluate(() => { const b = document.querySelector('#view [data-action=wiz-next]'); if (!b) return false; b.click(); return true; }); await pg.waitForTimeout(450);
      if (!ok) { trabado = await pg.evaluate(() => document.querySelector('#view').innerText.slice(0, 200)); break; } }
    if (paso === 4) { const m = D.method; await pg.evaluate(m => { const b = document.querySelector(`#view [data-action=wiz-choose][data-m=${m}]`) || document.querySelector('#view [data-action=wiz-choose]'); if (b) b.click(); }, m); await pg.waitForTimeout(500); }
    const W = await pg.evaluate(() => { const T = e => e ? e.innerText.replace(/\s+/g, ' ').trim() : null, q = s => document.querySelector(s);
      let mpA = null, mpP = null; try { const mp = wizMP(wizAll(), wiz.budget, wiz.method); mpA = mp.reduce((a, x) => a + Math.round(x.amount), 0); mpP = mp.reduce((a, x) => a + (x.part || 0), 0); } catch (e) {}
      return { mpA, mpP, step: wiz && wiz.step, budget: wiz && wiz.budget, method: wiz && wiz.method, ask: !!q('#view [data-action=wiz-pre]'), stats: [...document.querySelectorAll('#view .wz-stat')].map(c => ({ v: T(c.querySelector('.wz-v')), h: T(c.querySelector('.wz-h')) })),
        sum: [...document.querySelectorAll('#wSum .brk-row')].map(r => [T(r.querySelector('span')), T(r.querySelector('strong') || r.querySelector('input'))]),
        rows: [...document.querySelectorAll('#view .wz-rows .wz-row')].map(r => ({ name: (r.querySelector('span').firstChild.textContent || '').trim(), sub: T(r.querySelector('span small')), amt: T(r.querySelector('strong')) })),
        head: T((q('#view .wz-rows') || {}).previousElementSibling), zero: T(q('#view .wz-zero .wz-k')), moves: T(q('#view .wz-zero .wz-moves')), txt: q('#view').innerText.slice(0, 1500) }; });
    if (W.step !== 5 || W.ask || !W.stats.length) { out.saltados.push({ s, por: W.ask ? 'paso 5 pregunta a qué deuda fue un pago' : 'no llegó al paso 5', paso: W.step, trabado, txt: W.txt.slice(0, 160) }); continue; }
    if (Math.round(W.budget) !== Math.round(D.budget) || W.method !== D.method) { out.saltados.push({ s, por: 'el asistente cambió presupuesto u orden', w: [W.budget, W.method], d: [D.budget, D.method], short: info.short, txt: W.txt.slice(0, 300) }); continue; }
    if (process.env.SHOT) await pg.screenshot({ path: path.join(__dirname, process.env.SHOT), fullPage: true });
    out.casos++; if (process.env.DUMP) console.log(JSON.stringify({ info, D, P, W }, null, 1));
    const bk = k => (D.brk.find(r => r[0] && k.test(r[0])) || [])[1], wk = k => (W.sum.find(r => r[0] && k.test(r[0])) || [])[1];
    cmp(s, 'Al mes: paso 5 vs Deudas «Total al mes»', money(W.stats[0].v), money(bk(/total|al mes/i)) ?? money(D.brk.length ? D.brk[D.brk.length - 1][1] : null));
    if (D.brk.length) { cmp(s, '«Tus pagos»/mínimos: paso 5 vs Deudas', money(W.sum[0] && W.sum[0][1]), money(D.brk[0][1]));
      cmp(s, '«Lo de más»: paso 5 vs Deudas', money(wk(/más/i)), money(bk(/más/i))); }
    const nW = meses(W.stats[1] && W.stats[1].h), nD = meses(D.fin);
    if (nW != null && nD != null) cmp(s, 'meses que faltan: paso 5 «Terminás … en N meses» vs Deudas «Terminás todo»', nW, nD, { w: W.stats[1], d: D.fin });
    // la última fecha de Tu lista = el mes en que terminás
    const finL = P.map(r => mesAnio(r.txt)).filter(Boolean).sort().pop(); const finW = mesAnio(W.stats[1] && W.stats[1].v);
    if (finL && finW) cmp(s, 'mes en que terminás: paso 5 vs última fecha de Tu lista', finW, finL);
    // la primera en quedar en cero: su fecha en el paso 5 vs su fila de Tu lista
    if (W.zero) { const r = P.find(x => x.name && W.zero.includes(x.name.trim())); const a = mesAnio(W.zero), b = r ? mesAnio(r.txt) : null;
      if (a && b) cmp(s, 'fecha en que queda en cero la primera: paso 5 vs Tu lista', a, b, { zero: W.zero, lista: r.txt }); }
    // filas «Este mes pagás»: cada deuda vs «Este mes» de su parada en Deudas
    for (const r of W.rows) { const p = D.paradas.find(x => x.name && r.name && r.name === x.name); if (p && p.mes && money(r.amt) != null) cmp(s, '«Este mes» de una deuda: paso 5 vs parada de Deudas', money(r.amt), money(p.mes), { name: p.name, sub: r.sub, parada: p.mes }); }
    const sumRows = W.rows.reduce((a, r) => a + (money(r.amt) || 0), 0); const hm = money(W.head);
    if (hm != null) cmp(s, 'paso 5: «Este mes pagás ₡X» vs suma de sus filas', hm, sumRows, { head: W.head, yaPagadoDeFilasAMedias: W.mpP, explicaDif: Math.round(hm - sumRows) === Math.round(W.mpP || 0), filas: W.rows });
    process.stdout.write('.');
  }
  fs.writeFileSync(path.join(__dirname, 'wizcruce.json'), JSON.stringify(out, null, 1));
  console.log('\ncasos', out.casos, 'saltados', out.saltados.length, 'comparaciones', Object.values(out.cuentas).reduce((a, b) => a + b, 0), 'distintas', out.dif.length, 'errores', errs.length);
  console.log(JSON.stringify(out.cuentas)); out.dif.slice(0, 12).forEach(d => console.log(JSON.stringify(d).slice(0, 500))); out.saltados.slice(0, 6).forEach(d => console.log('SALTO', JSON.stringify(d).slice(0, 300)));
  await br.close();
})();
