// Una hoja que sube encima de otra pantalla no deja ver el texto de atrás (coordinador, 13 nov 08:36Z: diseño vio texto tenue a través de dos
// hojas de segundo nivel en la maqueta). Para cada hoja: captura de la hoja tal cual, y otra con TODO el texto y los dibujos de atrás en
// transparente (la capa, el fondo y la sombra quedan iguales). Si la hoja no deja ver nada, las dos son iguales. Pasa si ningún píxel cambia
// más de 4 de 255 y no más de 10 píxeles cambian más de 2 (una hoja de 96 % con desenfoque deja 1 píxel a 3; con 80 %, 16 000 píxeles hasta 8). Hojas: las de Ajustes (cada fila, Moneda, Contanos), «Ya pagué» desde «Pagos de este mes» y desde Hoy, «Anotar un pago extra» desde Hoy; 390 y 320, día y noche.
// Uso (desde pruebas/): node v8/transparencia.cjs   (APP=ruta; MAX=4; sale con 1 si algo falla)
const { chromium } = require('playwright'); const path = require('path'); const zlib = require('zlib');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html'); const MAX = +(process.env.MAX || 4);
const SIN = 'body > :not(#sheet), body > :not(#sheet) *{color:transparent!important;text-shadow:none!important;-webkit-text-fill-color:transparent!important;caret-color:transparent!important} body > :not(#sheet) img, body > :not(#sheet) svg, body > :not(#sheet) canvas{visibility:hidden!important}';
const quieto = '*,*::before,*::after{animation:none!important;transition:none!important} #toast{display:none!important}';   // el aviso de abajo («Logro nuevo») va encima de todo: no es texto de atrás
(async () => { const br = await chromium.launch({ executablePath: process.env.CHROME || undefined }); const fallas = []; let casos = 0, peor = 0;
  for (const [w, h] of [[390, 844], [320, 568]]) for (const th of ['light', 'dark']) {
    const ctx = await br.newContext({ viewport: { width: w, height: h }, serviceWorkers: 'block', reducedMotion: 'reduce' }); const pg = await ctx.newPage(); pg.setDefaultTimeout(8000);
    await pg.clock.setFixedTime(new Date('2026-11-11T10:00:00-06:00'));
    await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof render === 'function' && typeof loadDemo === 'function', null, { timeout: 20000 });
    await pg.evaluate(th => { loadDemo('base'); S.toured = true; S.theme = th; S.tips = { today: true, debts: true, money: true, progress: true }; S.proTour = 0; save(true); }, th);
    await pg.reload(); await pg.waitForFunction(() => typeof render === 'function', null, { timeout: 20000 }); await pg.waitForTimeout(900);
    await pg.addStyleTag({ content: quieto });
    // fila 45 (spec 6v8.40): arriba los seis datos; «Preferencias», «Tus datos» y «Ayuda» abren su pantalla, y sus filas se tocan ahí, como una persona
    const SEL = '[data-action=set-f], [data-action=cur-sheet], [data-action=fb-sheet]', nom = b => b.dataset.action + (b.dataset.k ? ':' + b.dataset.k : '');
    const PANT = g => { const b = document.querySelector(`#view .aj-grupo[data-g="${g}"] .reac-ir`); if (!b) throw new Error(`Ajustes sin la pantalla ${g} (fila 45, 6v8.40)`); b.click(); };
    const filas = await pg.evaluate(SEL => { shSettings(); if (document.documentElement.dataset.reac !== 'numeros-a-la-vista') throw new Error('Ajustes sin «Tus números a la vista» (fila 45)');
      return [...document.querySelectorAll('#view .aj-grupo[data-g=num] .reac-dato')].filter(b => b.matches(SEL)).map(b => 'num|' + b.dataset.action + (b.dataset.k ? ':' + b.dataset.k : '')); }, SEL);
    for (const g of ['app', 'datos', 'ayuda']) { await pg.evaluate(() => shSettings()); await pg.waitForTimeout(300); await pg.evaluate(`(${PANT})('${g}')`); await pg.waitForTimeout(400);
      filas.push(...await pg.evaluate(([SEL, g]) => [...document.querySelectorAll('#sheet.open .reac-pant ' + SEL.split(', ').join(', #sheet.open .reac-pant '))].map(b => g + '|' + b.dataset.action + (b.dataset.k ? ':' + b.dataset.k : '')), [SEL, g]));
      await pg.evaluate(() => closeSheet(true)); await pg.waitForTimeout(300); }
    if (filas.length < 10) fallas.push(`${w} ${th}: pocas filas en Ajustes (${filas.length})`);
    const lista = filas.map(f => ['Ajustes › ' + f, f]).concat([['Pagos de este mes › Ya pagué', 'mes'], ['Hoy › Ya pagué', 'hoy'], ['Hoy › Anotar › Anotar un pago extra', 'extra']]);   // «Contanos» (fb-sheet) y «Anotar un pago extra» son las dos que miró diseño (coordinador, 13 nov 08:57Z)
    for (const [n, f] of lista) { casos++; const k = `${w} ${th} ${n}`;
      try {
        await pg.evaluate(() => { closeSheet(true); setScr = null; tab = 'today'; render(); }); await pg.waitForTimeout(300);
        if (f.includes('|') && !f.startsWith('num|')) { await pg.evaluate(() => shSettings()); await pg.waitForTimeout(300); await pg.evaluate(`(${PANT})('${f.split('|')[0]}')`); await pg.waitForTimeout(400); }   // fila 45: primero la pantalla del grupo
        await pg.evaluate(f => { if (f === 'mes') { shMonth(); document.querySelector('#sheet.full [data-action=pay]').click(); return; } if (f === 'hoy') { shPay(S.debts[0].id); return; } if (f === 'extra') { document.querySelector('#view [data-action=extra]').click(); return; }   // el botón que toca la fila de «Anotar» (6v8.1 fila 23)
          const [g, r] = f.split('|'), [a, kk] = r.split(':'), q = `[data-action="${a}"]${kk ? `[data-k="${kk}"]` : ''}`;
          if (g === 'num') { shSettings(); document.querySelector('#view .aj-grupo[data-g=num] .reac-dato' + q).click(); } else document.querySelector('#sheet.open .reac-pant ' + q).click(); }, f);
        await pg.waitForTimeout(900);
        const ok = await pg.evaluate(() => { const s = document.getElementById('sheet'); return s.classList.contains('open') && !s.classList.contains('full'); });
        if (!ok) { fallas.push(`${k}: no abrió una hoja que sube`); continue; }
        const r = await pg.evaluate(() => { const s = document.getElementById('sheet').getBoundingClientRect(); const y = Math.max(0, s.top); return { x: Math.round(s.left), y: Math.round(y), width: Math.round(s.width), height: Math.round(Math.min(innerHeight, s.bottom) - y) }; });
        const a = await pg.screenshot({ clip: r });
        await pg.evaluate(c => { const st = document.createElement('style'); st.id = 'sinTexto'; st.textContent = c; document.head.appendChild(st); }, SIN); await pg.waitForTimeout(200);
        const b = await pg.screenshot({ clip: r }); if (process.env.GUARDAR && k.includes(process.env.GUARDAR)) { require('fs').writeFileSync('/tmp/claude-0/sangra/aj/tr-a.png', a); require('fs').writeFileSync('/tmp/claude-0/sangra/aj/tr-b.png', b); } await pg.evaluate(() => document.getElementById('sinTexto').remove());
        const d = await pg.evaluate(([a, b]) => new Promise(res => { const ia = new Image(), ib = new Image(); let n = 0; const go = () => { if (++n < 2) return;
          const c = document.createElement('canvas'); c.width = ia.width; c.height = ia.height; const x = c.getContext('2d'); x.drawImage(ia, 0, 0); const A = x.getImageData(0, 0, c.width, c.height).data;
          x.clearRect(0, 0, c.width, c.height); x.drawImage(ib, 0, 0); const B = x.getImageData(0, 0, c.width, c.height).data; let m = 0, cuenta = 0;
          for (let i = 0; i < A.length; i += 4) { const v = Math.max(Math.abs(A[i] - B[i]), Math.abs(A[i + 1] - B[i + 1]), Math.abs(A[i + 2] - B[i + 2])); if (v > m) m = v; if (v > 2) cuenta++; } res({ m, cuenta }); };
          ia.onload = ib.onload = go; ia.src = 'data:image/png;base64,' + a; ib.src = 'data:image/png;base64,' + b; }), [a.toString('base64'), b.toString('base64')]);
        peor = Math.max(peor, d.m);
        if (d.m > MAX || d.cuenta > 10) fallas.push(`${k}: el texto de atrás se ve a través de la hoja (hasta ${d.m} de 255, ${d.cuenta} píxeles)`);
      } catch (e) { fallas.push(`${k}: no se pudo medir: ${String(e.message).split('\n')[0]}`); } }
    await ctx.close(); }
  await br.close();
  console.log(`${casos} hojas · peor diferencia ${peor} de 255 (pasa con ${MAX} o menos y 10 píxeles o menos sobre 2) · ${fallas.length} fallas`); fallas.forEach(f => console.log('FALLA ' + f));
  process.exit(fallas.length ? 1 : 0); })();
