// Revisión, K165 (spec 6v8.98): corre los escenarios de ref_k165.py por la hoja «Nueva deuda» de la app, como una persona,
// y guarda lo que pasa. No compara: eso lo hace cruzar.py con la referencia y con una corrida base. La app no se cambia;
// la sonda solo envuelve ask() y toast() para anotar cada llamada y las deja hacer lo mismo.
//   MODO=hoy    la app sin K165: lo de hoy (D8) tiene que dar el pago de la referencia apagada.
//   MODO=k165   la app con K165: contesta la pregunta como dice cada escenario (si, no, cerrar = tocar el fondo, escape, atras).
//   APAGADO=1   pone window.__v8PreguntaPago = false antes de que cargue la app (spec 6v8.98, último renglón).
//   ABRIR=boton abre la hoja con el botón «+ Agregar una deuda» de Deudas en todos los escenarios de deuda nueva;
//               sin ABRIR, cada escenario dice cómo (campo «abrir»: «boton» o «consola» = shDebt()); por defecto, la consola.
// Uso (desde pruebas/k6/k165): APP=…/index.html ESCENARIOS=azar.json node comparar.cjs <carpeta> [desde] [hasta]
// PARALELO=3 páginas a la vez. GALERIA= otra carpeta de la galería de la v8. Chromium, 440 × 956, de día, reloj fijo de la galería.
const path = require('path'), fs = require('fs'), crypto = require('crypto');
const G = process.env.GALERIA || path.join(__dirname, '..', '..', 'galeria-v8'); // pruebas/galeria-v8 desde pruebas/k6/k165
const C = require(path.join(G, 'comun.cjs'));
const { chromium } = require('playwright');
const OUT = process.argv[2];
const MODO = process.env.MODO || 'hoy';
const APAGADO = process.env.APAGADO === '1';
const ABRIR = process.env.ABRIR || '';
const PAR = +(process.env.PARALELO || 3);
const base = JSON.parse(fs.readFileSync(path.join(G, 'datos', 'sin-datos.json'), 'utf8')).S;
let esc = JSON.parse(fs.readFileSync(process.env.ESCENARIOS, 'utf8'));
const desde = +(process.argv[3] || 0), hasta = +(process.argv[4] || esc.length);
esc = esc.slice(desde, hasta);
const TIPO = { tarjeta: 'card', prestamo: 'loan', cuotas: 'cuotas' };
const BOTON = { tarjeta: 0, prestamo: 1, cuotas: 2 };
const K165 = /^(Anotaste que pagás|You wrote down that you pay)/;
const BOTONES165 = [['Sí, la incluye', 'No, es aparte'], ['Yes, it does', "No, it's extra"]];

function estado(z) {
  const S = JSON.parse(JSON.stringify(base));
  S.cur = z.moneda; S.lang = z.idioma; S.budget = Number(z.B);
  let onb = false;
  S.debts = z.deudas_antes.map((d, j) => {
    if (d.tipo === 'bienvenida') { onb = true; return { id: 'b' + j, name: 'Todas mis deudas', type: 'loan', onb: true, balance: Number(d.saldo), apr: 20, aprAssumed: true, min: Number(d.minimo), due: 15, ins: 0, color: 0 }; }
    const x = { id: 'a' + j, name: 'Deuda ' + (j + 1), type: TIPO[d.tipo], balance: Number(d.saldo), apr: d.tasa == null ? 0 : Number(d.tasa), min: Number(d.minimo), due: 5 + j, ins: 0, color: j + 1 };
    if (d.budUp) x.budUp = { b0: Number(d.budUp.b0), b1: Number(d.budUp.b1) }; // 6bu.7: el mínimo de esta deuda ya subió el pago
    return x;
  });
  S.onbNo = !onb;
  return S;
}

// como abrir() de comun.cjs, con dos guiones más antes de que cargue la app: el interruptor y las anotaciones
async function abrir(br, datos) {
  const ctx = await br.newContext({ viewport: { width: C.ANCHO, height: C.ALTO }, deviceScaleFactor: 1, locale: 'es-CR', timezoneId: 'America/Costa_Rica',
    serviceWorkers: 'block', reducedMotion: 'reduce', acceptDownloads: false });
  await ctx.addInitScript(({ key, val }) => {
    if (sessionStorage.getItem('__gal')) return; sessionStorage.setItem('__gal', '1');
    try { localStorage.clear(); localStorage.setItem(key, val); } catch (e) {}
  }, { key: C.KEY, val: JSON.stringify(datos) });
  if (APAGADO) await ctx.addInitScript(() => { window.__v8PreguntaPago = false; });
  const pg = await ctx.newPage(); pg._err = [];
  pg.on('console', m => { if (m.type() === 'error') pg._err.push(m.text().slice(0, 300)); });
  pg.on('pageerror', e => pg._err.push(String(e).slice(0, 300)));
  pg.on('dialog', d => d.dismiss().catch(() => {})); ctx.on('page', p => { if (p !== pg) p.close().catch(() => {}); });
  await pg.clock.setFixedTime(new Date(C.RELOJ));
  await pg.goto('file://' + C.APP); await pg.waitForTimeout(1300);
  await pg.evaluate(() => { try { S.theme = 'light'; applyTheme(); render(); } catch (e) {} });
  await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(300);
  return pg;
}

// espera a que la pantalla se quede quieta 400 ms (cuadro, hoja, deudas, pago, avisos), hasta 5 s
async function quieto(pg, max = 5000) {
  const t0 = Date.now(); let ult = null, desdeQ = Date.now();
  while (Date.now() - t0 < max) {
    const s = await pg.evaluate(() => [!!document.querySelector('#confirm.open'), !!document.querySelector('#sheet.open'), (document.getElementById('confirmText') || {}).textContent,
      S.debts.length, S.budget, (window.__toastCalls || []).length, (window.__asks || []).length].join('|'));
    if (s !== ult) { ult = s; desdeQ = Date.now(); } else if (Date.now() - desdeQ >= 400) return true;
    await pg.waitForTimeout(60);
  }
  return false;
}

const foto = () => {
  const ls = {}; for (let i = 0; i < localStorage.length; i++) { const k = localStorage.key(i); ls[k] = localStorage.getItem(k); }
  const ss = {}; for (let i = 0; i < sessionStorage.length; i++) { const k = sessionStorage.key(i); if (k !== '__gal') ss[k] = sessionStorage.getItem(k); } // __gal es de la sonda
  return { S: JSON.parse(JSON.stringify(S)), ls, ss };
};

async function uno(br, z) {
  const abrirCon = z.camino === 'editar' ? 'consola' : (ABRIR || z.abrir || 'consola');
  const r = { id: z.id, camino: z.camino, respuesta: z.respuesta, abrir: abrirCon, nueva: z.nueva, modo: MODO, apagado: APAGADO };
  if (z.esperado) r.esperado = z.esperado;
  if (z.M1_spec != null) r.M1_spec = z.M1_spec;
  const pg = await abrir(br, estado(z));
  try {
    await C.reiniciar(pg, 'debts');
    await pg.evaluate(() => {
      window.__toasts = []; window.__toastCalls = []; window.__asks = [];
      const el = document.getElementById('toast');
      // lo que se ve: cada vez que #toast se prende (clase on) o cambia de texto prendido
      let antes = { on: false, t: '' };
      if (el) new MutationObserver(() => { const on = el.classList.contains('on'), t = (el.textContent || '').trim();
        if (on && t && (!antes.on || t !== antes.t)) window.__toasts.push(t); antes = { on, t }; })
        .observe(el, { childList: true, characterData: true, subtree: true, attributes: true });
      const t0 = window.toast; window.toast = function (m) { window.__toastCalls.push(String(m)); return t0.apply(this, arguments); };
      const a0 = window.ask; window.ask = function (msg, ok, danger, no) { window.__asks.push({ msg: String(msg), ok: String(ok), danger: !!danger, no: no == null ? null : String(no) }); return a0.apply(this, arguments); };
    });
    r.antes = await pg.evaluate(() => {
      const p = document.createElement('div'); p.style.background = 'var(--red)'; document.body.appendChild(p);
      const rojo = getComputedStyle(p).backgroundColor; p.remove();
      return { B: S.budget, M0: mins(), saldos: S.debts.map(d => d.balance), porDeuda: S.debts.map(d => { try { return dueMin(d); } catch (e) { return null; } }), n: S.debts.length,
        Bm: money(S.budget), lang: S.lang, rojo, apagado: window.__v8PreguntaPago === false };
    });
    if (z.camino === 'editar') await pg.evaluate(() => shDebt(S.debts[0].id));
    else if (abrirCon === 'boton') {
      const b = pg.locator('[data-action=edit]:not([data-id]):visible, [data-action=edit][data-id=""]:visible').first(); // «+ Agregar una deuda» lleva data-id vacío
      if (!(await b.count())) throw new Error('no hay botón «+ Agregar una deuda» a la vista en Deudas');
      r.boton = (await b.textContent() || '').trim();
      await b.scrollIntoViewIfNeeded(); await b.click();
    } else await pg.evaluate(() => shDebt());
    await pg.waitForSelector('#sheet.open [data-action=debt-save]', { timeout: 5000 }); await pg.waitForTimeout(C.ESPERA);
    r.hoja = await pg.evaluate(() => ({ abierta: !!document.querySelector('#sheet.open'), boton: !!document.querySelector('#sheet.open [data-action=debt-save]') }));
    const n = z.nueva;
    if (z.camino !== 'editar') { await pg.locator('#sheet.open [data-action=dtype]').nth(BOTON[n.tipo]).click(); await pg.waitForTimeout(250); }
    const vis = await pg.evaluate(() => Object.fromEntries(['dName', 'dBal', 'dApr', 'dMin', 'dLeft', 'dIns', 'dDue'].map(i => { const e = document.getElementById(i); return [i, !!(e && e.checkVisibility())]; })));
    r.vis = vis;
    if (z.camino !== 'editar' && vis.dName) await pg.fill('#dName', 'Nueva ' + z.id);
    if (n.tipo === 'cuotas') {
      if (vis.dMin) await pg.fill('#dMin', String(n.cuota));
      if (vis.dLeft) await pg.fill('#dLeft', String(n.cuotas));
      if (vis.dBal && !vis.dLeft) await pg.fill('#dBal', String(n.saldo));
    } else {
      if (vis.dBal) await pg.fill('#dBal', String(n.saldo));
      if (vis.dApr) await pg.fill('#dApr', n.tasa == null ? '' : String(n.tasa));
      if (vis.dMin) await pg.fill('#dMin', String(n.minimo));
      if (vis.dIns) await pg.fill('#dIns', String(n.poliza || 0));
    }
    if (vis.dDue && z.camino !== 'editar') await pg.selectOption('#dDue', '10');
    await pg.locator('#sheet.open input:visible').last().blur();
    { // la línea de antes: se lee cuando se queda igual 300 ms (hasta 3 s)
      const t0 = Date.now(); let ult = null, desdeQ = Date.now();
      while (Date.now() - t0 < 3000) {
        const v = await pg.evaluate(() => { const e = document.getElementById('dBudNote'); return e ? e.checkVisibility() + '|' + e.textContent : '-'; });
        if (v !== ult) { ult = v; desdeQ = Date.now(); } else if (Date.now() - desdeQ >= 300) break;
        await pg.waitForTimeout(50);
      }
    }
    r.nota = await pg.evaluate(() => { const e = document.getElementById('dBudNote'); return e ? { vis: e.checkVisibility(), txt: (e.textContent || '').trim() } : null; });
    r.campos = await pg.evaluate(() => Object.fromEntries(['dBal', 'dApr', 'dMin', 'dLeft', 'dIns'].map(i => { const e = document.getElementById(i); return [i, e ? e.value : null]; })));
    await pg.locator('#sheet.open [data-action=debt-save]').click();
    r.inquieto = [];
    if (!(await quieto(pg))) r.inquieto.push('después de Guardar');
    r.preguntas = [];
    for (let k = 0; k < 4; k++) {
      const q = await pg.evaluate(() => { const c = document.querySelector('#confirm.open'); if (!c) return null;
        const y = document.getElementById('confirmYes'), no = document.getElementById('confirmNo');
        const cs = e => e ? getComputedStyle(e).backgroundColor : null;
        return { texto: document.getElementById('confirmText').textContent, si: y && y.textContent, no: no && no.textContent, fondoSi: cs(y), fondoNo: cs(no), claseSi: y && y.className, claseNo: no && no.className,
          hojaAbierta: !!document.querySelector('#sheet.open'), nota: (() => { const e = document.getElementById('dBudNote'); return e ? { vis: e.checkVisibility(), txt: (e.textContent || '').trim() } : null; })() }; });
      if (!q) break;
      r.preguntas.push(q);
      const es165 = K165.test(q.texto || '') || BOTONES165.some(([s, n2]) => q.si === s && q.no === n2);
      if (MODO === 'k165' && es165) {
        const a = z.respuesta;
        if (a === 'si') await pg.click('#confirmYes');
        else if (a === 'no') await pg.click('#confirmNo');
        else if (a === 'escape') await pg.keyboard.press('Escape');
        else if (a === 'atras') await pg.evaluate(() => history.back());
        else await pg.mouse.click(8, 8); // cerrar o fondo: un toque en el fondo del cuadro, lejos de la tarjeta
        // un segundo toque en «Guardar» con la pregunta abierta (6v8.19) lo mide otra sonda, no esta
      } else {
        await pg.click('#confirmYes'); // otra pregunta de la app (la tasa de más de 100, el error de dedo): se contesta que sí y se anota
      }
      if (!(await quieto(pg))) r.inquieto.push('después de contestar «' + (q.texto || '').slice(0, 40) + '»');
    }
    r.despues = await pg.evaluate(() => ({ budget: S.budget, M1: mins(), n: S.debts.length, saldos: S.debts.map(d => d.balance), porDeuda: S.debts.map(d => { try { return dueMin(d); } catch (e) { return null; } }),
      hojaAbierta: !!document.querySelector('#sheet.open'), cuadroAbierto: !!document.querySelector('#confirm.open'),
      nueva: S.debts.filter(d => /^Nueva /.test(d.name || '')).map(d => ({ type: d.type, balance: d.balance, apr: d.apr, aprAssumed: !!d.aprAssumed, min: d.min, ins: d.ins, budUp: d.budUp === undefined ? 'no' : d.budUp })),
      onb: S.debts.filter(d => d.onb).map(d => d.balance), toasts: window.__toasts.slice(), toastCalls: window.__toastCalls.slice(), asks: window.__asks.slice(),
      budgetM: money(S.budget), avisoEsperado: t('sh_debt_budget_up', { amount: money(S.budget) }), lang: S.lang,
      toastFin: (() => { const e = document.getElementById('toast'); return e ? { on: e.classList.contains('on'), txt: (e.textContent || '').trim() } : null; })() }));
    r.foto = await pg.evaluate(foto);
    r.errores = pg._err;
  } catch (e) { r.fallo = String(e).slice(0, 300); r.errores = pg._err; }
  await pg.context().close();
  return r;
}

(async () => {
  const br = await chromium.launch(process.env.CHROME ? { executablePath: process.env.CHROME } : {});
  const res = new Array(esc.length);
  let i = 0;
  await Promise.all(Array.from({ length: PAR }, async () => { while (i < esc.length) { const k = i++; res[k] = await uno(br, esc[k]); } }));
  await br.close();
  fs.mkdirSync(OUT, { recursive: true });
  const f = path.join(OUT, `medido-${MODO}${APAGADO ? '-apagado' : ''}${ABRIR ? '-' + ABRIR : ''}-${desde}-${hasta}.json`);
  const md5 = crypto.createHash('md5').update(fs.readFileSync(C.APP)).digest('hex').slice(0, 8);
  const escMd5 = crypto.createHash('md5').update(fs.readFileSync(process.env.ESCENARIOS)).digest('hex').slice(0, 8);
  const sondaMd5 = crypto.createHash('md5').update(fs.readFileSync(__filename)).digest('hex').slice(0, 8);
  fs.writeFileSync(f, JSON.stringify({ app: C.huellaApp(), appMd5: md5, sondaMd5, escenarios: path.basename(process.env.ESCENARIOS), escenariosMd5: escMd5, modo: MODO, apagado: APAGADO, abrir: ABRIR || 'por escenario',
    desde, hasta, total: JSON.parse(fs.readFileSync(process.env.ESCENARIOS, 'utf8')).length, n: res.length, res }, null, 1));
  console.log(f, res.filter(r => r.fallo).length, 'con fallo de la sonda');
})();
