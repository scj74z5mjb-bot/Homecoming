// lib.cjs · spec 6v8.29 (fila 39). Copiado de la maqueta de Diseño (semana-16nov/recorrido/maqueta/lib.js, 16 nov), sin las capas: mide la app de esta rama.
// Cambios frente a la maqueta: abrirCapa ya no inyecta ajuste.js ni rehecho.js; los sabotajes prenden interruptores de la app (data-rec39off, window.__v8Rec39*).
// Lo usan auditar.js (las reglas de geometría), probar.js (comportamiento y texto) y fotos.js. Un navegador a la vez.
const fs = require('fs'), path = require('path');
const S0 = '';
const { abrir, pestana } = require(path.join(__dirname, 'hm.cjs'));
const AQUI = __dirname;
const ALTO = { 320: 568, 360: 740, 375: 667, 390: 844, 393: 852, 402: 874, 414: 896, 430: 932, 440: 956 };
// arreglo del 17 nov (regla 9 de la capa 59) · la barra de estado del iPhone, SIMULADA (Chromium no la tiene; no comprobado en iPhone): su alto por ancho de pantalla.
//   sim 'env':    env(safe-area-inset-top) de verdad, por CDP (Emulation.setSafeAreaInsetsOverride, solo Chromium; como pruebas/v7661test.py). Nada más se toca: el body
//                 toma su relleno (6p), el encabezado sus 48 px de aire (6p.1 a) y --rec39-barra su valor por defecto. Es la que prueba la cadena entera.
//   sim 'cuerpo': lo mismo con CSS, sin CDP: body{padding-top}, .brand-bar{padding-top:48px} y :root{--rec39-barra}.
//   sim 'raiz':   la simulación de Diseño del 16 nov (:root{padding-top}): la app de base no sabe de la barra; solo la capa 59, por --rec39-barra.
const BARRA = { 440: 62, 390: 47, 320: 20 };
async function simBarra(pg, w, sim) {
  const b = BARRA[w]; if (!b) throw new Error('no hay barra simulada para el ancho ' + w); if (!['env', 'cuerpo', 'raiz'].includes(sim)) throw new Error('simulación de barra desconocida: ' + sim);
  if (sim === 'env') { const cdp = await pg.context().newCDPSession(pg); await cdp.send('Emulation.setSafeAreaInsetsOverride', { insets: { top: b, topMax: b, left: 0, right: 0, bottom: 0, bottomMax: 0 } }); }
  else await pg.addStyleTag({ content: sim === 'raiz' ? `:root{padding-top:${b}px;--rec39-barra:${b}px}` : `:root{--rec39-barra:${b}px}body{padding-top:${b}px!important}.brand-bar{padding-top:48px!important}` });
  await pg.waitForTimeout(300);
  // la simulación tiene que haber entrado: el body (env, cuerpo) o :root (raiz) llevan el relleno de la barra
  const hay = await pg.evaluate(() => [parseFloat(getComputedStyle(document.body).paddingTop) || 0, parseFloat(getComputedStyle(document.documentElement).paddingTop) || 0]);
  if (Math.round(hay[sim === 'raiz' ? 1 : 0]) !== b) throw new Error(`la barra simulada (${sim}) no entró: el relleno mide ${hay.join(' / ')} y se esperaban ${b} px`);
  return b;
}

// (en la maqueta, capa elegía la propuesta; aquí se mide siempre la app)
async function abrirCapa(br, o) {
  const [ctx, pg] = await abrir(br, o);
  // MUTANTE=1 apaga las dos capas de la fila 39 (58 y 59): la app vuelve a como estaba antes del voto
  if (process.env.MUTANTE === '1') await pg.evaluate(() => { window.__v8Rec39 = false; });
  if (o.sabotaje) await pg.addStyleTag({ content: o.sabotaje.css || '' });
  if (o.sabotaje && o.sabotaje.js) await pg.evaluate(o.sabotaje.js);
  return [ctx, pg];
}

// el recorrido quieto: la tarjeta a la vista, sin viaje de la página ni fundidos a medias
async function quieto(pg, ms) {
  const t0 = Date.now();
  for (;;) {
    const ok = await pg.evaluate(() => {
      if (!(typeof tourI === 'number' && tourI >= 0)) return 'cerrado';
      const c = document.getElementById('tour'), L = document.getElementById('tourLayer');
      if (c.hidden || L.hidden) return false;
      if (tourVjOn || tourScB) return false;
      if (getComputedStyle(c).opacity !== '1') return false;
      const an = [...L.querySelectorAll('*'), c].some(e => e.getAnimations().some(a => a.playState === 'running'));
      return !an;
    });
    if (ok === 'cerrado') return false;
    if (ok) break;
    if (Date.now() - t0 > (ms || 6000)) break;
    await pg.waitForTimeout(60);
  }
  await pg.waitForTimeout(120);
  // y quieto de verdad: la app vuelve a acomodar la página unos 400 ms después de llegar (un ResizeObserver llama a tourGo). Se espera a que lo iluminado,
  // el marco, la tarjeta y la página no cambien durante 600 ms seguidos (tope: 4 s)
  const firma = () => pg.evaluate(() => { if (!(typeof tourI === 'number' && tourI >= 0)) return 'cerrado'; const e = tourEl(), r = e ? e.getBoundingClientRect() : null, h = document.getElementById('tourHole').getBoundingClientRect(), c = document.getElementById('tour').getBoundingClientRect();
    return [tourI, tourScB ? 1 : 0, tourVjOn ? 1 : 0, r ? r.top.toFixed(1) : '', r ? r.height.toFixed(1) : '', h.top.toFixed(1), h.height.toFixed(1), c.top.toFixed(1), Math.round(scrollY)].join('/'); });
  let ant = await firma(), igual = 0; const t1 = Date.now();
  while (igual < 4 && Date.now() - t1 < 4000) { await pg.waitForTimeout(150); const f = await firma(); if (f === 'cerrado') return false; if (f === ant && !/^\d+\/1|^\d+\/\d\/1/.test(f)) igual++; else { igual = 0; ant = f; } }
  return true;
}
const cerrar = pg => pg.evaluate(() => { try { if (tourI >= 0) endTour(); } catch (e) {} try { closeSheet(true); } catch (e) {} });
// abre el recorrido como lo abre el «?» de la pestaña (startTour(tb, 0)); 'entrar' = como al terminar Armá tu plan (startTour() con S.toured apagado)
async function iniciar(pg, tb) {
  await cerrar(pg); await pg.waitForTimeout(250);
  await pg.evaluate(tb => {
    if (tb === 'entrar') { S.toured = false; delete S.tourStep; delete S.tips; tab = 'today'; save(); render(); scrollTo(0, 0); startTour(); }
    else startTour(tb, 0);
  }, tb);
  return quieto(pg);
}
// «Siguiente» con un clic de verdad
async function siguiente(pg) {
  const antes = await pg.evaluate(() => [tourI, tourTab].join());
  const b = pg.locator('#tourNext'); if (!(await b.isVisible())) return false;
  await b.click();
  const t0 = Date.now();
  for (;;) { const a = await pg.evaluate(() => typeof tourI === 'number' && tourI >= 0 ? [tourI, tourTab].join() : 'cerrado'); if (a !== antes) break; if (Date.now() - t0 > 3000) break; await pg.waitForTimeout(50); }
  return quieto(pg);
}

// ---------------------------------------------------------------- la medida de un paso (corre dentro de la página)
function medirEnPagina() {
  if (!(typeof tourI === 'number' && tourI >= 0)) return null;
  const R = b => ({ x: +b.left.toFixed(1), y: +b.top.toFixed(1), r: +b.right.toFixed(1), b: +b.bottom.toFixed(1), w: +b.width.toFixed(1), h: +b.height.toFixed(1) });
  const rc = e => e ? R(e.getBoundingClientRect()) : null;
  const vis = e => !!e && !e.hidden && e.getClientRects().length > 0 && getComputedStyle(e).visibility !== 'hidden' && +getComputedStyle(e).opacity > 0.05;
  const nom = e => e ? (e.id ? '#' + e.id : e.tagName.toLowerCase() + (e.classList.length ? '.' + [...e.classList].slice(0, 2).join('.') : '')) : '';
  const x = tourL[tourI]; let el = null; try { el = tourEl(); } catch (e) {}
  const hole = document.getElementById('tourHole'), card = document.getElementById('tour'), nav = document.querySelector('nav.tabs'), L = document.getElementById('tourLayer'), view = document.getElementById('view');
  const vw = innerWidth, vh = innerHeight, H = vis(hole) && !L.classList.contains('nf') ? rc(hole) : null, C = rc(card), E = rc(el);
  const enBarra = !!(el && el.closest('.tabs'));
  // tinta de un texto: las cajas de cada línea
  // solo lo que se ve: un renglón dentro de algo que recorta (overflow) se recorta a esa caja (los carretes de las cifras llevan números escondidos debajo)
  const CL = new Map(), clipDe = p => { if (CL.has(p)) return CL.get(p); let q = null; for (let e = p; e && e !== document.body; e = e.parentElement) { const s = getComputedStyle(e); if (s.overflowY !== 'visible' || s.overflowX !== 'visible') { const r = e.getBoundingClientRect(); q = q ? [Math.max(q[0], r.left), Math.max(q[1], r.top), Math.min(q[2], r.right), Math.min(q[3], r.bottom)] : [r.left, r.top, r.right, r.bottom]; } } CL.set(p, q); return q; };
  const lineas = (raiz, fuera) => { const o = [], w = document.createTreeWalker(raiz, NodeFilter.SHOW_TEXT); for (let n = w.nextNode(); n; n = w.nextNode()) { if (!n.nodeValue.trim()) continue; const p = n.parentElement; if (!p || (fuera && fuera(p)) || !vis(p)) continue; if (p.closest('.tp-fuera,.lg-oculto,[hidden]')) continue; const g = document.createRange(); g.selectNodeContents(n); const c = clipDe(p); for (const q of g.getClientRects()) { let x = q.left, y = q.top, r = q.right, b = q.bottom; if (c) { x = Math.max(x, c[0]); y = Math.max(y, c[1]); r = Math.min(r, c[2]); b = Math.min(b, c[3]); } if (r - x > 1 && b - y > 1) o.push({ t: n.nodeValue.trim().slice(0, 30), p, x, y, r, b }); } } return o; };
  // un bloque con caja a la vista: borde, fondo o sombra propios
  const conCaja = e => { const s = getComputedStyle(e); const a = c => { const m = /rgba?\(([^)]+)\)/.exec(c); if (!m) return 0; const p = m[1].split(',').map(parseFloat); return p.length > 3 ? p[3] : 1; };
    return (parseFloat(s.borderTopWidth) > 0 && a(s.borderTopColor) > .04) || a(s.backgroundColor) > .04 || s.backgroundImage !== 'none' || (s.boxShadow && s.boxShadow !== 'none'); };
  // ---- la franja entre el marco y la tarjeta, y lo que asoma en ella
  let gap = null, franja = null, asoma = [];
  if (H) {
    if (C.y >= H.b - .5) { gap = C.y - H.b; franja = [H.b, C.y]; } else if (H.y >= C.b - .5) { gap = H.y - C.b; franja = [C.b, H.y]; } else gap = -1;
    if (franja && franja[1] - franja[0] > 1 && !enBarra) {
      const x0 = Math.min(H.x, C.x), x1 = Math.max(H.r, C.r), y0 = franja[0] + 1, y1 = franja[1] - 1, calza = document.querySelector('.rec39-calza');
      const tapado = calza && vis(calza);
      if (!tapado) {
        for (const e of view.querySelectorAll('*')) {
          if (!vis(e) || (el && (el === e || el.contains(e)))) continue; if (e.closest('.tp-fuera,.lg-oculto')) continue;
          const b = e.getBoundingClientRect(); if (b.width < 24 || b.height < 12 || b.right < x0 + 16 || b.left > x1 - 16) continue; if (!conCaja(e)) continue;
          const otra = !(el && e.contains(el)) && (parseFloat(getComputedStyle(e).borderTopLeftRadius) || 0) >= 12, abajo = C.y >= H.b - .5;   // otra tarjeta (no la que contiene a lo iluminado): cuenta también si su borde cae hasta 24 px dentro del marco
          const z0 = otra && abajo ? y0 - 24 : y0, z1 = otra && !abajo ? y1 + 24 : y1;
          if (b.top > z0 && b.top < z1) asoma.push({ q: 'borde de arriba de ' + nom(e), y: +b.top.toFixed(1) });
          if (b.bottom > z0 && b.bottom < z1) asoma.push({ q: 'borde de abajo de ' + nom(e), y: +b.bottom.toFixed(1) });
        }
        for (const q of lineas(view, p => el && el.contains(p))) { if (q.r < x0 || q.x > x1) continue; const dentro = Math.min(q.b, y1) - Math.max(q.y, y0); if (dentro > 2) asoma.push({ q: 'texto «' + q.t + '»', y: +q.y.toFixed(1) }); }
      }
    }
  }
  // ---- globos (.tour-tag) y sus vecinos
  const globos = [...document.querySelectorAll('.tour-tag')].filter(vis).map(g => {
    const b = g.getBoundingClientRect(), txt = g.textContent.replace(/\s+/g, ' ').trim(), cont = el || view, cerca = [];
    for (const q of lineas(cont, p => g.contains(p))) { const dx = Math.max(0, q.x - b.right, b.left - q.r), dy = Math.max(0, q.y - b.bottom, b.top - q.b), d = Math.hypot(dx, dy); if (d < 40) cerca.push({ t: q.t, d: +d.toFixed(1), dx: +dx.toFixed(1), dy: +dy.toFixed(1) }); }
    const norm = s => s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[^a-z0-9 ]/g, ' ').replace(/\s+/g, ' ').trim();
    const pal = norm(txt).split(' '), pares = []; for (let i = 0; i + 1 < pal.length; i++) pares.push(pal[i] + ' ' + pal[i + 1]);
    const repite = lineas(cont, p => g.contains(p)).filter(q => Math.abs(q.y - b.bottom) < 60 || Math.abs(q.b - b.top) < 60).filter(q => pares.some(p => norm(q.p.textContent).includes(p))).map(q => q.p.textContent.replace(/\s+/g, ' ').trim().slice(0, 40));
    return { t: txt, r: R(b), cerca: cerca.sort((a, b) => a.d - b.d).slice(0, 3), repite: [...new Set(repite)] };
  });
  // ---- la barra
  const navR = rc(nav), tabs = nav ? [...nav.querySelectorAll('.tab')].map(b => { const lab = lineas(b)[0], ic = b.querySelector('svg'); return { t: b.textContent.trim(), on: b.classList.contains('on'), tab: b.dataset.tab || 'anotar', r: rc(b), lab: lab ? { x: +lab.x.toFixed(1), r: +lab.r.toFixed(1), y: +lab.y.toFixed(1), b: +lab.b.toFixed(1) } : null, ic: rc(ic) }; }) : [];
  // ---- el corte: si el marco no llega al final de lo iluminado, ¿por dónde corta?
  let corte = null, corteArr = null;
  if (H && E && !enBarra) {
    const fuera = lineas(el).filter(q => q.y > H.b - 2 || q.b < H.y + 2);
    const tintaU = u => { const ls = lineas(u); u.querySelectorAll('img,svg,.tp-q').forEach(d => { if (vis(d)) { const b = d.getBoundingClientRect(); ls.push({ y: b.top, b: b.bottom }); } }); return ls.length ? { top: Math.min(...ls.map(q => q.y)), bottom: Math.max(...ls.map(q => q.b)) } : null; };
    const filas = () => [...el.querySelectorAll('button,.row-btn,.sw-row,li,.cajita')].filter(vis).filter(u => u.getBoundingClientRect().height < 220).map(tintaU);
    // arreglo del 17 nov (regla 10 de la capa 59) · el corte por arriba: si hay tinta de lo iluminado encima del marco, el filo de arriba tampoco parte una fila ni queda a menos de 5 px de la tinta
    const arriba = lineas(el).filter(q => q.b < H.y + 2);
    // 6v8.34 b (18 nov, regla 8 «el monto adentro»): por arriba se mide la TINTA de cada renglón (lo pintado de las letras, con measureText), no su caja.
    // La caja de un número grande lleva aire encima de las cifras: entre el rótulo y «₡1,800,000» hay 9 px de caja y ningún corte cabría con 3 + 8.
    // Por abajo (corte) sigue la caja, como antes.
    const cv = (window.__rec39cv = window.__rec39cv || document.createElement('canvas').getContext('2d'));
    const tintaDe = q => { const cs = getComputedStyle(q.p); cv.font = cs.font; const t = (q.p.textContent || q.t).trim(), mt = cv.measureText(t);
      if (!mt.fontBoundingBoxAscent) return q; const arr = Math.max(0, mt.fontBoundingBoxAscent - mt.actualBoundingBoxAscent), aba = Math.max(0, mt.fontBoundingBoxDescent - mt.actualBoundingBoxDescent);
      return { ...q, y: q.y + arr, b: q.b - aba }; };
    if (arriba.length) { const y = H.y + 1.5; corteArr = { y: H.y, unidadPartida: filas().filter(b => b && b.top < y - 2 && b.bottom > y + 2).length, tinta: lineas(el).map(tintaDe).filter(q => q.b > y - 4.5 && q.y < y + 6.5).map(q => q.t), fuera: arriba.length }; }
    if (fuera.length) {
      const y = H.b - 1.5;
      const unidades = filas().filter(b => b && b.top < y - 2 && b.bottom > y + 2);
      const tinta = lineas(el).filter(q => q.y < y + 4.5 && q.b > y - 6.5).map(q => q.t);   // tinta a menos de 5 px del filo de adentro del marco (o debajo de él)
      corte = { y: H.b, seVe: +((Math.min(E.b, H.b) - Math.max(E.y, H.y)) / E.h * 100).toFixed(0), unidadPartida: unidades.length, tinta, fuera: fuera.length };
    }
  }
  const btn = [...card.querySelectorAll('button')].filter(vis).map(b => ({ t: b.textContent.trim(), r: rc(b) }));
  const cab = document.querySelector('header'), hdr = cab && vis(cab) ? rc(cab) : null;
  return { i: tourI, n: tourL.length, tb: tourTab, tab, sel: x.sel, kt: x.t, kb: x.b, titulo: document.getElementById('tourT').textContent, texto: document.getElementById('tourB').textContent, cuenta: document.getElementById('tourN').textContent,
    lado: card.dataset.side, cls: card.className, vw, vh, el: E, hueco: H, tarjeta: C, tarjetaCorta: card.scrollHeight > card.clientHeight + 1, gap: gap == null ? null : +gap.toFixed(1), asoma, globos, nav: navR, tabs, enBarra, corte, corteArr, btn, hdr,
    pulso: [...document.querySelectorAll('.tour-tap,.sw-tdot')].filter(vis).map(rc), mnTot: vis(document.getElementById('mnTot')), bgCard: vis(document.getElementById('bgCard')), modo: document.documentElement.dataset.rec39modo || '' };
}
// dónde está en la pantalla lo que la frase nombra (lista de selectores o de funciones en texto): corre en la página
function nombradoEnPagina(lista) {
  const vis = e => !!e && !e.hidden && e.getClientRects().length > 0 && getComputedStyle(e).visibility !== 'hidden' && +getComputedStyle(e).opacity > 0.05;
  const hole = document.getElementById('tourHole'), card = document.getElementById('tour'), H = hole.getBoundingClientRect(), C = card.getBoundingClientRect();
  return lista.map(q => {
    let es = []; try { es = q.fn ? (0, eval)('(' + q.fn + ')')() : [...document.querySelectorAll(q.sel)]; } catch (e) { return { n: q.n, error: String(e) }; }
    es = (es || []).filter(vis);
    if (!es.length) return { n: q.n, hay: 0 };
    const tinta = e => { let x = 1e9, y = 1e9, r = -1e9, b = -1e9, n = 0; const mete = q => { if (q.width > 1 && q.height > 1) { x = Math.min(x, q.left); y = Math.min(y, q.top); r = Math.max(r, q.right); b = Math.max(b, q.bottom); n++; } };
      const clip = p => { let q = null; for (let a = p; a && a !== document.body; a = a.parentElement) { const s = getComputedStyle(a); if (s.overflowY !== 'visible' || s.overflowX !== 'visible') { const r = a.getBoundingClientRect(); q = q ? [Math.max(q[0], r.left), Math.max(q[1], r.top), Math.min(q[2], r.right), Math.min(q[3], r.bottom)] : [r.left, r.top, r.right, r.bottom]; } } return q; };
      const w = document.createTreeWalker(e, NodeFilter.SHOW_TEXT); for (let t = w.nextNode(); t; t = w.nextNode()) { if (!t.nodeValue.trim() || !vis(t.parentElement)) continue; const g = document.createRange(); g.selectNodeContents(t); const c = clip(t.parentElement); [...g.getClientRects()].forEach(q => { let x = q.left, y = q.top, r = q.right, b = q.bottom; if (c) { x = Math.max(x, c[0]); y = Math.max(y, c[1]); r = Math.min(r, c[2]); b = Math.min(b, c[3]); } mete({ left: x, top: y, right: r, bottom: b, width: r - x, height: b - y }); }); }
      e.querySelectorAll('img,svg,canvas,.tp-q').forEach(d => { if (vis(d)) mete(d.getBoundingClientRect()); });
      return n ? { left: x, top: y, right: r, bottom: b, width: r - x, height: b - y } : e.getBoundingClientRect(); };
    const r = es.map(e => { const b = tinta(e), A = Math.max(1, b.width * b.height);
      const ih = Math.max(0, Math.min(b.right, H.right) - Math.max(b.left, H.left)) * Math.max(0, Math.min(b.bottom, H.bottom) - Math.max(b.top, H.top));
      const ic = Math.max(0, Math.min(b.right, C.right) - Math.max(b.left, C.left)) * Math.max(0, Math.min(b.bottom, C.bottom) - Math.max(b.top, C.top));
      return { dentro: +(ih / A).toFixed(2), tapado: +(ic / A).toFixed(2), y: +b.top.toFixed(1), b: +b.bottom.toFixed(1) }; });   // y, b: dónde está, para ver cuánto le falta al filo del marco
    return { n: q.n, hay: es.length, mejor: r.sort((a, b) => b.dentro - a.dentro)[0], min: q.min || 1 };
  });
}

// ---------------------------------------------------------------- las reglas de la auditoría (cada una puede fallar)
// Devuelve la lista de defectos de un paso: [{ regla, que }]. m = medirEnPagina(); nombrado = nombradoEnPagina(...) o null.
const MIN = 8;
function reglas(m, nombrado) {
  const D = [], f = (regla, que) => D.push({ regla, que });
  const H = m.hueco, C = m.tarjeta, n1 = v => Math.round(v * 10) / 10, B = m.barra || 0;   // m.barra: el alto de la barra de estado simulada (auditar.cjs, BARRAS=); sin ella, 0
  if (!H) { f('fuera', 'no hay marco: lo que el paso ilumina no se ve'); return D; }
  // 1 · marco cortado por el borde de la pantalla, o a menos de 8 px
  { const q = []; if (H.x < MIN - .5) q.push('izquierda ' + n1(H.x)); if (m.vw - H.r < MIN - .5) q.push('derecha ' + n1(m.vw - H.r)); if (H.y < MIN + B - .5) q.push('arriba ' + n1(H.y) + (B ? ' (la barra de estado mide ' + B + ')' : '')); if (m.vh - H.b < MIN - .5) q.push('abajo ' + n1(m.vh - H.b));
    if (q.length) f('marco-borde', 'el marco queda a menos de 8 px del borde de la pantalla' + (B ? ' o de la barra de estado' : '') + ': ' + q.join(', ') + ' px'); }
  // 2 · menos de 8 px entre marco y tarjeta
  if (m.gap != null && m.gap < MIN - .5) f('marco-tarjeta', m.gap < 0 ? 'la tarjeta y el marco se enciman' : 'entre el marco y la tarjeta hay ' + n1(m.gap) + ' px');
  // 3 · la tarjeta tapa lo iluminado o lo que su frase nombra
  { const ix = Math.max(0, Math.min(H.r, C.r) - Math.max(H.x, C.x)) * Math.max(0, Math.min(H.b, C.b) - Math.max(H.y, C.y)); if (ix > 4) f('tapa', 'la tarjeta pisa ' + Math.round(ix) + ' px² del marco');
    (nombrado || []).forEach(q => { if (q.error) f('tapa', 'lo nombrado «' + q.n + '»: ' + q.error); else if (!q.hay) f('tapa', 'la frase nombra «' + q.n + '» y no está en la pantalla'); else if (q.mejor.dentro < .9) f('tapa', 'la frase nombra «' + q.n + '» y queda fuera del marco (' + Math.round(q.mejor.dentro * 100) + ' % adentro' + (q.mejor.tapado > .05 ? '; la tarjeta tapa ' + Math.round(q.mejor.tapado * 100) + ' %' : '') + ')'); }); }
  // 4 · pedazos de otra cosa asomando entre el marco y la tarjeta
  if (m.asoma.length) f('asoma', 'entre el marco y la tarjeta asoma: ' + [...new Set(m.asoma.map(a => a.q))].slice(0, 3).join('; '));
  // 5 y 6 · globos
  m.globos.forEach(g => { const c = g.cerca.filter(v => v.d < MIN - .5); if (c.length) f('globo-pegado', 'el globo «' + g.t + '» queda a ' + c[0].d + ' px de «' + c[0].t + '»');
    if (g.repite.length) f('globo-repite', 'el globo «' + g.t + '» repite el renglón vecino «' + g.repite[0] + '»');
    if (g.r.x < MIN - .5 || m.vw - g.r.r < MIN - .5) f('fuera', 'el globo «' + g.t + '» queda a menos de 8 px del borde'); });
  // 7 · algo fuera de la pantalla
  { if (C.x < -.5 || C.r > m.vw + .5 || C.y < -.5 || C.b > m.vh + .5) f('fuera', 'la tarjeta se sale de la pantalla (' + [C.x, C.y, C.r, C.b].map(n1).join(', ') + ')');
    if (B && C.y < B - .5) f('fuera', 'la tarjeta queda dentro de la barra de estado (' + n1(C.y) + ' px; la barra mide ' + B + ')');
    if (m.tarjetaCorta) f('fuera', 'el texto de la tarjeta no cabe en ella');
    m.btn.forEach(b => { if (b.r.x < C.x - .5 || b.r.r > C.r + .5 || b.r.b > C.b + .5 || b.r.h < 43.5) f('fuera', 'el botón «' + b.t + '» se sale de la tarjeta o mide menos de 44 px de alto (' + n1(b.r.h) + ')'); });
    if (H.x < -.5 || H.r > m.vw + .5 || H.y < -.5 || H.b > m.vh + .5) f('fuera', 'el marco se sale de la pantalla'); }
  // 8 · la barra: a medio ver, o con la pestaña que no toca, o (paso de la barra) el marco encima de un lugar vecino
  if (m.nav) { const N = m.nav, esperada = m.tb === 'pro' ? 'savings' : m.tb, on = m.tabs.find(t => t.on);
    if (N.b > m.vh + .5 || N.y < 0) f('barra', 'la barra se sale de la pantalla');
    if (C.b > N.y + .5 && C.y < N.b - .5) f('barra', 'la tarjeta tapa ' + n1(Math.min(C.b, N.b) - Math.max(C.y, N.y)) + ' px de la barra (se ve a medias)');
    if (!m.enBarra && H.b > N.y + .5) f('barra', 'el marco baja ' + n1(H.b - N.y) + ' px sobre la barra');
    if (!on || on.tab !== esperada) f('barra', 'la pestaña marcada es «' + (on ? on.t : 'ninguna') + '» y el recorrido es de ' + esperada);
    if (m.enBarra) m.tabs.forEach(t => { const cx = (t.r.x + t.r.r) / 2, esEl = m.el && cx > m.el.x && cx < m.el.r; if (esEl) return;   // el lugar iluminado no es su propio vecino
      if (t.lab) { const d = Math.max(t.lab.x - H.r, H.x - t.lab.r); if (d < MIN - .5) f('barra', 'el marco queda a ' + n1(d) + ' px de la palabra «' + t.t + '»'); }
      if (t.on) { const d = Math.max(t.r.x - H.r, H.x - t.r.r); if (d < 1.5) f('barra', 'el marco pisa la píldora de la pestaña marcada «' + t.t + '» (' + n1(d) + ' px)'); } }); }
  // 9 · cortado
  if (m.corte) { if (m.corte.unidadPartida) f('cortado', 'el marco corta una fila por la mitad (se ve ' + m.corte.seVe + ' % de lo iluminado)'); else if (m.corte.tinta.length) f('cortado', 'el filo del marco queda a menos de 5 px de «' + m.corte.tinta[0] + '»'); }
  if (m.corteArr) { if (m.corteArr.unidadPartida) f('cortado', 'el marco corta una fila por la mitad, por arriba'); else if (m.corteArr.tinta.length) f('cortado', 'el filo de arriba del marco queda a menos de 5 px de «' + m.corteArr.tinta[0] + '»'); }
  return D;
}
const REGLAS = ['marco-borde', 'marco-tarjeta', 'tapa', 'asoma', 'globo-pegado', 'globo-repite', 'fuera', 'barra', 'cortado'];

module.exports = { abrir, pestana, abrirCapa, quieto, cerrar, iniciar, siguiente, medirEnPagina, nombradoEnPagina, reglas, REGLAS, ALTO, BARRA, simBarra, AQUI, S0 };
