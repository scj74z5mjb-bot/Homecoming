// Saca todas las capturas crudas (capturas/c-*.png, alto completo) y escribe posiciones.json con los recortes y las comprobaciones.
// node capturas.js   (HC_SCRATCH puesto). Reloj fijo 11 nov 2026 10:00 CR. Chromium; no comprobado en iPhone ni en Safari.
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'); const H = require('./h');
const C = path.join(__dirname, 'capturas'); const POS = {}; const FALLAS = [];
(async () => { await H.servir(); const br = await chromium.launch(); let ctx, pg, W;
  const abrir = async (w, conCamino) => { W = w; [ctx, pg] = await H.nuevo(br, w, 956); await H.capa(pg, conCamino); };
  // guarda la captura a alto completo; mide: algo fuera de pantalla, controles nuevos de menos de 44 px, y dónde cae cada bloque (para recortar)
  const foto = async (n, marcas) => {
    await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(350);
    const h = await pg.evaluate(() => document.documentElement.scrollHeight); await pg.setViewportSize({ width: W, height: Math.max(956, h) }); await pg.waitForTimeout(350);
    await pg.evaluate(() => window.scrollTo(0, 0));
    const m = await pg.evaluate(([W, marcas]) => {
      const vis = e => { const r = e.getBoundingClientRect(), cs = getComputedStyle(e); return r.width > 0 && r.height > 0 && cs.visibility !== 'hidden' && cs.display !== 'none'; };
      const fuera = [...document.querySelectorAll('#view *')].filter(e => vis(e) && !e.closest('.rc-fuera,.bz-escena,[aria-hidden=true]')).filter(e => { const r = e.getBoundingClientRect(); return r.right > W + .5 || r.left < -.5; }).map(e => e.tagName + '.' + e.className).slice(0, 5);
      const chicos = [...document.querySelectorAll('.dih-seg button,#dihDia,#dihSinW')].filter(vis).map(e => { const r = e.getBoundingClientRect(); return [e.id || e.textContent, Math.round(r.width), Math.round(r.height)]; }).filter(x => x[2] < 44 || x[1] < 44);
      const pos = {}; for (const k in (marcas || {})) { const e = document.querySelector(marcas[k]); if (e) { const r = e.getBoundingClientRect(); pos[k] = [Math.round(r.top), Math.round(r.bottom)]; } }
      return { alto: document.documentElement.scrollHeight, sw: document.documentElement.scrollWidth, fuera, chicos, pos };
    }, [W, marcas]);
    await pg.screenshot({ path: path.join(C, 'c-' + n + '.png') }); await pg.setViewportSize({ width: W, height: 956 });
    POS[n] = m; if (m.fuera.length || m.sw > W || m.chicos.length) FALLAS.push([n, m.fuera, m.sw, m.chicos]); if (pg._err.length) FALLAS.push([n, 'consola', pg._err.slice(0, 2)]);
  };
  const b = n => pg.getByRole('button', { name: n, exact: true }).first().click({ timeout: 4000 });
  const tema = th => pg.evaluate(th => { S.theme = th; applyTheme(); }, th);
  const VAR = [[440, 'light', 'dia'], [320, 'light', 'dia'], [440, 'dark', 'noche']];
  const BV = { titulo: '#view h1.onb-q', bloque: '#view .bv-bloque', boton: '#view .btn.wide' };
  const cajaSeg = () => pg.evaluate(() => { const r = e => { const b = e.getBoundingClientRect(); return [b.left, b.top, b.right, b.bottom].map(Math.round); }; const s = document.querySelector('.dih-seg'); return { barra: r(s), on: r(s.querySelector('.on')), off: r(s.querySelector('button:not(.on)')) }; });

  // ---------- 1B (i) y 2B (i) · la bienvenida ----------
  for (const [w, th, tn] of VAR) {
    await abrir(w); await tema(th); const k = w + '-' + tn;
    await b('Empezar'); await pg.waitForTimeout(700); await pg.fill('#onbName', 'Rafa'); await b('Siguiente'); await pg.waitForTimeout(700);
    await pg.fill('#onbIn', '570000'); await b('Siguiente'); await pg.waitForTimeout(700);   // 420,000 + 150,000
    await pg.fill('#onbIn', '50000'); await b('Siguiente'); await pg.waitForTimeout(900);
    // como está: lo que le pasó a Don Rafa (p3-019): ₡300,000 adivinados y «sabado» en «Día de pago»
    await pg.fill('#onbIn', '300000'); await pg.fill('#onbDay', 'sabado'); await b('Siguiente'); await pg.waitForTimeout(700); await pg.evaluate(() => document.activeElement && document.activeElement.blur());
    await foto('bv-ingreso-esta-' + k, BV);
    // propuesta: por semana, ₡90,000 (la semana floja del informe: «entre ₡90,000 y ₡140,000»), sábado
    await pg.fill('#onbDay', ''); await pg.fill('#onbIn', '90000'); POS['dia-semana-' + k] = await pg.evaluate(() => { document.activeElement && document.activeElement.blur(); return DIH.ingreso('w', 5); }); if (!POS['dia-semana-' + k].cabe) FALLAS.push(['dia no cabe', k]); await foto('bv-ingreso-prop-semana-' + k, BV); POS['seg-' + k] = await cajaSeg();
    if (w === 320) { await pg.fill('#onbIn', '1450000'); await pg.evaluate(() => { document.activeElement.blur(); DIH.ingreso('w', 2); }); await foto('bv-ingreso-prop-semana-largo-' + k, BV); await pg.fill('#onbIn', '90000'); await pg.evaluate(() => { document.activeElement.blur(); DIH.ingreso('w', 5); }); } // lo más ancho: 7 cifras y «miércoles»
    if (k === '440-dia') {
      await pg.fill('#onbIn', '260000'); await pg.evaluate(() => { document.activeElement.blur(); DIH.ingreso('q'); }); await foto('bv-ingreso-prop-quincena-' + k, BV); // Dani (J): ₡520,000 al mes en dos quincenas
      await pg.evaluate(() => DIH.ingreso('m')); await pg.fill('#onbIn', '950000'); await pg.fill('#onbDay', '30'); await pg.evaluate(() => { document.activeElement.blur(); }); await foto('bv-ingreso-prop-mes-' + k, BV); // Marce (F)
    }
    // 2B (i): la pregunta de las horas YA existe («Paso 4 de 4»). Se llega con los datos de hoy (mes, día 14) y se toca 48 h
    await pg.evaluate(() => DIH.ingreso('m')); await pg.fill('#onbIn', '300000'); await pg.fill('#onbDay', '14'); await b('Siguiente'); await pg.waitForTimeout(900);
    await pg.click('[data-action=onb-hw][data-h="48"]'); await pg.waitForTimeout(300); await foto('bv-horas-esta-' + k, BV);
    await ctx.close();
  }

  // ---------- 1B (ii) · el formulario de deuda de Armá tu plan ----------
  const WZ = { tipo: '#wType', nombre: '#wName', err: '#wErr', boton: '#view .btn.wide', casilla: '#dihSinW', fin: '#view section.onb' };
  for (const [w, th, tn] of VAR) {
    await abrir(w); await H.estado(pg, 'rafa-hoy', th); const k = w + '-' + tn;
    await pg.evaluate(() => { S.debts = S.debts.slice(0, 1); S.budget = 50000; S.planDone = false; save(true); wizOpen(); }); await pg.waitForTimeout(700);
    await pg.evaluate(() => document.querySelector('[data-action=wiz-next]').click()); await pg.waitForTimeout(900);
    await pg.evaluate(() => document.querySelector('#wType [data-v=loan]').click()); await pg.fill('#wName', 'Vecino'); await pg.fill('#wBal', '150000'); await pg.fill('#wApr', '0');
    await pg.evaluate(() => document.querySelector('[data-action=wiz-add]').click()); await pg.waitForTimeout(600); await pg.evaluate(() => document.activeElement && document.activeElement.blur());
    await foto('form-esta-' + k, WZ);
    await pg.evaluate(() => { document.querySelector('#wErr').textContent = ''; DIH.casilla(false); }); if (k === '440-dia') await foto('form-prop-sin-marcar-' + k, WZ);
    await pg.evaluate(() => DIH.casilla(true)); await foto('form-prop-' + k, WZ);
    { const g = await pg.evaluate(() => { const c = document.querySelector('#dihSinW').getBoundingClientRect(), a = document.querySelector('#wTypeH').getBoundingClientRect(), n = document.querySelector('label[for=wName]').getBoundingClientRect(); return { arriba: Math.round(c.top - a.bottom), abajo: Math.round(n.top - c.bottom), alto: Math.round(c.height) }; });
      POS['casilla-espacio-' + k] = g; if (g.arriba < 8 || g.abajo < 8) FALLAS.push(['casilla pegada', k, g]); }
    await ctx.close();
  }

  // ---------- 1B (iii) · Deudas («El camino a casa») y Hoy ----------
  const CAM = { plan: '#view #planCard', ruta: '#view .rc-ruta', fin: '#view .rc-fin' }, HOY = { franja: '#view .cr-franja', linea: '#view .focus-card p.linea', boton: '#view .focus-card .btn' };
  for (const st of ['rafa-hoy', 'rafa-prop', 'rafa-prop0']) {
    await abrir(440, true); await H.estado(pg, st, 'light');
    await pg.evaluate(() => { document.documentElement.dataset.reac = 'camino'; }); await H.ir(pg, 'debts');
    if (st !== 'rafa-hoy') POS['retoque-camino-' + st] = await pg.evaluate(() => DIH.camino('r2'));
    await foto('deudas-' + st, CAM);
    if (st !== 'rafa-prop0') {
      // la refri ya pagada este mes, por el camino real («Ya pagué» y «Anotar»): lo que sigue en Hoy es el vecino
      await pg.evaluate(() => { shPay('r1', 50000); }); await pg.waitForTimeout(900);
      await pg.evaluate(() => document.querySelector('#sheet.open [data-action=pay-confirm]').click()); await pg.waitForTimeout(1500);
      await pg.evaluate(() => { if (sheetOpen()) closeSheet(true); }); await pg.evaluate(() => { delete document.documentElement.dataset.reac; }); await H.ir(pg, 'today');
      POS['pagos-' + st] = await pg.evaluate(() => S.payments.map(p => [p.debt, p.total]));
      if (st === 'rafa-prop') POS['retoque-hoy'] = await pg.evaluate(() => DIH.hoy());
      await foto('hoy-' + st, HOY);
    } else {
      // la otra forma: una deuda sin cuota nunca es «Tu próximo pago». Sin retoque: es lo que la app pinta cuando al vecino no le toca nada este mes.
      await pg.evaluate(() => { delete document.documentElement.dataset.reac; }); await H.ir(pg, 'today'); await foto('hoy-formaB-refri-pendiente', HOY);
      await pg.evaluate(() => { shPay('r1', 50000); }); await pg.waitForTimeout(900);
      await pg.evaluate(() => document.querySelector('#sheet.open [data-action=pay-confirm]').click()); await pg.waitForTimeout(1500);
      await pg.evaluate(() => { if (sheetOpen()) closeSheet(true); }); await H.ir(pg, 'today'); await foto('hoy-formaB-refri-pagada', HOY);
      POS['hoy-formaB-texto'] = await pg.evaluate(() => (document.querySelector('#view .cr-franja') || document.body).innerText.replace(/\s+/g, ' ').slice(0, 300));
    }
    await ctx.close();
  }

  // ---------- 2B (ii) · «unos N meses de trabajo» (Hoy) y «una semana de trabajo» (Progreso), con 48 h ----------
  const HRS = { cajitas: '#view #hoyCajitas', horas: '#view #hoursCard' };
  await abrir(440); await H.estado(pg, 'marce', 'light'); await H.ir(pg, 'today'); await foto('hoy-marce-esta', HRS);
  POS['cuenta-meses'] = await pg.evaluate(() => DIH.meses()); await foto('hoy-marce-prop', HRS);
  { const c = POS['cuenta-meses']; if (!c || c.hoy !== Math.round(c.th / 173) || c.propuesta !== Math.round(c.th / c.mes)) FALLAS.push(['cuenta-meses', c]); }
  // los dos pagos del informe por el camino real: carro ₡210,000 y tarjeta ₡40,000
  for (const [id, monto] of [['m1', 210000], ['m2', 40000]]) { await pg.evaluate(([id, monto]) => { shPay(id, monto); }, [id, monto]); await pg.waitForTimeout(900); await pg.evaluate(() => document.querySelector('#sheet.open [data-action=pay-confirm]').click()); await pg.waitForTimeout(1500); await pg.evaluate(() => { if (sheetOpen()) closeSheet(true); }); await pg.waitForTimeout(300); }
  POS['pagos-marce'] = await pg.evaluate(() => ({ pagos: S.payments.map(p => [p.debt, p.total, p.interest]), capital: principalPaid(), porHora: hourly(), horas: hoursHome(), piso: hoursFloor(), semana: hoursW(), mes: S.hours }));
  await H.ir(pg, 'progress'); const PR = { heroe: '#view .cr-franja', primera: '#view .cr-hoja' };
  await foto('progreso-marce-esta', PR);
  POS['cuenta-semana'] = await pg.evaluate(() => DIH.semana()); await foto('progreso-marce-prop', PR);
  { const c = POS['cuenta-semana']; if (!c || c.hoy !== 40 - c.h || c.propuesta !== c.semana - c.h) FALLAS.push(['cuenta-semana', c]); }
  POS['progreso-textos-40-173'] = await pg.evaluate(() => [...document.querySelectorAll('#view *')].filter(e => !e.children.length && /\b(40|173)\b/.test(e.textContent)).map(e => e.textContent.trim()).slice(0, 12));
  await ctx.close();

  // ---------- 2B · el orden recomendado (Armá tu plan, paso 4) con 48 h: la regla «40 horas» contra «tus horas» ----------
  await abrir(440); await H.estado(pg, 'orden', 'light');
  await pg.evaluate(() => { wizOpen(); }); await pg.waitForTimeout(700); await pg.evaluate(() => { wiz.step = 4; wizDir = 'none'; render(); }); await pg.waitForTimeout(900);
  POS['orden-cuenta'] = await pg.evaluate(() => { const W = wizAll(), A = simulate(W, wiz.budget, 'avalanche'), Sn = simulate(W, wiz.budget, 'snowball'), diff = Sn.interest - A.interest;
    return { pago: wiz.budget, porHora: hourly(), interesesPequena: Sn.interest, interesesCara: A.interest, diferencia: diff, horas: diff / hourly(), dh: Math.round(diff / hourly()), mesesPequena: Sn.months, mesesCara: A.months, semana: hoursW() }; });
  const ORD = { titulo: '#view h1.onb-q', fin: '#view section.onb' }; const sug = () => pg.evaluate(() => [...document.querySelectorAll('#view h2,#view h3,#view strong,#view .eyebrow,#view p')].map(e => e.textContent.trim()).filter(x => x).slice(0, 14));
  POS['orden-esta-textos'] = await sug(); await foto('orden-esta', ORD);
  POS['orden-regla'] = await pg.evaluate(() => DIH.reglaOrden()); await pg.waitForTimeout(900);
  POS['orden-prop-textos'] = await sug(); await foto('orden-prop', ORD);
  if (!POS['orden-regla'] || POS['orden-regla'].halladas !== 1) FALLAS.push(['regla del orden no hallada', POS['orden-regla']]);
  { const c = POS['orden-cuenta']; if (!(c.dh >= 40 && c.dh < c.semana)) FALLAS.push(['el caso no cambia entre 40 y sus horas', c]); if (JSON.stringify(POS['orden-esta-textos']) === JSON.stringify(POS['orden-prop-textos'])) FALLAS.push(['el paso 4 no cambió']); }
  await ctx.close();

  fs.writeFileSync(path.join(__dirname, 'posiciones.json'), JSON.stringify(POS, null, 1));
  console.log('capturas:', Object.keys(POS).filter(k => POS[k] && POS[k].alto).length, '· fallas:', FALLAS.length); FALLAS.forEach(f => console.log(' FALLA', JSON.stringify(f)));
  await br.close(); H.cerrar(); process.exit(FALLAS.length ? 1 : 0); })().catch(e => { console.error(e); H.cerrar(); process.exit(2); });
