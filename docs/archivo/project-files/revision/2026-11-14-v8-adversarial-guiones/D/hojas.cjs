// D · con una hoja (o la confirmación) abierta: tema con el dedo donde está el botón, tema por código, atrás, atrás dos veces, recargar,
// dos hojas tocadas en el mismo instante, y doble toque en una fila de «Anotar». Mide: hoja, pila de hojas, candado del body, datos, errores.
const { abrir } = require('./lib.cjs');
const ST = () => { const sh = document.querySelector('#sheet.open'); const g = JSON.parse(localStorage.getItem(KEY) || '{}');
  return { hoja: sh ? (sh.querySelector('h3') || {}).textContent || '(sin título)' : '', pila: typeof SH !== 'undefined' ? SH.length : -1, conf: !!document.querySelector('#confirm.open'), shade: document.querySelector('#shade').classList.contains('open'),
    candado: document.body.style.position || '', tab: window.tab, wiz: (() => { try { return !!wiz; } catch (e) { return 'x'; } })(), theme: document.documentElement.classList.contains('light') ? 'light' : 'dark',
    datos: JSON.stringify({ p: (g.payments || []).length, d: (g.debts || []).map(d => d.balance), f: g.fund, e: g.essentials }).length + ':' + (g.payments || []).length, url: location.href.slice(-12), cuerpo: document.querySelector('#sheetBody').innerHTML.length }; };
(async () => { const { br, pg, errores, ir } = await abrir(); await ir();
  await pg.evaluate(() => { loadDemo('base'); S.toured = true; S.theme = 'auto'; save(true); }); const SNAP = await pg.evaluate(() => JSON.stringify(S));
  const listo = () => pg.waitForFunction(() => typeof render === 'function' && document.querySelector('#view'));
  const base = async (tb) => { await pg.emulateMedia({ colorScheme: 'light' }); if (!pg.url().startsWith('file:')) await pg.goto(require('./lib.cjs').URL0); await pg.evaluate(sn => { localStorage.clear(); localStorage.setItem(KEY, sn); }, SNAP); await pg.reload(); await listo(); await pg.waitForTimeout(600);
    await pg.evaluate(tb => document.querySelector('nav [data-action=tab][data-tab=' + tb + ']').click(), tb); await pg.waitForTimeout(500); };
  const HOJAS = [
    { n: 'Ya pagué', tab: 'today', abre: async () => pg.click('#view .pila [data-action=pay]') },
    { n: 'Anotar', tab: 'today', abre: async () => pg.click('[data-lg-anotar]') },
    { n: 'Hoja de una deuda', tab: 'debts', abre: async () => pg.click('#view [data-action=dhist] >> nth=0') },
    { n: 'Tus gastos básicos', tab: 'savings', abre: async () => pg.evaluate(() => document.querySelector('#view [data-action=ess]').click()) },
    { n: 'Agregué al ahorro', tab: 'progress', abre: async () => pg.click('#view [data-action=fund][data-k=add]') },
    { n: 'Confirmación «Quitar deuda»', tab: 'debts', abre: async () => pg.evaluate(() => { debtRemove(S.debts[0].id); }) },
  ];
  const out = []; let malos = 0;
  for (const h of HOJAS.filter(h => !process.env.SOLO || h.n.includes(process.env.SOLO))) for (const p of ['temaSistema', 'temaCodigo', 'atras', 'atras2', 'recarga']) {
    await base(h.tab); await h.abre(); await pg.waitForTimeout(800); const a = await pg.evaluate(ST); const e0 = errores.length; let nota = '';
    if (p === 'temaSistema') { const dark = await pg.evaluate(() => matchMedia('(prefers-color-scheme:dark)').matches); await pg.emulateMedia({ colorScheme: dark ? 'light' : 'dark' }); nota = 'el teléfono pasó a ' + (dark ? 'claro' : 'oscuro'); }
    if (p === 'temaCodigo') await pg.evaluate(() => document.querySelector('[data-action=theme]').click());
    if (p === 'atras') await pg.evaluate(() => history.back());
    if (p === 'atras2') { await pg.evaluate(() => history.back()); await pg.waitForTimeout(500); await pg.evaluate(() => history.back()).catch(() => {}); }
    if (p === 'recarga') { await pg.reload(); await listo(); }
    await pg.waitForTimeout(1100);
    if (!pg.url().startsWith('file:')) { out.push({ h: h.n, p, salio: pg.url() }); console.log(h.n, '|', p, '| salió de la app a', pg.url()); continue; }
    const b = await pg.evaluate(ST); const mal = [];
    if (p !== 'temaSistema' && p !== 'temaCodigo' && (b.hoja || b.conf)) mal.push('sigue abierta: ' + (b.hoja || 'confirmación'));
    if ((p === 'temaCodigo' || p === 'temaSistema') && (a.hoja !== b.hoja || a.conf !== b.conf)) mal.push('el tema cerró o cambió la hoja: «' + a.hoja + '» → «' + b.hoja + '»');
    if (!b.hoja && !b.conf && b.candado) mal.push('candado del body quedó: ' + b.candado);
    if (!b.hoja && !b.conf && b.shade) mal.push('fondo oscuro quedó');
    if (a.datos !== b.datos) mal.push('cambiaron los datos ' + a.datos + ' → ' + b.datos);
    if (b.wiz) mal.push('abrió Armá tu plan'); if (errores.length > e0) mal.push('errores: ' + errores.slice(e0).join(' | '));
    out.push({ h: h.n, p, a, b, nota, mal }); if (mal.length) malos++;
    console.log(h.n, '|', p, '|', (a.hoja || (a.conf ? 'conf' : '-')) + ' ' + a.theme, '→', (b.hoja || (b.conf ? 'conf' : '-')) + ' ' + b.theme, 'tab', b.tab, nota, mal.length ? '  <<< ' + mal.join('; ') : '');
  }
  // dos hojas a la vez: dos aperturas en el mismo instante (dos dedos)
  const PARES = [['today', '#view .pila [data-action=pay]', '[data-lg-anotar]'], ['savings', '#view [data-action=ess]', '[data-lg-anotar]'], ['debts', '#view [data-action=dhist]', '#view [data-action=dhist]:nth-of-type(2)'], ['progress', '#view [data-action=fund][data-k=add]', '#view [data-action=fund][data-k=use]']];
  for (const [tb, s1, s2] of PARES) { await base(tb); const e0 = errores.length;
    await pg.evaluate(([s1, s2]) => { const L = [...document.querySelectorAll(s1)], M = [...document.querySelectorAll(s2)]; const a = L[0], b = M.find(x => x !== a) || M[0]; a.click(); b.click(); }, [s1, s2]); await pg.waitForTimeout(900);
    const a = await pg.evaluate(ST); await pg.evaluate(() => history.back()); await pg.waitForTimeout(900); const b = await pg.evaluate(ST); await pg.evaluate(() => history.back()).catch(() => {}); await pg.waitForTimeout(900);
    const c = pg.url().startsWith('file:') ? await pg.evaluate(ST) : { salio: pg.url() };
    const mal = []; if (c.hoja || c.conf) mal.push('tras dos atrás sigue: ' + c.hoja); if (!c.hoja && c.candado) mal.push('candado quedó'); if (errores.length > e0) mal.push('errores ' + errores.slice(e0).join(' | '));
    console.log('dos hojas', tb, '| abiertas:', a.hoja, 'pila', a.pila, '| atrás:', b.hoja || '-', 'pila', b.pila, '| atrás otra vez:', c.salio || (c.hoja || '-'), mal.length ? '  <<< ' + mal.join('; ') : ''); out.push({ dos: tb, a, b, c, mal }); if (mal.length) malos++; }
  // doble toque en una fila de Anotar (ir() es asíncrono: cierra, espera 260 ms, cambia de pestaña y toca el botón)
  for (const k of ['pay', 'extra', 'ess', 'add', 'use', 'yearly']) { await base('today'); await pg.click('[data-lg-anotar]'); await pg.waitForTimeout(800); const e0 = errores.length;
    if (!(await pg.locator('#sheet .an-fila[data-an=' + k + ']').count())) { console.log('Anotar', k, 'no sale'); continue; }
    await pg.dblclick('#sheet .an-fila[data-an=' + k + ']'); await pg.waitForTimeout(2500); const b = await pg.evaluate(ST);
    await pg.evaluate(() => history.back()); await pg.waitForTimeout(900); const c = pg.url().startsWith('file:') ? await pg.evaluate(ST) : { salio: pg.url() };
    const mal = []; if (b.pila > 0) mal.push('pila de hojas ' + b.pila + ' (una hoja sobre otra)'); if (c.hoja) mal.push('tras atrás sigue «' + c.hoja + '»'); if (errores.length > e0) mal.push('errores ' + errores.slice(e0).join(' | '));
    console.log('Anotar doble toque', k, '→ hoja', b.hoja, 'pila', b.pila, 'tab', b.tab, '| tras atrás:', c.salio || c.hoja || '-', mal.length ? '  <<< ' + mal.join('; ') : ''); out.push({ anotar: k, b, c, mal }); if (mal.length) malos++; }
  require('fs').writeFileSync(__dirname + '/hojas.json', JSON.stringify(out, null, 1)); console.log('casos', out.length, 'con algo', malos, 'errores', errores.length);
  await br.close(); })();
