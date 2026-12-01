// Prueba del reacomodo de «¿Y si…?». Compara la hoja con la capa contra la hoja de la v8 sin capa (otra página, sin reac.js):
// los mismos datos (rótulo, número y línea chica de cada cajita), la respuesta grande que toca, ningún texto que la app no pinte,
// el deslizador da lo mismo que escribir, nada fuera de la pantalla, toques de 44 y 8 px entre bloques.
// FALLA=1 la capa bota la última fila; FALLA=2 el deslizador escribe 10 % de más; FALLA=3 la grande es siempre la primera cajita; FALLA=4 preguntas de 40 px de alto; FALLA=5 el tope del deslizador se redondea hacia arriba; FALLA=6 la respuesta sube antes que las preguntas.
// Uso: node probar.js   Sale con 1 si algo falla. ANCHOS=440 y ESTADOS=base acortan la corrida.
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const h = require(path.join(__dirname, '..', 'reacomodo-tu-plata', 'h'));
let JS = fs.readFileSync(path.join(__dirname, 'reac.js'), 'utf8'), CSS = fs.readFileSync(path.join(__dirname, 'reac.css'), 'utf8');
const sab = (src, a, b) => { if (!src.includes(a)) throw new Error('sabotaje sin ancla: ' + a); return src.replace(a, b); };
if (process.env.FALLA === '1') JS = sab(JS, 'ds.filter((d, j) => j !== i)', 'ds.filter((d, j) => j !== i).slice(0, -1)');
if (process.env.FALLA === '2') JS = sab(JS, "amtIn(+r.value)", "amtIn(+r.value * 1.1)");
if (process.env.FALLA === '3') JS = sab(JS, "if (i < 0) i = 0;", "i = 0;");
if (process.env.FALLA === '5') JS = sab(JS, 'Math.floor(max / paso) * paso || paso', 'Math.ceil(max / paso) * paso');
if (process.env.FALLA === '6') CSS = sab(CSS, '#sheetBody.ys>#wRes{order:1;', '#sheetBody.ys>#wRes{order:-1;');
if (process.env.FALLA === '4') CSS = sab(CSS, 'min-height:52px;margin:0;padding:8px 12px', 'min-height:40px;margin:0;padding:2px 12px');
const res = {}; const ok = (k, c, d) => { res[k] = res[k] || { bien: 0, de: 0, fallas: [] }; res[k].de++; if (c) res[k].bien++; else if (res[k].fallas.length < 3) res[k].fallas.push(d); };
const MONTOS = { extra: [50000, 300000, 1250000, 99000000], raise: [0, 10, 30], surprise: [100000, 450000, 2900000], job: [null] };
const ALTO = w => w <= 320 ? 568 : w <= 390 ? 844 : 956;
const leer = () => { const wr = document.getElementById('wRes'), T = e => e ? e.textContent.replace(/\s+/g, ' ').trim() : '';
  const caj = [...wr.querySelectorAll('.cajitas .cajita')].map(c => [T(c.querySelector('.eyebrow')), T(c.querySelector('.num')), T(c.querySelector('.sub'))].join(' ¦ '));
  const g = wr.querySelector('.ys-g'), capa = g ? [[T(g.querySelector('.eyebrow')), T(g.querySelector('.ys-n')), T(g.querySelector('.ys-s'))].join(' ¦ ')].concat([...wr.querySelectorAll('.ys-f .runway')].map(r => { const sp = r.querySelector('span'), sub = sp.querySelector('.mx-sub'); const lab = [...sp.childNodes].filter(n => n !== sub).map(n => n.textContent).join('').replace(/\s+/g, ' ').trim(); return [lab, T(r.querySelector('strong')), T(sub)].join(' ¦ '); })) : null;
  const vis = e => { const cs = getComputedStyle(e); return cs.display !== 'none' && cs.visibility !== 'hidden' && e.getClientRects().length > 0; };
  const textos = []; const w = document.createTreeWalker(document.getElementById('sheet'), NodeFilter.SHOW_TEXT); let n; while ((n = w.nextNode())) { const s = n.textContent.replace(/\s+/g, ' ').trim(); if (s && n.parentElement && vis(n.parentElement) && n.parentElement.checkVisibility()) textos.push(s); }
  const W = innerWidth, fuera = [...document.querySelectorAll('#sheet *')].filter(e => vis(e) && e.checkVisibility()).map(e => [e, e.getBoundingClientRect()]).filter(([e, b]) => b.width > 0 && (b.left < -0.5 || b.right > W + 0.5)).map(([e]) => e.className || e.tagName).slice(0, 3);
  const toques = [...document.querySelectorAll('#sheet .chips .chip, #sheet #wAmt, #sheet .ys-rango')].map(e => { const b = e.getBoundingClientRect(); return [e.className || e.id, Math.round(b.width), Math.round(b.height)]; });
  const sb = document.getElementById('sheetBody'), blo = [...sb.children].filter(e => vis(e) && !e.classList.contains('card-art') && e.getBoundingClientRect().height > 0).map(e => { const b = e.getBoundingClientRect(), cs = getComputedStyle(e); return { n: e.id || e.className || e.tagName, top: b.top + parseFloat(cs.paddingTop), bot: b.bottom }; }).sort((a, b) => a.top - b.top);
  const pegados = []; for (let i = 1; i < blo.length; i++) if (blo[i].top - blo[i - 1].bot < 7.5) pegados.push([blo[i - 1].n, blo[i].n, Math.round((blo[i].top - blo[i - 1].bot) * 10) / 10]);
  const yT = e => e ? Math.round(e.getBoundingClientRect().top) : null, orden = { alto: innerHeight, preg: yT(sb.querySelector('.chips')), res: yT(wr), campo: yT(document.getElementById('wAmt')) };
  return { orden, caj, capa, textos, fuera, toques, pegados, sooner: t('wi_sooner'), later: t('wi_later'), valor: document.getElementById('wAmt') ? document.getElementById('wAmt').value : null, rango: (r => r ? { max: +r.max, paso: +r.step, v: +r.value } : null)(document.querySelector('#sheet .ys-rango')) }; };
const pon = async (pg, k, v, porRango) => { await pg.evaluate(k => shWhatIf(k), k); await pg.waitForTimeout(450);
  if (v != null) await pg.evaluate(({ v, porRango }) => { const r = document.querySelector('#sheet .ys-rango'), i = document.getElementById('wAmt'); if (porRango && r) { r.value = v; r.dispatchEvent(new Event('input', { bubbles: true })); } else { i.value = String(v); i.dispatchEvent(new Event('input', { bubbles: true })); } }, { v, porRango });
  await pg.waitForTimeout(350); const d = await pg.evaluate('(' + leer.toString() + ')()'); await pg.evaluate(() => closeSheet(true)); await pg.waitForTimeout(350); return d; };
(async () => { await h.servir(); const br = await chromium.launch(); let errores = 0;
  const ANCHOS = (process.env.ANCHOS || '440,390,320').split(',').map(Number), ESTADOS = (process.env.ESTADOS || 'base,sin-ahorro,sin-deudas,largo,negativo').split(',');
  for (const w of ANCHOS) { const [c0, p0] = await h.nuevo(br, w, ALTO(w), 'v8'); const pags = { sin: p0 };
    for (const prop of ['respuesta-grande', 'respuesta-arriba']) { const [c, p] = await h.nuevo(br, w, ALTO(w), 'v8'); await p.evaluate(x => document.documentElement.setAttribute('data-reac', x), prop); await p.addStyleTag({ content: CSS }); await p.addScriptTag({ content: JS }); pags[prop] = p; }
    for (const st of ESTADOS) { for (const k in pags) { await h.estado(pags[k], st, 'light'); await pags[k].evaluate(() => { tab = 'debts'; render(); }); await pags[k].waitForTimeout(300); }
      const hay = await p0.evaluate(() => moreNobody());
      for (const q of ['extra', 'raise', 'surprise', 'job']) { if (q === 'extra' && hay) continue;
        for (const v of MONTOS[q]) { const A = await pon(p0, q, v, false), id = `${st}·${q}·${v}·${w}`;
          for (const prop of ['respuesta-grande', 'respuesta-arriba']) { await pags[prop].evaluate(q => shWhatIf(q), q); await pags[prop].waitForTimeout(350); const tope = await pags[prop].evaluate(() => { const r = document.querySelector('#sheet .ys-rango'); const o = r ? { max: +r.max, paso: +r.step, debe: S.debts.filter(liveName).reduce((a, d) => a + (+d.balance || 0), 0) } : null; closeSheet(true); return o; }); await pags[prop].waitForTimeout(350);
            const porRango = !!(tope && v != null && v <= tope.max && v % tope.paso === 0); const B = await pon(pags[prop], q, v, porRango), ib = id + '·' + prop + (porRango ? '·deslizador' : '');
            if (prop === 'respuesta-arriba' && q !== 'job') ok('«La respuesta arriba» lleva deslizador', !!B.rango, ib);
            if (prop === 'respuesta-arriba' && q === 'extra' && tope) ok('el deslizador no pasa de lo que se debe', tope.max <= tope.debe + 0.005 || tope.debe < tope.paso, { ib, tope });
            if (prop === 'respuesta-arriba' && B.orden) ok('la pregunta va antes que la respuesta, y el monto después', B.orden.alto < 620 || (B.orden.preg < B.orden.res && (B.orden.campo == null || B.orden.res < B.orden.campo)), { ib, orden: B.orden });
            if (A.caj.length) { ok('los mismos datos que las cajitas de la v8', B.capa && JSON.stringify([...B.capa].sort()) === JSON.stringify([...A.caj].sort()), { ib, v8: A.caj, capa: B.capa });
              const esp = A.caj.find(x => x.startsWith(A.sooner + ' ¦') || x.startsWith(A.later + ' ¦')) || A.caj[0]; ok('la respuesta grande es la que toca', B.capa && B.capa[0] === esp, { ib, esp, hay: B.capa && B.capa[0] }); }
            else ok('sin cajitas en la v8, la capa no inventa respuesta', !B.capa, { ib, capa: B.capa });
            if (porRango) ok('el deslizador da lo mismo que escribir', JSON.stringify(B.caj) === JSON.stringify(A.caj), { ib, v8: A.caj, capa: B.caj, valor: B.valor });
            const setA = new Set(A.textos), nuevos = B.textos.filter(x => !setA.has(x)); ok('ningún texto que la v8 no pinte', nuevos.length === 0, { ib, nuevos: nuevos.slice(0, 4) });
            const faltan = A.textos.filter(x => !new Set(B.textos).has(x)); ok('ningún texto de la v8 se pierde', faltan.length === 0, { ib, faltan: faltan.slice(0, 4) });
            ok('nada fuera de la pantalla', B.fuera.length === 0, { ib, fuera: B.fuera });
            ok('toques de 44 o más', B.toques.every(x => x[1] >= 44 && x[2] >= 44), { ib, toques: B.toques.filter(x => x[1] < 44 || x[2] < 44) });
            ok('8 px o más entre bloques', B.pegados.length === 0, { ib, pegados: B.pegados }); } } } }
    for (const k in pags) { errores += pags[k]._err.length; if (pags[k]._err.length) console.log('ERRORES', w, k, JSON.stringify(pags[k]._err.slice(0, 2)).slice(0, 400)); await pags[k].context().close(); } }
  // el tope con una deuda más chica que dos veces lo que llega y que no es múltiplo del salto (los cinco casos de arriba no traen ninguna así)
  if (!process.env.SIN_TOPE) { const [c, p] = await h.nuevo(br, 440, ALTO(440), 'v8'); await p.evaluate(x => document.documentElement.setAttribute('data-reac', x), 'respuesta-arriba'); await p.addStyleTag({ content: CSS }); await p.addScriptTag({ content: JS });
    for (const bal of [1015920, 333333, 61234, 2899999]) { await h.estado(p, 'base', 'light'); await p.evaluate(bal => { S.debts = S.debts.slice(0, 1); S.debts[0].balance = bal; S.payments = S.payments.filter(x => x.debt === S.debts[0].id); save(true); tab = 'debts'; render(); }, bal); await p.waitForTimeout(300);
      if (await p.evaluate(() => moreNobody())) continue;
      await p.evaluate(() => shWhatIf('extra')); await p.waitForTimeout(450);
      const T = await p.evaluate(() => { const r = document.querySelector('#sheet .ys-rango'); const o = r ? { max: +r.max, paso: +r.step, debe: S.debts.filter(liveName).reduce((a, d) => a + (+d.balance || 0), 0) } : null; closeSheet(true); return o; }); await p.waitForTimeout(300);
      ok('el deslizador no pasa de lo que se debe', !!T && T.max <= T.debe + 0.005, { ib: 'una deuda de ' + bal, tope: T }); }
    errores += p._err.length; await c.close(); }
  await br.close();
  let mal = 0; for (const k in res) { const x = res[k]; if (x.bien !== x.de) mal++; console.log((x.bien === x.de ? 'OK   ' : 'FALLA') + ' ' + k + ': ' + x.bien + ' de ' + x.de + (x.fallas.length ? ' ' + JSON.stringify(x.fallas).slice(0, 700) : '')); }
  console.log('errores de consola: ' + errores); process.exit(mal || errores ? 1 : 0); })();
