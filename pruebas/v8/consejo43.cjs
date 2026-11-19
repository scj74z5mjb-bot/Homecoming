// spec 6v8.43 (PASE-V8 de Diseño, fila 50; Wil 17 nov 23:40:29Z): el consejo del día de Hoy va sin caja.
// Viene de Diseño (diseno/v8-piloto/semana-16nov/consejo/consejo41.cjs, 18 nov); aquí solo cambia el número del spec (6v8.41 → 6v8.43) y el nombre.
// Reglas por caso; cada una puede fallar:
//   sin-caja:  #dayTip no pinta fondo, imagen de fondo, borde, sombra ni desenfoque, y sus ::before y ::after tampoco pintan nada;
//   al-ras:    el rótulo y el texto del consejo empiezan en el borde de la izquierda del bloque de las horas (#hoyCajitas) y el texto puede llegar al de la derecha
//              (la caja de #dayTip mide el mismo ancho que el bloque y no lleva relleno);
//   pixeles:   en la foto, entre el rótulo y el texto (donde no hay tinta), el color 4 px adentro del borde de #dayTip, a la izquierda y a la derecha, es el mismo
//              que el del fondo de la página 6 px afuera, a la misma altura (con caja, ahí adentro se ve el fondo de la caja);
//   vidrio:    si corredor.js le pone a #dayTip la clase cr-vid (lo hace con toda .card que empieza a menos de 200 px del final de la franja), el consejo sigue sin fondo
//              ni desenfoque, también con «menos transparencia» (las dos reglas de 02-vidrio.css llevan !important). La prueba pone la clase a mano: no halló un ejemplo
//              de la galería donde salga sola;
//   margen:    el margen de arriba y el de abajo de #dayTip son los mismos con la capa y sin ella (con MUTANTE=1 compara la capa apagada consigo misma: ahí no puede fallar);
//   taza:      después de «Ya pagué» sale #tipCard (la tarjeta de la taza) y no #dayTip, y su fondo, borde, sombra, relleno y radio son los mismos con la capa y sin ella;
//   pantalla:  #dayTip no se sale de la pantalla por los lados, y no hay errores de consola.
// 440, 390 y 320 px; día y noche; español e inglés; ejemplos «base» y «faltan-de-anotar» de la galería.
// Uso (desde pruebas/): NODE_PATH=$(npm root -g) node v8/consejo43.cjs · APP= otra index.html · MUTANTE=1 apaga la capa (<html class="v8-consejo-caja">; tiene que fallar)
// No mide: un iPhone, Safari, ni el texto de los consejos. Sale con 1 si algo falla.
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const CHROME = process.env.CHROME || '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome';
const GAL = path.join(__dirname, '..', 'galeria-v8', 'datos');
const MUT = process.env.MUTANTE === '1';
const fallas = []; let casos = 0, conMT = 0, vidSolas = 0; const cuenta = {};
const ok = (regla, c, m) => { casos++; cuenta[regla] = cuenta[regla] || [0, 0]; cuenta[regla][1]++; if (c) cuenta[regla][0]++; else fallas.push(regla + ' · ' + m); };

async function abrir(br, { lang, W, tema, estado }) {
  const ctx = await br.newContext({ serviceWorkers: 'block', viewport: { width: W, height: 900 }, colorScheme: tema === 'dark' ? 'dark' : 'light' }); const pg = await ctx.newPage();
  const err = []; pg.on('pageerror', e => err.push(String(e.message).slice(0, 160)));
  await pg.clock.setFixedTime(new Date('2026-11-11T10:00:00-06:00'));
  await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof loadDemo === 'function');
  const J = estado ? JSON.parse(fs.readFileSync(path.join(GAL, estado + '.json'), 'utf8')).S : null;
  await pg.evaluate(([l, tm, J, mut]) => { if (mut) document.documentElement.classList.add('v8-consejo-caja'); loadDemo('base'); if (J) Object.assign(S, J); S.onboarded = true; S.toured = true; S.lang = l; S.theme = tm;
    S.tips = { today: 1, debts: 1, savings: 1, progress: 1 }; save(true); if (typeof applyTheme === 'function') applyTheme(); tab = 'today'; render(); scrollTo(0, 0); }, [lang, tema, J, MUT]);
  await pg.addStyleTag({ content: '#toast{display:none!important}' });
  await pg.waitForTimeout(900);
  return { ctx, pg, err };
}
// lo que pinta una caja, leído del estilo ya calculado
const CAJA = `const caja = (e, ps) => { const c = getComputedStyle(e, ps || null); return { fondo: c.backgroundColor, img: c.backgroundImage, sombra: c.boxShadow,
  borde: [c.borderTopWidth, c.borderRightWidth, c.borderBottomWidth, c.borderLeftWidth].join(' '), filtro: c.backdropFilter || c.webkitBackdropFilter || 'none', radio: c.borderTopLeftRadius,
  relleno: [c.paddingTop, c.paddingRight, c.paddingBottom, c.paddingLeft].join(' '), margen: [c.marginTop, c.marginBottom].join(' '), contenido: ps ? c.content : '' }; };`;
const limpia = k => /^rgba\(0, 0, 0, 0\)$|^transparent$/.test(k.fondo) && k.img === 'none' && k.sombra === 'none' && k.borde === '0px 0px 0px 0px' && k.filtro === 'none';
const pseudoLimpio = k => k.contenido === 'none' || k.contenido === 'normal' || (/^rgba\(0, 0, 0, 0\)$|^transparent$/.test(k.fondo) && k.img === 'none' && k.sombra === 'none' && k.borde === '0px 0px 0px 0px');

(async () => {
  if (!fs.existsSync(APP)) { console.log('no está ' + APP); process.exit(2); }
  const br = await chromium.launch({ executablePath: CHROME });
  for (const lang of ['es', 'en']) for (const W of [440, 390, 320]) for (const tema of ['light', 'dark']) for (const estado of [null, 'faltan-de-anotar']) {
    const et = `${lang}_${W}_${tema}_${estado || 'base'}`; const { ctx, pg, err } = await abrir(br, { lang, W, tema, estado });
    const m = await pg.evaluate(new Function(CAJA + `
      const d = document.querySelector('#view #dayTip'), b = document.querySelector('#view #hoyCajitas'); if (!d || !b) return { falta: !d ? 'dayTip' : 'hoyCajitas' };
      d.scrollIntoView({ block: 'center' });
      const r = d.getBoundingClientRect(), q = b.getBoundingClientRect(), tinta = x => { const g = document.createRange(); g.selectNodeContents(x); const R = [...g.getClientRects()].filter(z => z.width > 1); return R.length ? Math.min(...R.map(z => z.left)) : null; };
      const eb = d.querySelector('.eyebrow'), bd = d.querySelector('.body'); const H = document.documentElement;
      const con = caja(d); H.classList.add('v8-consejo-caja'); const sin = caja(d); if (!${MUT}) H.classList.remove('v8-consejo-caja');
      const vidSola = d.classList.contains('cr-vid'); d.classList.add('cr-vid'); const vid = caja(d); if (!vidSola) d.classList.remove('cr-vid');
      return { vid, vidSola, d: caja(d), antes: caja(d, '::before'), despues: caja(d, '::after'), r: [r.left, r.top, r.right, r.bottom], q: [q.left, q.right], eb: eb ? tinta(eb) : null, bd: bd ? tinta(bd) : null,
        margenCon: con.margen, margenSin: sin.margen, vw: H.clientWidth, taza: !!document.querySelector('#view #tipCard') };`));
    if (m.falta) { ok('pantalla', false, `${et}: no está #${m.falta}`); await ctx.close(); continue; }
    ok('sin-caja', limpia(m.d) && m.d.relleno === '0px 0px 0px 0px' && pseudoLimpio(m.antes) && pseudoLimpio(m.despues), `${et}: #dayTip pinta caja: ${JSON.stringify(m.d)}`);
    ok('al-ras', m.eb != null && m.bd != null && Math.abs(m.eb - m.q[0]) <= .6 && Math.abs(m.bd - m.q[0]) <= .6 && Math.abs(m.r[0] - m.q[0]) <= .6 && Math.abs(m.r[2] - m.q[1]) <= .6,
      `${et}: rótulo en ${m.eb}, texto en ${m.bd}, caja ${m.r[0]}–${m.r[2]}; el bloque va de ${m.q[0]} a ${m.q[1]}`);
    // vidrio: lo mismo con «menos transparencia» (se imita por CDP; si este Chromium no la imita, mt queda en false y se dice en el resumen)
    { let mt = false, vid2 = null; try { const cdp = await ctx.newCDPSession(pg); await cdp.send('Emulation.setEmulatedMedia', { features: [{ name: 'prefers-reduced-transparency', value: 'reduce' }] });
        const r2 = await pg.evaluate(new Function(CAJA + `const d = document.querySelector('#view #dayTip'), s = d.classList.contains('cr-vid'); d.classList.add('cr-vid'); const k = caja(d); if (!s) d.classList.remove('cr-vid'); return { k, mt: matchMedia('(prefers-reduced-transparency: reduce)').matches };`));
        mt = r2.mt; vid2 = r2.k; await cdp.send('Emulation.setEmulatedMedia', { features: [{ name: 'prefers-reduced-transparency', value: '' }] }); } catch (e) { mt = false; }
      if (mt) conMT++; if (m.vidSola) vidSolas++;
      ok('vidrio', limpia(m.vid) && (!mt || limpia(vid2)), `${et}: con cr-vid pinta ${JSON.stringify({ fondo: m.vid.fondo, filtro: m.vid.filtro })}; con menos transparencia (${mt ? 'imitada' : 'sin imitar'}) ${vid2 ? JSON.stringify({ fondo: vid2.fondo, filtro: vid2.filtro }) : '—'}`); }
    ok('margen', m.margenCon === m.margenSin, `${et}: margen ${m.margenCon} con la capa y ${m.margenSin} sin ella`);
    ok('pantalla', m.r[0] >= -.5 && m.r[2] <= m.vw + .5 && !m.taza && err.length === 0, `${et}: caja ${m.r[0]}–${m.r[2]} de ${m.vw}; taza ${m.taza}; errores ${err.join(' | ')}`);
    // pixeles: las esquinas de #dayTip contra el fondo de la página a su lado
    { await pg.waitForTimeout(300); const r = await pg.evaluate(() => { const d = document.querySelector('#view #dayTip'), z = d.getBoundingClientRect(), a = d.querySelector('.eyebrow').getBoundingClientRect(), b = d.querySelector('.body').getBoundingClientRect(); return [z.left, z.top, z.right, z.bottom, (a.bottom + b.top) / 2, b.top - a.bottom]; });
      // adentro: 4 px adentro del borde, a la altura del hueco entre el rótulo y el texto (r[4]; el hueco mide r[5]); afuera: 6 px más allá del borde
      const pares = [[r[0] + 4, r[4], r[0] - 6, r[4]], [r[2] - 4, r[4], r[2] + 6, r[4]]];
      const buf = await pg.screenshot(), p2 = await ctx.newPage();   // la foto se lee en una página aparte, con un canvas
      const col = await p2.evaluate(async ([b64, P, W]) => { const im = new Image(); im.src = 'data:image/png;base64,' + b64; await im.decode(); const c = document.createElement('canvas'); c.width = im.width; c.height = im.height;
        const g = c.getContext('2d'); g.drawImage(im, 0, 0); const k = im.width / W, px = (x, y) => { x = Math.round(x * k); y = Math.round(y * k); if (x < 0 || y < 0 || x >= im.width || y >= im.height) return null; return [...g.getImageData(x, y, 1, 1).data].slice(0, 3); };
        return P.map(p => [px(p[0], p[1]), px(p[2], p[3])]); }, [buf.toString('base64'), pares, W]); await p2.close();
      const cerca = (a, b) => a && b && Math.max(Math.abs(a[0] - b[0]), Math.abs(a[1] - b[1]), Math.abs(a[2] - b[2])) <= 3;
      const mal = col.filter(p => !cerca(p[0], p[1]));
      ok('pixeles', r[5] >= 4 && mal.length === 0, `${et}: hueco de ${r[5]} px; ${mal.length} de 2 lados con otro color que el fondo: ${JSON.stringify(mal)}`); }
    // la tarjeta de la taza, con la capa y sin ella
    const t2 = await pg.evaluate(new Function(CAJA + `
      justPaid = true; render(); const c = document.querySelector('#view #tipCard'), d = document.querySelector('#view #dayTip'); if (!c) return { falta: true, dia: !!d };
      const H = document.documentElement, tenia = H.classList.contains('v8-consejo-caja'); H.classList.remove('v8-consejo-caja'); const con = caja(c); H.classList.add('v8-consejo-caja'); const sin = caja(c); if (!tenia) H.classList.remove('v8-consejo-caja');
      return { con, sin, dia: !!d };`));
    ok('taza', !t2.falta && !t2.dia && JSON.stringify(t2.con) === JSON.stringify(t2.sin) && !limpia(t2.con), `${et}: ${JSON.stringify(t2).slice(0, 300)}`);
    await ctx.close();
  }
  await br.close();
  console.log(`consejo43${MUT ? ' [MUTANTE: capa apagada]' : ''}${process.env.APP ? ' [APP=' + process.env.APP + ']' : ''}: ` + Object.keys(cuenta).map(k => `${k} ${cuenta[k][0]} de ${cuenta[k][1]}`).join(' · ') + ` · total ${casos - fallas.length} de ${casos} · «menos transparencia» imitada en ${conMT} de ${cuenta.vidrio ? cuenta.vidrio[1] : 0} casos · cr-vid puesta sola en ${vidSolas}`);
  if (fallas.length) { console.log('fallan (' + fallas.length + '):'); fallas.slice(0, 40).forEach(f => console.log('  ' + f.slice(0, 420))); process.exit(1); }
})().catch(e => { console.error(String(e).slice(0, 500)); process.exit(2); });
