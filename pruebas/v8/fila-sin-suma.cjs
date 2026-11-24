// spec 6v8.80 (punto 5 de la revisión de la v8; Wil 24 nov 22:04Z y 22:25:18Z «démosle antes de la beta»): en Deudas, «El camino a casa», la línea chica de
// cada parada pierde solo la suma («mínimo ₡55,500 + ₡84,500», «cuota … + …», «… + …») o la palabra sola («mínimo», «cuota»); lo demás se queda. La hoja de
// la deuda trae la suma en un bloque «Este mes» con dos filas, solo si su fila la traía. Capa v8/js/74-fila-sin-suma.js.
// Cómo mide: por los toques (Deudas por la barra de abajo; la fila para abrir la hoja). Cada caso se lee dos veces en la misma página: con la capa apagada
// (window.__v8FilaSinSuma = false, «como está») y prendida. Qué es la suma y qué es la palabra sola lo decide el texto de la fila como está contra las
// frases del diccionario (pay_more_*, pay_w_*), no la capa; las cifras del bloque se comparan con las de esa fila y con dueMin() de la app.
// Reglas: ninguna fila prendida trae suma ni palabra sola; los otros pedazos, iguales y en el mismo orden; ninguna fila más alta; sin «·» suelto al final de
// la línea ni colgando al final de un renglón; nada fuera de la pantalla; la hoja con el bloque solo donde la fila traía la suma: título = «Este mes» y el
// monto de la fila, filas = rótulo de «Sus datos» del pago con el primer número y «Lo de más» con el segundo, que suman el monto (±1); dueMin igual al
// primero; el bloque debajo de «Sus datos»; sin bloque donde no; sin errores de consola. Al final exige que algún caso haya tenido suma, palabra sola y bloque.
// Uso (desde pruebas/): NODE_PATH=$(npm root -g) CHROME=… node v8/fila-sin-suma.cjs   (APP=otra/index.html; GRUPO=base,dia,320,ingles; SOLO=texto;
//   MUTANTE=1 deja la capa apagada también en la segunda lectura → tiene que fallar). Sale con 1 si algo falla.
const path = require('path'), fs = require('fs');
const { chromium } = require('playwright');
const C = require(path.join(__dirname, '..', 'galeria-v8', 'comun.cjs'));
const MUT = !!process.env.MUTANTE, SOLO = process.env.SOLO;
const datos = n => JSON.parse(fs.readFileSync(path.join(__dirname, '..', 'galeria-v8', 'datos', n + '.json'), 'utf8')).S;
const pago = (d, total, interes) => s => { const x = s.debts.find(z => z.id === d); x.balance -= (total - interes); s.payments = (s.payments || []).concat([{ id: 'pfs', debt: d, date: '2026-11-05', total, interest: interes, ins: 0 }]); };
const VAR = {
  'pro': ['pro'], 'base': ['base'], 'no-alcanza': ['no-alcanza'], 'muchas-deudas': ['muchas-deudas'], 'cuotas': ['cuotas'], 'dolares': ['dolares'], 'terminadas': ['terminadas'], 'ingles': ['ingles'],
  'hipoteca': ['hipoteca'], 'dos-caminos': ['dos-caminos'], 'faltan-de-anotar': ['faltan-de-anotar'],
  'queda-en-cero': ['pro', s => { s.debts.find(z => z.id === 'd1').balance = 100000; }],
  'pagada': ['pro', pago('d1', 140000, 18600)],
  'pagada-a-medias': ['pro', pago('d1', 55500, 18600)],
  'bienvenida-con-de-mas': ['faltan-de-anotar', s => { s.budget = 80000; }],
  'faltan-con-plan': ['pro', s => { s.debts.push({ id: 'dz', name: 'Faltan de anotar', type: 'loan', onb: true, balance: 300000, apr: 20, aprAssumed: true, min: 30000, due: 15, ins: 0, color: 3 }); }],
};
const GR = {
  base: [Object.keys(VAR).filter(k => k !== 'ingles'), 'dark', 440],
  dia: [['pro', 'queda-en-cero', 'pagada-a-medias', 'faltan-con-plan', 'muchas-deudas'], 'light', 390],
  320: [['pro', 'queda-en-cero', 'faltan-con-plan', 'muchas-deudas', 'cuotas'], 'dark', 320],
  ingles: [['ingles'], 'dark', 440], ingles320: [['ingles'], 'light', 320],
};
// lo que se ve de cada parada
const LEER = () => {
  const L = I18N[S.lang], e = s => String(s).replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  const re = k => new RegExp('^' + e(L[k]).replace(/\\\{(min|more)\\\}/g, '.+') + '$');
  const sumas = ['pay_more_card', 'pay_more_loan', 'pay_more_all'].map(re), solas = [L.pay_w_card, L.pay_w_loan];
  const limpio = s => String(s).replace(/\s+/g, ' ').replace(/\s*·\s*$/, '').trim();
  const tipo = s => sumas.some(r => r.test(s)) ? 'suma' : solas.includes(s) ? 'sola' : 'otro';
  const W = innerWidth;
  return [...document.querySelectorAll('#view .rc-ruta [data-action=dhist]')].filter(x => x.checkVisibility()).map(x => {
    const l = x.querySelector('small.rc-linea-chica'); if (!l) return { id: x.dataset.id, sinLinea: true, altoFila: Math.round(x.getBoundingClientRect().height) };
    // los pedazos, en orden: «Este mes …», cada span.pt y los textos sueltos
    const piezas = []; for (const n of l.childNodes) { if (n.nodeType === 3) { if (n.nodeValue.trim()) piezas.push({ t: limpio(n.nodeValue), mes: false }); continue; }
      if (n.nodeType === 1 && getComputedStyle(n).display !== 'none') piezas.push({ t: limpio(n.innerText), mes: n.classList.contains('rc-este-mes') }); }
    piezas.forEach(p => { p.tipo = p.mes ? 'mes' : tipo(p.t); });
    // «·» suelto: un «·» visible que es lo último de la línea, o que queda al final de su renglón (lo que sigue baja)
    const puntos = [...l.querySelectorAll('.rc-pt, .rc-sep')].filter(p => getComputedStyle(p).display !== 'none' && getComputedStyle(p).visibility !== 'hidden' && !p.classList.contains('rc-sep-fin'));
    const rects = []; const w = document.createTreeWalker(l, NodeFilter.SHOW_TEXT); while (w.nextNode()) { const n = w.currentNode; if (!n.nodeValue.trim()) continue; const pe = n.parentElement; if (pe.closest('[style*="display: none"]') || getComputedStyle(pe).display === 'none' || getComputedStyle(pe).visibility === 'hidden') continue;
      const r = document.createRange(); r.selectNodeContents(n); for (const q of r.getClientRects()) if (q.width) rects.push({ n, top: q.top, right: q.right }); }
    let suelto = null; for (const p of puntos) { const a = p.getBoundingClientRect(); const despues = rects.filter(r => !p.contains(r.n) && (r.top > a.top + a.height / 2 || (Math.abs(r.top - a.top) < a.height / 2 && r.right > a.right + 0.5)));
      const mismo = despues.some(r => Math.abs(r.top - a.top) < a.height / 2); if (!mismo) suelto = p.textContent; }
    const nm = x.querySelector('.rc-nombre'), rb = x.getBoundingClientRect(), rl = l.getBoundingClientRect();
    const mes = (piezas.find(p => p.mes) || {}).t || null;
    return { id: x.dataset.id, nombre: nm ? nm.innerText.trim() : null, piezas, mes, alto: Math.round(rl.height), altoFila: Math.round(rb.height), suelto,
      fuera: rb.right > W + 0.5 || rb.left < -0.5 || rl.right > W + 0.5, cortado: l.scrollWidth > l.clientWidth + 1 };
  });
};
const HOJA = () => {
  const L = I18N[S.lang], sh = document.getElementById('sheet'); const abierta = !!sh && sh.classList.contains('open');
  const T = document.getElementById('dvMesT'), B = document.getElementById('dvMes'), dv = document.querySelector('#sheetBody .dv'), W = innerWidth;
  const fil = B ? [...B.querySelectorAll('.runway')].map(r => ({ rot: (r.querySelector('span') || {}).innerText.trim(), val: (r.querySelector('strong') || {}).innerText.trim() })) : null;
  const R = x => x && x.getBoundingClientRect();
  return { abierta, hay: !!B, titulo: T ? [...T.querySelectorAll('strong')].map(s => s.innerText.trim()) : null, filas: fil,
    debajo: B && dv && T ? R(T).top >= R(dv).bottom - 1 && R(B).top >= R(T).bottom - 1 : null,
    // el historial sigue en su propio bloque, debajo, con su título: el bloque «Este mes» no queda dentro de él (lo vio la foto del 24 nov)
    aparte: B ? !B.closest('.cr-bloque') && !T.closest('.cr-bloque') && (() => { const h = document.getElementById('dhHero'), hs = h && h.closest('.cr-bloque'); return !h || (!!hs && R(hs).top >= R(B).bottom - 1); })() : null,
    fuera: B ? [T, B, ...B.querySelectorAll('.runway')].some(x => R(x).right > W + 0.5 || R(x).left < -0.5) : false,
    estes: L.rc_month_amt.split('{amt}')[0].trim(), rotMin: { card: L.dv_min_card, loan: L.dv_min_loan, onb: L.dv_min_onb }, more: L.row_more };
};
const num = s => { const m = String(s || '').replace(/[^\d.,-]/g, '').replace(/,/g, ''); return m ? parseFloat(m) : NaN; };
(async () => {
  const br = await chromium.launch(process.env.CHROME ? { executablePath: process.env.CHROME } : {});
  let n = 0, mal = 0; const vistos = { suma: 0, sola: 0, bloque: 0, sinBloque: 0 };
  const dice = (id, R, m) => { n++; const f = Object.keys(R).filter(k => !R[k]); if (f.length) { mal++; console.log('FALLA', id, f.join(','), JSON.stringify(m).slice(0, 900)); } };
  for (const g of (process.env.GRUPO || 'base,dia,320,ingles,ingles320').split(',')) {
    const [lista, tema, ancho] = GR[g];
    for (const vn of lista) {
      const id0 = `${vn}-${tema}-${ancho}`; if (SOLO && !id0.includes(SOLO)) continue;
      const S0 = JSON.parse(JSON.stringify(datos(VAR[vn][0]))); if (VAR[vn][1]) VAR[vn][1](S0);
      Object.assign(S0, { toured: true, tips: { today: true, debts: true, money: true, progress: true }, proTour: 0 });
      const pg = await C.abrir(br, { datos: S0, tema }); if (ancho !== 440) await pg.setViewportSize({ width: ancho, height: ancho === 320 ? 568 : 844 });
      const ir = async () => { await pg.click('nav [data-action=tab][data-tab=today]'); await pg.waitForTimeout(700); await pg.click('nav [data-action=tab][data-tab=debts]'); await pg.waitForTimeout(1800); await pg.evaluate(() => document.fonts.ready); };
      try {
        await pg.evaluate(() => { window.__v8FilaSinSuma = false; }); await ir();
        const A = await pg.evaluate(LEER);
        await pg.evaluate(m => { window.__v8FilaSinSuma = !m; }, MUT); await ir();
        const B = await pg.evaluate(LEER);
        const tipos = A.flatMap(f => (f.piezas || []).map(p => p.tipo)); vistos.suma += tipos.filter(t => t === 'suma').length; vistos.sola += tipos.filter(t => t === 'sola').length;
        dice(id0 + ' filas', {
          mismas: A.length === B.length && A.every((f, i) => B[i] && B[i].id === f.id),
          hayFilas: A.length > 0 || vn === 'terminadas',
          sinSuma: B.every(f => !f.piezas || f.piezas.every(p => p.tipo !== 'suma' && p.tipo !== 'sola')),
          conserva: B.every((f, i) => { const a = A[i]; if (!a || !a.piezas || !f.piezas) return !!a && !a.piezas === !f.piezas; return JSON.stringify(f.piezas.map(p => p.t)) === JSON.stringify(a.piezas.filter(p => p.tipo !== 'suma' && p.tipo !== 'sola').map(p => p.t)); }),
          noMasAlta: B.every((f, i) => !A[i] || f.altoFila <= A[i].altoFila + 0.5),
          sinPuntoSuelto: B.every(f => !f.suelto),
          dentro: B.every(f => !f.fuera && !f.cortado),
          consola: pg._err.length === 0,
        }, { A: A.map(f => [f.id, f.piezas && f.piezas.map(p => p.tipo + ':' + p.t), f.altoFila, f.suelto]), B: B.map(f => [f.id, f.piezas && f.piezas.map(p => p.tipo + ':' + p.t), f.altoFila, f.suelto]), err: pg._err.slice(0, 2) });
        // la hoja: cada fila con suma y la primera sin suma
        const conSuma = A.filter(f => f.piezas && f.piezas.some(p => p.tipo === 'suma')), sinS = A.filter(f => f.piezas && !f.piezas.some(p => p.tipo === 'suma')).slice(0, 1);
        for (const f of [...conSuma, ...sinS]) {
          await pg.evaluate(() => scrollTo(0, 0));
          const loc = pg.locator(`#view .rc-ruta [data-action=dhist][data-id="${f.id}"]`); await loc.scrollIntoViewIfNeeded(); await loc.click(); await pg.waitForTimeout(1500);
          const H = await pg.evaluate(HOJA);
          const d = await pg.evaluate(id => { const d = S.debts.find(z => z.id === id); return d ? { tipo: isOnbDebt(d) ? 'onb' : d.type === 'loan' ? 'loan' : 'card', dueMin: dueMin(d) } : null; }, f.id);
          const ps = f.piezas.find(p => p.tipo === 'suma');
          if (ps) { vistos.bloque++;
            const nums = ps.t.split('+').map(num), mes = num(f.mes);
            dice(`${id0} hoja ${f.id}`, {
              abierta: H.abierta, hay: H.hay, debajo: H.debajo === true, aparte: H.aparte === true, dentro: !H.fuera,
              titulo: !!H.titulo && H.titulo[0].toLowerCase() === H.estes.toLowerCase() && num(H.titulo[1]) === mes,
              dosFilas: !!H.filas && H.filas.length === 2,
              rotulos: !!H.filas && !!d && H.filas[0].rot === H.rotMin[d.tipo] && H.filas[1].rot === H.more,
              cifras: !!H.filas && num(H.filas[0].val) === nums[0] && num(H.filas[1].val) === nums[1],
              suman: !!H.filas && Math.abs(num(H.filas[0].val) + num(H.filas[1].val) - mes) <= 1,
              dueMin: !!d && Math.abs(Math.round(d.dueMin) - nums[0]) < 1,
              consola: pg._err.length === 0,
            }, { fila: ps.t, mes: f.mes, H, d });
          } else { vistos.sinBloque++; dice(`${id0} hoja ${f.id} sin bloque`, { abierta: H.abierta, sinBloque: !H.hay, consola: pg._err.length === 0 }, { H }); }
          await pg.evaluate(() => { try { closeSheet(true); } catch (e) {} }); await pg.waitForTimeout(700);
        }
      } catch (e) { n++; mal++; console.log('FALLA', id0, 'no se pudo medir:', String(e.message).split('\n')[0]); }
      await pg.context().close();
    }
  }
  await br.close();
  const vacio = !vistos.suma || !vistos.sola || !vistos.bloque || !vistos.sinBloque; if (vacio && !SOLO) { mal++; console.log('FALLA la prueba no vio todos los tipos', JSON.stringify(vistos)); }
  console.log(`${n - mal} de ${n} casos pasan${MUT ? ' (MUTANTE=1)' : ''} · vistos ${JSON.stringify(vistos)}`); process.exit(mal ? 1 : 0);
})();
