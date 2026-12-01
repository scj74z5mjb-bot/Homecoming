// Capturas de la página corregida de «Revisar mi plan paso a paso» (tercera revisión, 14 nov). Uso (desde /home/user, con ruta completa): node cap3.js [escena …]
// Salida: capturas/c3-<nombre>.png, a 440 de ancho, de día, sin marcas. «vieja» es la capa que vio Wil (VIEJA=<ruta>; por defecto el respaldo de las 08:00Z); «nueva», reac.js de esta carpeta; «sin», la v8 de hoy.
// Servidor propio: h.js de esta carpeta (puertos 8191 y 8192). Escenas: gesto sincambio seguir aque notermina camino color bajo forzada cero form recortes
const { chromium } = require('playwright'); const path = require('path'), fs = require('fs');
const h = require(path.join(__dirname, 'h'));
const VIEJA = process.env.VIEJA || '/tmp/claude-0/-home-user/ed6fd163-376d-57e1-9393-593cb13c290f/scratchpad/resp-revisar-0800/reacomodo-revisar/reac.js';
const SOLO = process.argv.slice(2), W = 440, ALTO = 956;
// Mientras corre tanda.sh el servidor es el de la prueba: aquí solo se espera a que esté (lanzar otro y cerrarlo al salir le botaría el servidor a la prueba). SERVIR=1 lanza el propio.
const hayServidor = () => new Promise(r => require('http').get('http://127.0.0.1:' + h.PUERTOS.v8 + '/index.html', s => { s.resume(); r(s.statusCode === 200); }).on('error', () => r(false)));
const espera = async () => { if (process.env.SERVIR) return h.servir(); for (let i = 0; i < 600; i++) { if (await hayServidor()) return; await new Promise(r => setTimeout(r, 500)); } throw new Error('no hay servidor en ' + h.PUERTOS.v8); };
(async () => { await espera(); const br = await chromium.launch(); const sal = n => path.join(__dirname, 'capturas', 'c3-' + n + '.png'); const errores = [];
  const pagina = async (capa, st, prep) => { await espera(); const [ctx, pg] = await h.nuevo(br, W, ALTO, 'v8', { hasTouch: true }); await h.estado(pg, st === 'una' || st === 'dos' ? 'base' : st, 'light'); await h.capa(pg, null);
    if (st === 'dos') await pg.evaluate(() => { loadDemo('split'); S.theme = 'light'; S.toured = true; S.tips = { today: true, debts: true, savings: true, progress: true }; S.swHint = true; save(true); applyTheme(); render(); });
    if (st === 'una') await pg.evaluate(() => { S.debts = S.debts.slice(0, 1); S.payments = S.payments.filter(p => p.debt === S.debts[0].id); save(true); });
    await pg.evaluate(() => { S.debts.forEach(d => { if (/Popular/.test(d.name)) d.name = 'Préstamo personal'; }); save(true); render(); });
    if (prep) { await pg.evaluate(prep); await pg.evaluate(() => { save(true); }); }
    if (capa !== 'sin') { await pg.evaluate(() => document.documentElement.setAttribute('data-reac', 'plan-primero')); await pg.addStyleTag({ content: fs.readFileSync(path.join(__dirname, 'reac.css'), 'utf8') }); await pg.addScriptTag({ content: fs.readFileSync(capa === 'vieja' ? VIEJA : path.join(__dirname, 'reac.js'), 'utf8') }); }
    await pg.evaluate(() => { tab = 'debts'; render(); scrollTo(0, 0); }); await pg.waitForTimeout(500); pg._ctx = ctx; return pg; };
  const fin = async pg => { if (pg._err.length) errores.push(pg._err.slice(0, 2)); await pg._ctx.close(); };
  const abre = async pg => { await pg.evaluate(() => { const b = [...document.querySelectorAll('#view [data-action=wiz-open]')].filter(x => x.getClientRects().length).pop(); b.click(); }); await pg.waitForTimeout(1100); };
  const toca = async (pg, sel) => { await pg.evaluate(s => { const b = document.querySelector(s); if (!b) throw new Error('no hay ' + s); b.click(); }, sel); await pg.waitForTimeout(900); };
  const tap = async (pg, sel) => { const l = pg.locator(sel).first(); await l.scrollIntoViewIfNeeded(); await l.tap(); await pg.waitForTimeout(1300); }; /* toque de verdad: sin el borde de foco del teclado */
  const suelta = pg => pg.evaluate(() => { if (document.activeElement && document.activeElement.blur) document.activeElement.blur(); });
  const dice = async (pg, n) => console.log(n, '· paso', await pg.evaluate(() => (typeof wiz !== 'undefined' && wiz ? wiz.step : null)), '·', (await pg.evaluate(() => (document.querySelector('#confirm.open') || document.querySelector('#view>section.wiz') || document.getElementById('view')).innerText.replace(/\n+/g, ' | ').slice(0, 230))));
  // 'tel': lo que cabe en el teléfono, desde arriba. 'todo': la pantalla entera. [y0, y1]: un trozo, en px de CSS desde arriba de la página.
  const foto = async (pg, n, modo) => { if (modo === 'tel') { await pg.screenshot({ path: sal(n), animations: 'disabled' }); return dice(pg, n); }
    await pg.evaluate(() => scrollTo(0, 0)); const H = await pg.evaluate(() => document.documentElement.scrollHeight); await pg.setViewportSize({ width: W, height: Math.max(ALTO, H) }); await pg.waitForTimeout(300);
    const o = { path: sal(n), animations: 'disabled' }; if (Array.isArray(modo)) o.clip = { x: 0, y: modo[0], width: W, height: modo[1] - modo[0] };
    await pg.screenshot(o); await pg.setViewportSize({ width: W, height: ALTO }); await dice(pg, n + ' alto ' + H + (Array.isArray(modo) ? ' trozo ' + modo.join('-') : '')); };
  const y = (pg, sel, borde) => pg.evaluate(([s, b]) => { const e = [...document.querySelectorAll(s)].filter(x => x.getClientRects().length).pop(); if (!e) throw new Error('no hay ' + s); const r = e.getBoundingClientRect(); return Math.round((b === 'abajo' ? r.bottom : r.top) + scrollY); }, [sel, borde]);
  const ahorro80 = async pg => { await toca(pg, '#view .wz-fund .rv-cambiar'); await pg.fill('#wFund', '80000'); await toca(pg, '#view [data-action=wiz-next]'); };
  const E = {
    // 1. El gesto de atrás con un cambio sin guardar (en Chromium: atrás del navegador)
    gesto: async () => { for (const c of ['vieja', 'nueva']) { const pg = await pagina(c, 'base'); await abre(pg); await ahorro80(pg); await pg.evaluate(() => scrollTo(0, 0)); await tap(pg, '#view h1'); /* un toque de verdad en el título, que no hace nada: así la pregunta no trae el borde de foco del teclado */ await pg.goBack().catch(() => {}); await pg.waitForTimeout(1300); await suelta(pg); /* en Chromium, después de un atrás del navegador, «Seguir aquí» trae el borde de foco del teclado; se le quita el foco para la imagen. Con el gesto del iPhone no está comprobado si aparece */ await foto(pg, 'gesto-' + c, 'tel'); await fin(pg); } },
    // 2. Abrir una deuda y cerrarla con su botón, sin tocar nada
    sincambio: async () => { for (const c of ['vieja', 'nueva']) { const pg = await pagina(c, 'base'); await abre(pg); await toca(pg, '#view .wz-rows [data-action=wiz-edit5]'); await toca(pg, '#view [data-action=wiz-add]'); await foto(pg, 'sincambio-' + c, 'todo'); await fin(pg); } },
    // «Lo de más» abierto, otro monto, el botón de abajo, «Seguir aquí»
    seguir: async () => { for (const c of ['vieja', 'nueva']) { const pg = await pagina(c, 'base'); await abre(pg); await toca(pg, '#view [data-action=wiz-more5]'); await pg.fill('#wMore5', '99000'); await pg.waitForTimeout(300);
      if (c === 'nueva') await foto(pg, 'mas-abierto', 'todo'); await tap(pg, '#view .rv-listo'); if (c === 'nueva') { await pg.evaluate(() => scrollTo(0, 0)); await pg.waitForTimeout(300); await foto(pg, 'mas-pregunta', 'tel'); }
      await tap(pg, '#confirmNo'); await foto(pg, 'seguir-' + c, 'todo'); await fin(pg); } },
    // «¿A qué deuda fue?»: un pago de este mes, de antes del plan, a una deuda que ya no está
    aque: async () => { for (const c of ['vieja', 'nueva']) { const pg = await pagina(c, 'base', () => { S.payments.push({ id: 'pX', debt: 'onbvieja', name: 'Todas mis deudas', date: '2026-11-03', total: 150000, interest: 0, ins: 0, pre: 1 }); }); await abre(pg); await foto(pg, 'aque-' + c, 'todo'); await fin(pg); } },
    // plan que no termina: la tarjeta en ₡9,000,000 al 48 % y el pago en los mínimos
    notermina: async () => { for (const c of ['vieja', 'nueva']) { const pg = await pagina(c, 'base', () => { const d = S.debts[0]; d.balance = 9000000; d.apr = 48; S.budget = S.debts.reduce((a, x) => a + dueMin(x), 0); }); await abre(pg); await foto(pg, 'notermina-' + c, 'tel'); await fin(pg); } },
    // después de elegir el otro camino, «Cambiar» otra vez
    camino: async () => { for (const c of ['vieja', 'nueva']) { const pg = await pagina(c, 'dos'); await abre(pg); await toca(pg, '#view .wz-starts .rv-cambiar'); await pg.evaluate(() => { const b = [...document.querySelectorAll('#view [data-action=wiz-choose]')].find(x => x.dataset.m !== S.method); b.click(); }); await pg.waitForTimeout(900);
      await foto(pg, 'camino-plan-' + c, 'tel'); await toca(pg, '#view .wz-starts .rv-cambiar'); await foto(pg, 'camino-' + c, 'tel'); await fin(pg); } },
    // «¿Salir sin guardar?» como está («Salir» de color, igual que en Ajustes) y con los colores al revés (solo para la imagen: la capa no lo hace)
    color: async () => { const pg = await pagina('nueva', 'base'); await abre(pg); await ahorro80(pg); await pg.evaluate(() => scrollTo(0, 0)); await tap(pg, '#view .onb-back'); await foto(pg, 'color-como', 'tel');
      await pg.evaluate(() => { const s = document.getElementById('confirmYes'), n = document.getElementById('confirmNo'), a = s.className; s.className = n.className; n.className = a; }); await pg.waitForTimeout(300); await foto(pg, 'color-otra', 'tel'); await fin(pg); },
    // el pago guardado por debajo de los pagos del mes
    bajo: async () => { const prep = () => { S.budget = S.debts.reduce((a, x) => a + dueMin(x), 0) - 40000; };
      let pg = await pagina('vieja', 'base', prep); await foto(pg, 'bajo-deudas-antes', 'todo'); await abre(pg); await foto(pg, 'bajo-plan-vieja', 'todo'); await toca(pg, '#view .rv-listo'); await foto(pg, 'bajo-deudas-vieja', 'todo'); await fin(pg);
      pg = await pagina('nueva', 'base', prep); await abre(pg); await foto(pg, 'bajo-plan-nueva', 'todo'); await toca(pg, '#view [data-action=wiz-finish]'); await pg.waitForTimeout(3500); await foto(pg, 'bajo-deudas-nueva', 'todo'); await fin(pg); },
    // con una sola deuda, agregar otra hace aparecer la elección de camino
    forzada: async () => { const pg = await pagina('nueva', 'una'); await abre(pg); await toca(pg, '#view .wz-rows + .rv-add'); await pg.fill('#wName', 'Tarjeta dos'); await pg.fill('#wBal', '500000'); await pg.fill('#wApr', '30'); await pg.fill('#wMin', '25000'); await pg.fill('#wDue', '15'); await suelta(pg);
      await toca(pg, '#view [data-action=wiz-next]'); await foto(pg, 'forzada-eleccion', 'tel'); await toca(pg, '#view .onb-back'); await foto(pg, 'forzada-vuelve', 'todo'); await fin(pg); },
    // sin ahorro: el resumen de la v8 de hoy (no trae la fila)
    cero: async () => { const pg = await pagina('sin', 'sin-ahorro'); await abre(pg); for (let i = 0; i < 8; i++) { const st = await pg.evaluate(() => wiz ? wiz.step : null); if (st === 5 || st == null) break; await pg.evaluate(() => { const c = document.querySelector('.wiz [data-action=wiz-choose]'); if (wiz.step === 4 && c) c.click(); else wizNext(); }); await pg.waitForTimeout(500); }
      await foto(pg, 'cero-como', 'todo'); await fin(pg); },
    // el formulario de una deuda con el saldo cambiado, y la pregunta del ahorro con otro monto
    form: async () => { const pg = await pagina('nueva', 'base'); await abre(pg); await toca(pg, '#view .wz-rows [data-action=wiz-edit5]'); await pg.fill('#wBal', '500000'); await suelta(pg); await foto(pg, 'form-saldo', [0, (await y(pg, '#wBal', 'abajo')) + 40]);
      await toca(pg, '#view [data-action=wiz-cancel-edit]'); await toca(pg, '#view .wz-fund .rv-cambiar'); await pg.fill('#wFund', '80000'); await suelta(pg); await foto(pg, 'ahorro-80', [0, (await y(pg, '#view [data-action=wiz-next]', 'abajo')) + 28]); await fin(pg); },
    // trozos limpios: los botones del formulario de una deuda y la pregunta del ahorro, con la capa vieja y con la nueva
    recortes: async () => { for (const c of ['vieja', 'nueva']) { const pg = await pagina(c, 'base'); await abre(pg); await toca(pg, '#view .wz-rows [data-action=wiz-edit5]');
      await foto(pg, 'volver-' + c, [(await y(pg, '#wMin', 'arriba')) - 44, (await y(pg, '#view [data-action=wiz-cancel-edit]', 'abajo')) + 20]); await toca(pg, '#view [data-action=wiz-cancel-edit]');
      await toca(pg, '#view .wz-fund .rv-cambiar'); await suelta(pg); await foto(pg, 'paso-' + c, [0, (await y(pg, '#view [data-action=wiz-next]', 'abajo')) + 28]); await fin(pg); } },
  };
  for (const n of Object.keys(E)) { if (SOLO.length && !SOLO.includes(n)) continue; let bien = false; for (let i = 0; i < 3 && !bien; i++) { try { await E[n](); bien = true; } catch (e) { console.log('ERROR en', n, 'intento', i + 1, String(e).slice(0, 300)); } } if (!bien) errores.push(n); }
  console.log('errores', errores.length, JSON.stringify(errores).slice(0, 400)); await br.close(); process.exit(0); })();
