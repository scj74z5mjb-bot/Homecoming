// aire.cjs · la regla 10 del recorrido: el paso 4 de Progreso («Tu ahorro de emergencia»), de noche (spec 6p.1 c, 6v8.29 reglas 3 y 4, 6v8.34).
// Cuando la regla 10 baja la página para enseñar «Agregué» y «Usé», el marco se corta por arriba. Siete reglas por caso; cada una puede fallar:
//   botones: todos los botones «Agregué» y «Usé» que se ven quedan dentro del marco;
//   aire:    el borde de arriba del marco queda debajo del aire del encabezado menos 9 px (el marco va 9 px sobre lo iluminado). El aire esperado lo pone
//            esta prueba, no lo lee de la capa: 48 px en la app instalada; 48 px más la barra con barra de estado; sin las dos, solo los 8 px del borde;
//   borde:   si el marco empieza debajo del borde de arriba de la tarjeta de lo iluminado (corte), ninguna fila queda partida por el marco (regla 4) y la primera fila de
//            adentro va a más de 32 px de ese borde (regla 3: el borde de la tarjeta no queda asomando sobre el marco).
//   monto:   (Wil, 17 nov 20:33:57Z y 20:34:27Z) el monto del ahorro queda dentro del marco, a 4 px o más del borde de arriba, junto con los botones. La prueba halla
//            el monto como el texto de letra más grande del bloque y hace su propia cuenta de si cabe (del monto al último botón + 4 + 2 + franja de 8 + la tarjeta
//            del recorrido + 4, contra lo que hay del techo del marco a las pestañas). Si cabe, tiene que estar adentro. Si no cabe, la tarjeta tiene que ser la
//            compacta y el caso tiene que estar en la lista NO_CABE; un caso de la lista que ya cabe también falla. «Adentro» quiere decir el monto y los botones
//            juntos. NO_CABE_MAS='caso|caso' y NO_CABE_MENOS='caso|caso' cambian la lista para ver fallar esa parte.
//   rotulo:  (6v8.34 b regla 8, hallazgo 21 de Revisión, 18 nov) con el corte y el monto adentro, el borde de arriba del marco va a 3 px o más de la tinta de lo que
//            queda afuera encima del monto (el rótulo). La tinta de cada renglón es su caja menos el aire de la letra (measureText), como «cortado» en lib.cjs.
//   entera:  el marco no se corta con la tarjeta grande del recorrido puesta: antes de cortar va la compacta (regla nueva de Diseño; la compacta ya existe en la app).
//   tinta:   (6p.1 c, en la foto) con aire de encabezado, dentro del marco no hay nada pintado por encima de la línea del aire: la franja que va de 6 px bajo el borde
//            de arriba del marco a la línea del aire, sin los 26 px de cada lado, no tiene saltos de color entre pixeles vecinos (más de 10 de 255). Sin aire (navegador) no se mide.
// JUEGO=instalada (por defecto): 10 pantallas × 3 estados con la regla CSS de la app instalada puesta a mano (.brand-bar{padding-top:48px}), como la
//        simulación «cuerpo» de lib.cjs: Chromium no dejó imitar display-mode por CDP.
// JUEGO=barra: 11 casos con barra de estado simulada (inset de verdad por CDP, Emulation.setSafeAreaInsetsOverride; solo Chromium).
// JUEGO=navegador: 37 casos sin barra y sin app instalada (inset 0). Uno se sabe que falla «botones» (320 × 454 con ahorro: el bloque no cabe ni cortado).
// Nada de esto está comprobado en un iPhone.
//   SAB=aire|pegada|parte|monto|compacta|cenido  apaga un arreglo de la capa (<html data-rec39off>): aire → falla «aire»; pegada → falla «borde»; parte → falla «botones»;
//        monto y cenido → falla «monto»; compacta → falla «entera» (con SAB o APP la lista NO_CABE no se mira: solo la cuenta).
//   APP=ruta  mide otra app con esta misma prueba (por ejemplo la versión anterior).   CASOS='estado,ancho,alto,barra,modo|…'   FOTOS=carpeta
// Sale con 1 si algún caso falla (los conocidos no cuentan), con 2 si la prueba no pudo correr.
const path = require('path'); const { chromium } = require('playwright'); const L = require('./lib.cjs');
const SAB = process.env.SAB || '', FOTOS = process.env.FOTOS || '', JUEGO = process.env.JUEGO || 'instalada', AIRE = 48, PAD = 9, MIN = 8, PEGADA = 32, MONTO = 4, ROTULO = 3, CENIDO = 2, FRANJA = 8, BARRA = 4;
const E3 = ['faltan-de-anotar', 'base', 'pro'], E2 = ['faltan-de-anotar', 'base'], por = (P, Es, cola) => P.flatMap(([w, h]) => Es.map(e => `${e},${w},${h},${cola}`));
const JUEGOS = {
  instalada: por([[320, 568], [320, 548], [375, 667], [375, 647], [390, 844], [390, 797], [440, 956], [440, 894], [360, 740], [360, 700]], E3, '0,instalada'),
  barra: ['faltan-de-anotar,320,568,20', 'base,320,568,20', 'pro,320,568,20', 'faltan-de-anotar,360,740,24', 'base,360,740,24', 'faltan-de-anotar,375,667,20', 'base,375,667,20', 'pro,375,667,20',
    'faltan-de-anotar,390,844,47', 'base,390,844,47', 'base,440,956,62'].map(t => t + ',navegador'),
  navegador: ['faltan-de-anotar,320,568', 'base,320,568', 'pro,320,568', 'faltan-de-anotar,360,740', 'base,360,740', 'faltan-de-anotar,375,667', 'base,375,667', 'pro,375,667', 'faltan-de-anotar,390,844', 'base,390,844', 'base,440,956']
    .map(t => t + ',0,navegador').concat(por([[320, 548], [320, 504], [320, 454], [375, 647], [375, 603], [375, 553], [390, 797], [390, 750], [390, 664], [440, 894], [440, 800], [440, 760], [360, 640]], E2, '0,navegador')),
};
const CONOCIDOS = { 'base,320,454,0,navegador': 'botones' };
// el monto no cabe con los botones (la cuenta va en cada renglón de la salida: pide > libre). Lista exacta: uno de más o de menos, falla.
// En 'base,320,454,0,navegador' no caben ni los botones (está también en CONOCIDOS)
const NO_CABE = Object.fromEntries(['faltan-de-anotar,320,568,0,instalada', 'faltan-de-anotar,320,548,0,instalada', 'faltan-de-anotar,320,568,20,navegador', 'faltan-de-anotar,320,568,0,navegador', 'faltan-de-anotar,320,548,0,navegador',
  'faltan-de-anotar,320,504,0,navegador', 'base,320,504,0,navegador', 'faltan-de-anotar,320,454,0,navegador', 'base,320,454,0,navegador', 'faltan-de-anotar,375,553,0,navegador']
  .concat((process.env.NO_CABE_MAS || '').split('|').filter(Boolean)).filter(k => !(process.env.NO_CABE_MENOS || '').split('|').includes(k)).map(k => [k, 1]));   // el bloque no cabe ni cortado: queda como antes de la regla 10 (dicho en 6v8.34)
if (!process.env.CASOS && !JUEGOS[JUEGO]) { console.error('JUEGO desconocido: ' + JUEGO); process.exit(2); }
const CASOS = process.env.CASOS ? process.env.CASOS.split('|') : JUEGOS[JUEGO];
(async () => {
  const br = await chromium.launch(process.env.CHROME ? { executablePath: process.env.CHROME } : {}); let n = 0, bot = 0, aire = 0, borde = 0, monto = 0, mdentro = 0, nocabe = 0, entera = 0, tinta = 0, cortes = 0, err = 0, rot = 0; const malos = [], conocidos = [];
  for (const t of CASOS) {
    const [estado, w0, h0, b0, modo0] = t.split(','), w = +w0, h = +h0, b = +b0 || 0, inst = modo0 === 'instalada';
    const [ctx, pg] = await L.abrirCapa(br, { estado, tema: 'dark', w, h });
    if (b) { const cdp = await pg.context().newCDPSession(pg); await cdp.send('Emulation.setSafeAreaInsetsOverride', { insets: { top: b, topMax: b, left: 0, right: 0, bottom: 0, bottomMax: 0 } }); await pg.waitForTimeout(300); }
    if (inst) { await pg.addStyleTag({ content: `.brand-bar{padding-top:${AIRE}px!important}` }); await pg.waitForTimeout(400); }
    // la simulación tiene que haber entrado: el relleno del body es la barra y el del encabezado, el aire que esta prueba espera
    const hay = await pg.evaluate(() => { const e = document.querySelector('.brand-bar'); return [parseFloat(getComputedStyle(document.body).paddingTop) || 0, e ? parseFloat(getComputedStyle(e).paddingTop) : -1]; });
    const aireEsp = (inst || b) ? AIRE + b : 0;
    if (Math.round(hay[0]) !== b) throw new Error(`la barra simulada no entró: el body lleva ${hay[0]} y se esperaban ${b}`);
    if ((inst || b) && Math.round(hay[1]) !== AIRE) throw new Error(`no entró el aire del encabezado: mide ${hay[1]} y se esperaban ${AIRE}`);
    if (!inst && !b && hay[1] > 14.5) throw new Error(`sin barra y sin app instalada el encabezado lleva ${hay[1]} px de aire: la prueba no sabe qué esperar`);
    if (SAB) await pg.evaluate(o => { document.documentElement.dataset.rec39off = o; }, SAB);
    let ok = await L.iniciar(pg, 'progress'); for (let k = 0; ok && k < 3; k++) ok = await L.siguiente(pg);
    await pg.waitForTimeout(2800); await L.quieto(pg);
    const m = await pg.evaluate(([MONTO, ROTULO]) => { const R = document.getElementById('tourHole').getBoundingClientRect(), c = document.getElementById('tour').getBoundingClientRect(), el = tourEl(), q = el.getBoundingClientRect();
      // la tarjeta de lo iluminado: lo iluminado mismo o el primer contenedor con esquinas de 12 px o más y fondo o borde (aquí, #fundProg; lo iluminado, #fundTop, empieza 6 px más arriba)
      const esT = x => { const s = getComputedStyle(x); return (parseFloat(s.borderTopLeftRadius) || 0) >= 12 && (s.backgroundColor !== 'rgba(0, 0, 0, 0)' || parseFloat(s.borderTopWidth) > 0 || s.backgroundImage !== 'none'); };
      let T = el; while (T && !esT(T) && T.id !== 'view' && T !== document.body) T = T.parentElement; if (!T || T.id === 'view' || T === document.body) return { sinTarjeta: true }; const a = T.getBoundingClientRect();
      const vis = x => x.getClientRects().length > 0, B = [...el.querySelectorAll('[data-action=fund]')].filter(vis).map(x => x.getBoundingClientRect());
      // las filas de tinta del bloque, medidas aquí (no con la cuenta de la capa): cada renglón de texto y cada dibujo, botón o barrita que se ve
      const F = [], w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT); let nd;
      while ((nd = w.nextNode())) { if (!nd.nodeValue.trim() || !vis(nd.parentElement) || getComputedStyle(nd.parentElement).visibility === 'hidden') continue; const r = document.createRange(); r.selectNodeContents(nd); for (const x of r.getClientRects()) if (x.height > 1 && x.width > 1) F.push([x.top, x.bottom]); }
      el.querySelectorAll('img,svg,canvas,button,.btn,.fundbar').forEach(e => { if (vis(e)) { const x = e.getBoundingClientRect(); if (x.height > 1) F.push([x.top, x.bottom]); } });
      // el monto: el texto de letra más grande del bloque (no se busca por la clase que usa la capa); su tinta, recortada a la caja de su elemento
      let fs = 0, mEl = null; const w2 = document.createTreeWalker(el, NodeFilter.SHOW_TEXT); let n2;
      while ((n2 = w2.nextNode())) { if (!n2.nodeValue.trim() || !vis(n2.parentElement)) continue; const f = parseFloat(getComputedStyle(n2.parentElement).fontSize) || 0; if (f > fs + .01) { fs = f; mEl = n2.parentElement; } }
      let mt = null; if (mEl) { while (mEl.parentElement && mEl.parentElement !== el && parseFloat(getComputedStyle(mEl.parentElement).fontSize) === fs) mEl = mEl.parentElement; const bx = mEl.getBoundingClientRect(), rg = document.createRange(); rg.selectNodeContents(mEl);
        const Q = [...rg.getClientRects()].filter(x => x.height > 1 && x.width > 1 && x.bottom > bx.top && x.top < bx.bottom); if (Q.length) mt = [Math.max(bx.top, Math.min(...Q.map(x => x.top))), Math.min(bx.bottom, Math.max(...Q.map(x => x.bottom)))]; }
      // el rótulo: la tinta más baja de los renglones que quedan afuera encima del monto (sin el monto mismo); null si no hay corte, monto o renglones afuera
      let rotulo = null; if (R.top > a.top + .5 && mt && mt[0] >= R.top - .5) { const cv = document.createElement('canvas').getContext('2d'), w3 = document.createTreeWalker(el, NodeFilter.SHOW_TEXT); let n3, fondo = -1e9;
        while ((n3 = w3.nextNode())) { const pe = n3.parentElement; if (!n3.nodeValue.trim() || !vis(pe) || getComputedStyle(pe).visibility === 'hidden' || mEl.contains(pe)) continue;
          cv.font = getComputedStyle(pe).font; const k = cv.measureText(n3.nodeValue.trim()), arr = k.fontBoundingBoxAscent ? Math.max(0, k.fontBoundingBoxAscent - k.actualBoundingBoxAscent) : 0, aba = k.fontBoundingBoxDescent ? Math.max(0, k.fontBoundingBoxDescent - k.actualBoundingBoxDescent) : 0;
          const r3 = document.createRange(); r3.selectNodeContents(n3); for (const x of r3.getClientRects()) { if (!(x.height > 1 && x.width > 1)) continue; const ti = x.top + arr, tb = x.bottom - aba; if (ti < R.top - .5 && tb <= mt[0] + .5) fondo = Math.max(fondo, tb); } }
        if (fondo > -1e9) rotulo = Math.round((R.top - fondo) * 10) / 10; }
      const corte = R.top > a.top + .5, partidas = F.filter(f => f[0] < R.top - .5 && f[1] > R.top + .5).length, adentro = F.filter(f => f[0] >= R.top - .5).map(f => f[0]), primera = adentro.length ? Math.min(...adentro) : null;
      return { t: document.getElementById('tourT').textContent, modo: document.documentElement.dataset.rec39modo || '', marco: [Math.round(R.top), Math.round(R.bottom)], marcoX: [R.left, R.right], marcoY: R.top, tarjeta: [Math.round(c.top), Math.round(c.bottom)], bloque: [Math.round(q.top), Math.round(q.bottom)], bordeT: Math.round(a.top * 10) / 10,
        botones: B.length > 0 && B.every(r => r.top >= R.top - .5 && r.bottom <= R.bottom + .5), nb: B.length, monto: mt ? [Math.round((mt[0] - a.top) * 10) / 10, Math.round((mt[1] - a.top) * 10) / 10, mEl.textContent.trim().slice(0, 14)] : null, montoDentro: !!mt && mt[0] >= R.top + MONTO - .5 && mt[1] <= R.bottom + .5, alto: mt && B.length ? Math.round((Math.max(...B.map(r => r.bottom)) - mt[0]) * 10) / 10 : null, tarjetaAlto: Math.round(c.height * 10) / 10, pestanas: Math.round(document.querySelector('.tabs').getBoundingClientRect().top * 10) / 10, cmp: document.getElementById('tour').classList.contains('cmp'), corte, partidas, afuera: F.filter(f => f[1] <= R.top + .5).length, rotulo, primera: primera == null ? null : Math.round((primera - a.top) * 10) / 10 }; }, [MONTO, ROTULO]);
    if (m.sinTarjeta) throw new Error('la prueba no halló la tarjeta de lo iluminado: ' + t);
    const okB = m.botones, okA = m.marco[0] >= Math.max(MIN + b, aireEsp - PAD) - .5, okC = !m.corte || (m.partidas === 0 && m.primera != null && m.primera > PEGADA), techoM = Math.max(MIN + b, aireEsp - PAD), e = pg._err.length;
    // ¿cabe el monto con los botones? La cuenta es de esta prueba: del monto al último botón, más MONTO px arriba y CENIDO abajo, más la franja mínima, la tarjeta
    // del recorrido (la que hay puesta) y los 4 px sobre las pestañas, contra lo que hay del techo del marco a las pestañas
    const pide = m.alto == null ? null : m.alto + MONTO + CENIDO + FRANJA + m.tarjetaAlto + BARRA, libre = m.pestanas - techoM, cabeM = pide != null && pide <= libre + .5;
    // monto: si cabe, tiene que estar adentro. Si no cabe, la tarjeta tiene que ser la compacta y el caso tiene que estar en la lista NO_CABE (y al revés: uno de la lista que ya cabe, falla)
    const enLista = !!NO_CABE[t], juntos = m.montoDentro && okB, okM = juntos ? !enLista || !!SAB || !!process.env.APP : (!cabeM && m.cmp && (enLista || !!SAB || !!process.env.APP));
    m.pide = pide == null ? null : Math.round(pide * 10) / 10; m.libre = Math.round(libre * 10) / 10; if (!juntos && !cabeM) nocabe++; const okE = !m.corte || m.cmp;
    // tinta: la franja de adentro del marco que queda sobre la línea del aire, en la foto
    let okT = true; m.tinta = null;
    if (aireEsp > 0) { const x0 = m.marcoX[0] + 26, x1 = m.marcoX[1] - 26, y0 = m.marcoY + 6, y1 = aireEsp;
      if (y1 - y0 >= 1 && x1 - x0 >= 8) { const buf = await pg.screenshot({ clip: { x: x0, y: y0, width: x1 - x0, height: y1 - y0 } }), p2 = await ctx.newPage();
        m.tinta = await p2.evaluate(async b64 => { const im = new Image(); im.src = 'data:image/png;base64,' + b64; await im.decode(); const c = document.createElement('canvas'); c.width = im.width; c.height = im.height;
          const g = c.getContext('2d'); g.drawImage(im, 0, 0); const w = im.width, h = im.height, d = g.getImageData(0, 0, w, h).data; let salto = 0;
          // tinta = un salto de color entre dos pixeles vecinos (de lado o de arriba abajo). Un fondo que cambia de a poco (el resplandor de la franja) no cuenta:
          // la primera versión medía el rango de color de toda la franja y fallaba a 360 × 740 sin lo básico, donde no hay nada pintado y el fondo cambia 17 de lado a lado
          for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const i = (y * w + x) * 4; for (let k = 0; k < 3; k++) { if (x + 1 < w) salto = Math.max(salto, Math.abs(d[i + k] - d[i + 4 + k])); if (y + 1 < h) salto = Math.max(salto, Math.abs(d[i + k] - d[i + w * 4 + k])); } }
          return salto; }, buf.toString('base64')); await p2.close(); okT = m.tinta <= 10; } }
    const okR = !(m.corte && m.montoDentro) || m.rotulo == null || m.rotulo >= ROTULO - .5;
    const falla = [okB ? '' : 'botones', okA ? '' : 'aire', okC ? '' : 'borde', okM ? '' : 'monto', okE ? '' : 'entera', okT ? '' : 'tinta', okR ? '' : 'rotulo', e ? 'errores' : ''].filter(Boolean).join(' ');
    n++; if (okB) bot++; if (okA) aire++; if (okC) borde++; if (okM) monto++; if (juntos) mdentro++; if (okE) entera++; if (okT) tinta++; if (okR) rot++; if (m.corte) cortes++; err += e;
    if (falla) { if (CONOCIDOS[t] === falla && !SAB && !process.env.APP) conocidos.push(t + ' ' + falla); else malos.push(t + ' ' + falla); }
    if (FOTOS) await pg.screenshot({ path: path.join(FOTOS, `aire-${estado}-${w}x${h}-b${b}-${inst ? 'inst' : 'nav'}${SAB ? '-sin-' + SAB : ''}.png`) });
    console.log(t, JSON.stringify(m), falla ? 'MAL ' + falla : 'bien');
    await ctx.close();
  }
  await br.close();
  console.log(`${process.env.CASOS ? 'casos dados' : JUEGO}${SAB ? ' [apagado: ' + SAB + ']' : ''}${process.env.APP ? ' [APP=' + process.env.APP + ']' : ''}: botones dentro del marco ${bot} de ${n} · marco debajo del aire ${aire} de ${n} · sin borde asomando ni fila partida ${borde} de ${n} (con corte: ${cortes}) · monto: regla cumplida ${monto} de ${n} (adentro con los botones ${mdentro}; no cabe ${nocabe}) · sin corte con la tarjeta grande ${entera} de ${n} · sin tinta sobre el aire ${tinta} de ${n} · rótulo a ${ROTULO} px o más del corte ${rot} de ${n} · errores de consola: ${err}`);
  if (conocidos.length) console.log('conocidos (no cuentan): ' + conocidos.join(' · '));
  if (malos.length) { console.log('fallan: ' + malos.join(' · ')); process.exit(1); }
})().catch(e => { console.error(String(e).slice(0, 500)); process.exit(2); });
