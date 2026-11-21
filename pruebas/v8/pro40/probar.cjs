// pruebas/v8/pro40/probar.cjs · spec 6v8.32 (fila 42): la pantalla del PRO «en viñetas», «Viñetas con ejemplo corto», sin el rótulo «Un ejemplo».
// Antes medía la fila 40 (6v8.30). Copiada de la prueba de la maqueta de Diseño (semana-16nov/pro/probar-pro.js, 16 nov) y de la de las viñetas
// (maqueta-vinetas/sin-rotulo/medir4.js, 17 nov): textos y orden de las viñetas, punto lleno y aro, 12 px entre viñetas; contra la app de esta rama (o APP=).
// Uso, desde pruebas/:  NODE_PATH=$(npm root -g) CHROME=… node v8/pro40/probar.cjs
//   SABOTAJE=1 4 px entre el nombre y la barrita · 2 una frase escrita a mano · 3 «de ₡X» en gris apagado · 4 las viñetas de «Lo que viene» en un renglón (se salen)
//   · 5 vuelve el rótulo «Un ejemplo» · 6 «Lo que viene» escondido · 7 «Ya está» sin su viñeta · 8 una clave nueva que no está en la lista aprobada
//   · 9 una frase pintada con CSS · 10 las viñetas de «Lo que viene» en otro orden · 11 viñetas pegadas (2 px) · 12 la viñeta de «Ya está» con aro
//   MUTANTE=1 la pantalla de antes (sin la capa 60). Todos tienen que salir en rojo.   SOLO=texto corre solo lo que trae ese texto en el nombre.
// Cómo mide: cajas de los elementos (px de CSS) para lo que cabe y los 8 px; el contraste, con el color de la letra contra el píxel más claro y el más oscuro
// del fondo real, leído de una foto con la letra escondida (fondo.py, con Pillow). Al final dice «X de Y».
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'), cp = require('child_process');
const { abrirPro, ANCHOS, PROPUESTAS, AQUI } = require('./comun.cjs');
const SAB = +(process.env.SABOTAJE || 0), SOLO = process.env.SOLO || '';
const TMP = path.join(require('os').tmpdir(), 'pro40-prueba'); fs.mkdirSync(TMP, { recursive: true });
const cssSab = { 1: '#sheet .pm-g{row-gap:4px!important}', 3: '#sheet .pm-de{color:#6E7585!important}', 4: '#sheet .pm-va li{white-space:nowrap!important}', 6: '#sheet .pm-viene{display:none!important}', 7: '#sheet .pm-ya{display:none!important}', 9: '#sheet .pf-price::after{content:" Pronto: tus propios escenarios."}', 11: '#sheet .pm-vin .pm-ul{row-gap:2px!important}', 12: '#sheet .pm-vin .pm-ya>li::before{background:none!important;border:1.5px solid var(--cr-muted)!important}' }[SAB] || '';   // 6 y 7 (segunda revisión, 16 nov): esconder una frase que la propuesta promete
const SA = { 440: [62, 34], 390: [47, 34], 320: [20, 0] };   // barras del iPhone: arriba y abajo (la hoja suma la de arriba a su barra de «Atrás»); Chromium no las tiene
// 8 = una clave nueva metida al diccionario fuera de NUEVAS y pintada en la pantalla · 9 = una frase pintada con CSS (::after)
const jsSab8 = "(function(){ I18N.es.pp_pronto='Pronto: guardá tus planes.'; I18N.en.pp_pronto='Soon: save your plans.'; const iv=setInterval(function(){ const b=document.querySelector('#sheet .pf-price'); if(!b||document.querySelector('#sheet [data-k=pp_pronto]')) return; const p=document.createElement('p'); p.dataset.k='pp_pronto'; p.textContent=I18N[S.lang==='en'?'en':'es'].pp_pronto; b.before(p); },100); setTimeout(function(){clearInterval(iv)},8000); })();";
// en la app no se cambia el código de la capa: el 2 cambia la frase ya pintada (cada vez que se abre la hoja) y el 8 pinta una clave de más
const jsSab5 = "(function(){ const iv=setInterval(function(){ const f=document.querySelector('#sheet .pm-vin>.pm-filas'); if(!f||document.querySelector('#sheet [data-k=pp_ex_t]')) return; const d=document.createElement('div'); d.className='pm-cab'; d.innerHTML='<div class=\\'pm-rot\\' data-k=\\'pp_ex_t\\'>'+I18N[S.lang==='en'?'en':'es'].pp_ex_t+'</div>'; f.before(d); },50); setTimeout(function(){clearInterval(iv)},8000); })();";
const jsSab10 = "(function(){ const iv=setInterval(function(){ const u=document.querySelector('#sheet .pm-va'); if(!u||u.dataset.sab) return; u.dataset.sab='1'; u.appendChild(u.firstElementChild); },50); setTimeout(function(){clearInterval(iv)},8000); })();";
const jsSab = SAB === 2 ? "(function(){ const iv=setInterval(function(){ const e=document.querySelector('#sheet [data-k=pp_v_ysi]'); if(e&&e.textContent!=='Pronto: tus propios escenarios.') e.textContent='Pronto: tus propios escenarios.'; },50); setTimeout(function(){clearInterval(iv)},8000); })();" : SAB === 8 ? jsSab8 : SAB === 5 ? jsSab5 : SAB === 10 ? jsSab10 : null;
const R = [], MED = []; let nOk = 0, nMal = 0;
const pone = (pantalla, nombre, ok, det) => { R.push({ pantalla, nombre, ok: !!ok, det: ok ? '' : det }); if (ok) nOk++; else { nMal++; console.log('  FALLA · ' + pantalla + ' · ' + nombre + ' · ' + String(det).slice(0, 400)); } };
const lum = c => { const v = c.slice(0, 3).map(x => x / 255).map(x => (x <= .03928 ? x / 12.92 : Math.pow((x + .055) / 1.055, 2.4))); return .2126 * v[0] + .7152 * v[1] + .0722 * v[2]; };
const razon = (a, b) => { const x = lum(a), y = lum(b); return (Math.max(x, y) + .05) / (Math.min(x, y) + .05); };

// ---- lo que se mide dentro de la página ----
function medir() {
  const sh = document.getElementById('sheet'), body = document.getElementById('sheetBody'), W = innerWidth, H = innerHeight, out = {};
  const vis = e => { const r = e.getBoundingClientRect(), cs = getComputedStyle(e); return r.width > 0 && r.height > 0 && cs.visibility !== 'hidden' && cs.display !== 'none'; };
  const caja = e => { const r = e.getBoundingClientRect(); return { x: r.left, y: r.top + sh.scrollTop, w: r.width, h: r.height }; };   // y: en el contenido de la hoja, no en la ventana
  // 1 · nada fuera de pantalla
  const fuera = []; for (const e of sh.querySelectorAll('*')) { if (!vis(e)) continue; const r = e.getBoundingClientRect(); if (r.left < -0.5 || r.right > W + 0.5) fuera.push(e.className + ' ' + Math.round(r.left) + '–' + Math.round(r.right)); }
  const cortado = []; for (const e of sh.querySelectorAll('button, .pm-amt, .pm-de, .pm-rot, .pm-nada, .pm-gn, .pm-ul > li, h3, p')) if (vis(e) && (e.scrollWidth > e.clientWidth + 1 || (e.tagName === 'BUTTON' && e.scrollHeight > e.clientHeight + 1))) cortado.push((e.className || e.tagName) + ' «' + e.textContent.trim().slice(0, 30) + '»');
  out.fuera = fuera; out.cortado = cortado; out.scrollX = [document.documentElement.scrollWidth, sh.scrollWidth, W];
  // 2 · piezas: textos sueltos, barritas, puntos y botones de abajo (las filas que se tocan son contenedores, no piezas)
  const P = [];
  const add = (e, tipo) => { if (vis(e)) P.push(Object.assign(caja(e), { tipo, que: (e.dataset.k || e.className || e.tagName) + ' «' + e.textContent.trim().slice(0, 24) + '»', fila: (e.closest('.pm-g') ? [...body.querySelectorAll('.pm-g')].indexOf(e.closest('.pm-g')) : -1) })); };
  for (const e of body.querySelectorAll('h3, p, .pm-rot, .pm-nada, .pm-ul > li, .pm-gn > span[data-k], .pm-amt, .pm-de')) add(e, 'texto');
  for (const e of body.querySelectorAll('.bg-b')) add(e, 'barra'); for (const e of body.querySelectorAll('.bg-dot')) add(e, 'punto');
  for (const e of body.querySelectorAll('.pf-two button')) add(e, 'boton');
  const atras = sh.querySelector('.full-bar .onb-back'); if (atras && vis(atras)) P.push(Object.assign(caja(atras), { tipo: 'atras', que: 'atras', fila: -1 }));
  out.piezas = P;
  const bl = body.querySelector('.pm-hoy .pm-filas'); out.bloque = bl ? caja(bl) : null;
  out.lado = Math.min(...P.filter(p => p.tipo !== 'atras').map(p => Math.min(p.x, W - (p.x + p.w))));
  // 3 · botones
  out.botones = [...sh.querySelectorAll('button')].filter(vis).map(b => ({ que: (b.dataset.action || b.dataset.pmToca || b.className) + ' «' + b.textContent.trim().slice(0, 20) + '»', w: b.getBoundingClientRect().width, h: b.getBoundingClientRect().height }));
  // 4 · frases: todo texto visible está en un data-k o un data-num, y dice lo que dice el diccionario
  const dec = s => { const d = document.createElement('div'); d.innerHTML = s; return d.textContent; };
  const suelto = [], mal = [], claves = new Set(); const w = document.createTreeWalker(body, NodeFilter.SHOW_TEXT); let n;
  while ((n = w.nextNode())) { if (!n.textContent.trim() || !vis(n.parentElement)) continue; if (!n.parentElement.closest('[data-k], [data-num]')) suelto.push(n.textContent.trim().slice(0, 40)); }
  for (const e of body.querySelectorAll('[data-k]')) { const k = e.dataset.k, v = e.dataset.v ? JSON.parse(e.dataset.v) : undefined; if (vis(e)) claves.add(k);   // solo lo que se ve cuenta como dicho
    if (I18N.es[k] === undefined || I18N.en[k] === undefined) { mal.push(k + ': no está en los dos idiomas'); continue; }
    const esp = dec(t(k, v)); if (e.textContent !== esp) mal.push(k + ': dice «' + e.textContent + '» y el diccionario «' + esp + '»');
    if (/[—–]/.test(I18N.es[k] + I18N.en[k])) mal.push(k + ': trae raya larga'); }
  for (const e of body.querySelectorAll('[data-num]')) if (e.textContent !== pfSigned(+e.dataset.num)) mal.push('cifra: dice «' + e.textContent + '» y debía «' + pfSigned(+e.dataset.num) + '»');
  if (/⟨/.test(body.textContent)) mal.push('hay una clave sin frase');
  const N = window.__v8Pro40 ? window.__v8Pro40.NUEVAS : { es: { pp_all_t: 1, pp_now_t: 1, pp_next_t: 1, pp_v_resp: 1, pp_v_tel: 1, pp_v_par: 1, pp_v_ysi: 1 }, en: {} }, solo = false;
  for (const k of Object.keys(N.es)) { if (!N.en[k] || (N.en[k] === N.es[k] && k !== 'pp_all_t')) mal.push(k + ': sin inglés propio');   /* pp_all_t es el nombre: igual en los dos (6v8.32) */ if (!solo && !claves.has(k)) mal.push(k + ': clave nueva que no se ve'); if (solo && claves.has(k)) mal.push(k + ': texto nuevo en la propuesta que no lleva ninguno'); }
  // 4b · «sin texto nuevo» se mide contra el diccionario de ANTES de la capa (la capa le agrega claves al I18N en memoria), y contra texto pintado con CSS
  // 4c · solo las claves aprobadas para esta pantalla (6v8.32): una clave de más, aunque esté en los dos idiomas, es texto sin aprobar
  const OK = ['pp_all_t', 'pp_now_t', 'pp_off_1', 'g_casa', 'pf_g_gus', 'bg_de', 'bg_over', 'pp_next_t', 'pp_v_resp', 'pp_v_tel', 'pp_v_par', 'pp_v_ysi', 'pp_off_price', 'pf_on', 'pf_off', 'pp_off_no'];
  if (I18N.es.pp_next_ysi !== undefined || I18N.en.pp_next_ysi !== undefined) mal.push('pp_next_ysi: salió con la fila 42 y sigue en el diccionario');
  for (const k of claves) if (!OK.includes(k)) mal.push(k + ': no es de las claves aprobadas para esta pantalla');
  const antes = window.__ANTES_CAPA; if (solo && antes) for (const k of claves) if (!antes.es.includes(k) || !antes.en.includes(k)) mal.push(k + ': se ve y no estaba en el diccionario de la app antes de la capa');
  for (const e of [body, ...body.querySelectorAll('*')]) { if (!vis(e)) continue; for (const ps of ['::before', '::after']) { const c = getComputedStyle(e, ps).content; if (c && c !== 'none' && c !== 'normal' && /[A-Za-zÀ-ÿ]{3,}/.test(c)) suelto.push('CSS ' + ps + ': ' + c.slice(0, 40)); } }
  out.suelto = suelto; out.mal = mal; out.claves = [...claves]; out.idioma = S.lang;
  // 5 · lo que viene: texto y nada más
  const v = body.querySelector('.pm-viene'); out.viene = v ? { n: v.querySelectorAll('button, a, [data-action], [tabindex], [role=button], .chev').length, txt: v.textContent, cursor: [...v.querySelectorAll('*')].map(e => getComputedStyle(e).cursor).filter(c => c === 'pointer').length } : null;
  out.texto = body.textContent;
  // 5b · viñetas (6v8.32): las claves de cada lista en su orden, los rótulos en su orden, punto lleno de 8 px en «Ya está», aro en «Lo que viene», 12 px entre viñetas
  const lis = s => [...body.querySelectorAll(s + ' > li')].filter(vis);
  const vin = e => { const b = getComputedStyle(e, '::before'); return { w: parseFloat(b.width), h: parseFloat(b.height), fondo: b.backgroundColor, borde: parseFloat(b.borderTopWidth), radio: b.borderTopLeftRadius }; };
  const entre = L => L.slice(1).map((e, i) => +(e.getBoundingClientRect().top - L[i].getBoundingClientRect().bottom).toFixed(1));
  const ya = lis('.pm-ya'), va = lis('.pm-va');
  out.vin = { ya: ya.map(e => (e.querySelector('[data-k]') || {}).dataset ? e.querySelector('[data-k]').dataset.k : '?'), va: va.map(e => (e.querySelector('[data-k]') || {}).dataset ? e.querySelector('[data-k]').dataset.k : '?'),
    rots: [...body.querySelectorAll('.pm-rot')].filter(vis).map(e => e.dataset.k), puntoYa: ya.map(vin), puntoVa: va.map(vin), entre: entre(ya).concat(entre(va)), sangria: [...ya, ...va].map(e => parseFloat(getComputedStyle(e).paddingLeft)) };
  // 6 · las barritas, del mismo largo; el botón de activar, a la vista
  out.rieles = [...body.querySelectorAll('.pm-riel')].map(e => e.getBoundingClientRect().width);
  const b = body.querySelector('[data-action=pf-toggle]'), rb = b.getBoundingClientRect(); out.activar = { abajo: rb.bottom, alto: H, max: sh.scrollHeight - sh.clientHeight, y: rb.top + sh.scrollTop, hc: sh.clientHeight };
  out.alto = { hoja: sh.scrollHeight, ventana: H, barra: (sh.querySelector('.full-bar') || sh).getBoundingClientRect().height };
  return out;
}
// textos para el contraste: cada renglón de cada texto, con su color y el alto de la letra
function textos() {
  const sh = document.getElementById('sheet'), L = [];
  const w = document.createTreeWalker(sh, NodeFilter.SHOW_TEXT); let n, i = 0;
  while ((n = w.nextNode())) { if (!n.textContent.trim()) continue; const e = n.parentElement, cs = getComputedStyle(e); if (cs.visibility === 'hidden' || cs.display === 'none') continue;
    const r = document.createRange(); r.selectNodeContents(n);
    for (const q of r.getClientRects()) if (q.width > 1 && q.height > 1) L.push({ i: i++, x: q.left, y: q.top, w: q.width, h: q.height, color: cs.color, px: parseFloat(cs.fontSize), peso: +cs.fontWeight, que: n.textContent.trim().slice(0, 28) }); }
  return L;
}

async function contraste(pg, pantalla, h) {
  // fotos con la letra escondida, bajando la hoja por tramos; cada texto se mide en la foto donde queda entero y debajo de la barra de «Atrás»
  const st = await pg.addStyleTag({ content: '#sheet, #sheet *{color:transparent!important;-webkit-text-fill-color:transparent!important;text-shadow:none!important;caret-color:transparent!important}' });
  await pg.evaluate(() => { for (const s of document.querySelectorAll('style')) if (s.textContent.includes('color:transparent!important;-webkit-text-fill-color')) s.disabled = true; });
  const info = await pg.evaluate(() => { const sh = document.getElementById('sheet'); return { max: sh.scrollHeight - sh.clientHeight, barra: (sh.querySelector('.full-bar') || sh).getBoundingClientRect().bottom }; });
  const fotos = [], vistos = new Map(); let k = 0;
  for (let y = 0; ; y += h - info.barra - 60) {
    const yy = Math.min(y, Math.max(0, info.max));
    await pg.evaluate(v => { document.getElementById('sheet').scrollTop = v; }, yy); await pg.waitForTimeout(120);
    const T = await pg.evaluate(textos);
    await pg.evaluate(() => { for (const s of document.querySelectorAll('style')) if (s.textContent.includes('color:transparent!important;-webkit-text-fill-color')) s.disabled = false; });
    const png = path.join(TMP, 'f' + process.pid + '-' + (k++) + '.png'); await pg.screenshot({ path: png });
    await pg.evaluate(() => { for (const s of document.querySelectorAll('style')) if (s.textContent.includes('color:transparent!important;-webkit-text-fill-color')) s.disabled = true; });
    const cajas = [];
    for (const t of T) { const arriba = t.que.includes('Atrás') || t.que.includes('Back') ? 0 : info.barra; if (t.y < arriba || t.y + t.h > h) continue; const id = t.que + '|' + Math.round(t.x) + '|' + Math.round(t.y + yy); if (vistos.has(id)) continue; t.i = vistos.size; vistos.set(id, t); cajas.push({ i: t.i, x: t.x, y: t.y, w: t.w, h: t.h }); }
    fotos.push({ png, esc: 2, cajas });
    if (yy >= info.max) break;
  }
  await pg.evaluate(() => { for (const s of document.querySelectorAll('style')) if (s.textContent.includes('color:transparent!important;-webkit-text-fill-color')) s.remove(); document.getElementById('sheet').scrollTop = 0; });
  const res = JSON.parse(cp.spawnSync('python3', [path.join(AQUI, 'fondo.py')], { input: JSON.stringify(fotos), maxBuffer: 1 << 26 }).stdout.toString() || '{}');
  for (const f of fotos) try { fs.unlinkSync(f.png); } catch (e) {}
  const bajos = []; let peor = 99, n = 0;
  for (const t of vistos.values()) { const f = res[String(t.i)]; if (!f) { bajos.push('sin medir: ' + t.que); continue; } n++;
    const m = /rgba?\(([^)]+)\)/.exec(t.color), c = m[1].split(/[, /]+/).map(Number); if (c.length > 3 && c[3] < 1) { bajos.push('letra con transparencia: ' + t.que); continue; }
    const r = Math.min(razon(c, f.claro), razon(c, f.oscuro)); if (r < peor) peor = r; if (r < 4.5) bajos.push('«' + t.que + '» ' + r.toFixed(2) + ':1'); }
  return { bajos, peor, n };
}

function ochoPx(m) {
  const P = m.piezas, mal = [], MIN = 7.5;
  for (let i = 0; i < P.length; i++) for (let j = i + 1; j < P.length; j++) { const a = P[i], b = P[j]; if (a.tipo === 'atras' || b.tipo === 'atras') continue;
    const ox = Math.min(a.x + a.w, b.x + b.w) - Math.max(a.x, b.x), oy = Math.min(a.y + a.h, b.y + b.h) - Math.max(a.y, b.y);
    if (ox > 1 && oy > 1) { mal.push('se montan: ' + a.que + ' y ' + b.que); continue; }
    if (ox > 1 && -oy < MIN) mal.push(a.que + ' y ' + b.que + ': ' + (-oy).toFixed(1) + ' px de alto');
    if (oy > 1 && -ox < MIN) mal.push(a.que + ' y ' + b.que + ': ' + (-ox).toFixed(1) + ' px de ancho'); }
  if (m.bloque) for (const p of P.filter(p => p.fila >= 0)) { const d = Math.min(p.x - m.bloque.x, m.bloque.x + m.bloque.w - (p.x + p.w), p.y - m.bloque.y, m.bloque.y + m.bloque.h - (p.y + p.h)); if (d < MIN) mal.push(p.que + ' a ' + d.toFixed(1) + ' px del borde del bloque'); }
  return mal;
}

(async () => {
  const br = await chromium.launch(process.env.CHROME ? { executablePath: process.env.CHROME } : {}); const t0 = Date.now();
  console.log('Prueba de la pantalla del PRO en viñetas (6v8.32)' + (process.env.MUTANTE === '1' ? ' · MUTANTE 1' : '') + (SAB ? ' · SABOTAJE ' + SAB : '') + (SOLO ? ' · SOLO ' + SOLO : ''));
  // ---- A · cada pantalla: 2 propuestas × 3 anchos × día y noche × español e inglés ----
  for (const [prop, nombreProp] of PROPUESTAS) for (const [w, h] of ANCHOS) for (const tema of ['dark', 'light']) for (const idioma of ['es', 'en']) {
    const pantalla = `${nombreProp} · ${w} · ${tema === 'dark' ? 'noche' : 'día'} · ${idioma}`; if (SOLO && !(prop + ' ' + pantalla).includes(SOLO)) continue;
    const [ctx, pg] = await abrirPro(br, { tema, w, h, propuesta: prop, idioma, cssExtra: cssSab, jsCambia: jsSab });
    const m = await pg.evaluate(medir);
    const debe = ['pp_all_t', 'pp_now_t', 'pp_off_1', 'pp_next_t', 'pp_v_resp', 'pp_v_tel', 'pp_v_par', 'pp_v_ysi', 'pp_off_price'], faltan = debe.filter(k => !m.claves.includes(k));
    pone(pantalla, 'la pantalla es la de las viñetas, está en su idioma y se ven sus ' + debe.length + ' frases, sin «Un ejemplo» ni el título de antes', m.idioma === idioma && !faltan.length && m.rieles.length === 2 && !m.claves.includes('pp_ex_t') && !m.claves.includes('pp_off_t'), JSON.stringify([m.idioma, 'no se ven: ' + faltan.join(', '), m.rieles.length, m.claves.filter(k => k === 'pp_ex_t' || k === 'pp_off_t')]));
    const V = m.vin, pYa = V.puntoYa, pVa = V.puntoVa, lleno = p => p.w === 8 && p.h === 8 && p.radio === '50%' && !/rgba\(0, 0, 0, 0\)|transparent/.test(p.fondo), aro = p => p.w === 8 && p.h === 8 && p.radio === '50%' && p.borde >= 1 && /rgba\(0, 0, 0, 0\)|transparent/.test(p.fondo);
    pone(pantalla, 'rótulos «Ya está» y «Lo que viene», en ese orden; «Ya está» con pp_off_1 y «Lo que viene» con sus cuatro viñetas en orden', JSON.stringify(V.rots) === '["pp_now_t","pp_next_t"]' && JSON.stringify(V.ya) === '["pp_off_1"]' && JSON.stringify(V.va) === '["pp_v_resp","pp_v_tel","pp_v_par","pp_v_ysi"]', JSON.stringify([V.rots, V.ya, V.va]));
    pone(pantalla, 'viñetas: punto lleno de 8 px en «Ya está», aro en «Lo que viene», 24 px de sangría, 12 px entre viñetas', pYa.length === 1 && pYa.every(lleno) && pVa.length === 4 && pVa.every(aro) && V.sangria.every(x => x === 24) && V.entre.length === 3 && V.entre.every(g => Math.abs(g - 12) < 0.6), JSON.stringify([pYa, pVa, V.sangria, V.entre]));
    pone(pantalla, 'nada fuera de pantalla ni cortado', !m.fuera.length && !m.cortado.length && m.scrollX[0] <= m.scrollX[2] && m.scrollX[1] <= m.scrollX[2], JSON.stringify([m.fuera, m.cortado, m.scrollX]));
    pone(pantalla, 'margen de 16 px o más a cada lado', m.lado >= 15.5, m.lado);
    const o = ochoPx(m); pone(pantalla, '8 px o más entre dos cosas', !o.length, o.join(' · '));
    const bt = m.botones.filter(b => b.h < 44 || b.w < 44); pone(pantalla, 'botones de 44 px o más (' + m.botones.length + ')', m.botones.length >= 3 && !bt.length, JSON.stringify(bt));
    pone(pantalla, 'toda frase sale del diccionario, en los dos idiomas', !m.suelto.length && !m.mal.length, JSON.stringify([m.suelto, m.mal]));
    pone(pantalla, '«Lo que viene» es solo texto: sin botón, sin flecha, sin fecha', m.viene && m.viene.n === 0 && m.viene.cursor === 0 && !/\d|›|>/.test(m.viene.txt), JSON.stringify(m.viene));
    // 6v8.32: «Lo que viene» nombra el respaldo, otro teléfono y la pareja (votado); pegar lo del banco no está votado y no sale
    pone(pantalla, 'no promete pegar lo del banco', !/pegar|banco|bank|paste/i.test(m.texto), m.texto.slice(0, 200));
    pone(pantalla, 'las dos barritas miden lo mismo', Math.max(...m.rieles) - Math.min(...m.rieles) < 0.6 && Math.min(...m.rieles) >= 80, JSON.stringify(m.rieles));
    // con las barras del iPhone simuladas en la cuenta: el botón baja lo que mide la barra de arriba y lo visible termina antes de la de abajo
    const conBarras = m.activar.abajo + SA[w][0] <= m.activar.alto - SA[w][1]; MED.push({ pantalla, abajo: Math.round(m.activar.abajo), conBarras: Math.round(m.activar.abajo + SA[w][0]), visible: m.activar.alto - SA[w][1], seVe: conBarras });
    if (w >= 390) pone(pantalla, '«Activar el PRO» se ve sin bajar, contando las barras del iPhone', conBarras, JSON.stringify(m.activar));
    else pone(pantalla, '«Activar el PRO» se alcanza bajando la hoja', m.activar.y + 52 <= m.activar.max + m.activar.hc, JSON.stringify(m.activar));
    const c = await contraste(pg, pantalla, h);
    pone(pantalla, 'contraste de 4,5:1 o más en los ' + c.n + ' textos (el más bajo: ' + c.peor.toFixed(2) + ':1)', c.n >= 15 && !c.bajos.length, c.bajos.join(' · '));
    pone(pantalla, 'sin errores de consola', !pg._err.length, pg._err.join(' | '));
    await ctx.close();
  }
  // ---- B · el ejemplo no se toca y dice las cifras aprobadas (dos grupos) ----
  if (!SOLO || 'Viñetas · casos'.includes(SOLO)) {
    const pantalla = 'Viñetas · casos'; const [ctx, pg] = await abrirPro(br, { tema: 'dark', w: 440, h: 956, apagado: true, cssExtra: cssSab, jsCambia: jsSab });
    const a = await pg.evaluate(() => { const f = document.querySelector('#sheet .pm-filas'); return { n: f.querySelectorAll('button, a, [data-action], [tabindex], .chev').length, filas: [...f.querySelectorAll('.pm-g')].map(g => g.querySelector('.pm-gn').textContent + '|' + g.querySelector('.pm-amt').textContent + '|' + g.querySelector('.pm-de').textContent + '|' + parseFloat(g.querySelector('.bg-b i').style.width).toFixed(1) + '%|' + g.querySelector('.bg-b').classList.contains('over')), antes: localStorage.getItem('homecoming.v7.proto') }; });
    pone(pantalla, 'las filas del ejemplo no son botones', a.n === 0, a.n);
    const esp = ['Casa|₡100,000|de ₡300,000|66.7%|false', 'Gustitos|−₡8,900|te pasaste|100.0%|true'];
    pone(pantalla, 'las dos filas dicen lo esperado (Casa y Gustitos, las cifras del 1 nov)', JSON.stringify(a.filas) === JSON.stringify(esp), JSON.stringify(a.filas));
    await pg.click('#sheet .pm-g:nth-child(1)'); await pg.waitForTimeout(300);
    const d = await pg.evaluate(() => ({ abierta: sheetOpen(), txt: document.querySelector('#sheet .pm-g:nth-child(1) .pm-amt').textContent, ls: localStorage.getItem('homecoming.v7.proto') }));
    pone(pantalla, 'tocar una fila no cambia nada ni guarda nada', d.abierta && d.txt === '₡100,000' && d.ls === a.antes, JSON.stringify([d.abierta, d.txt]));
    await pg.click('#sheet [data-action=sheet-back]'); await pg.waitForTimeout(700);
    pone(pantalla, '«Ahora no» cierra la pantalla', !(await pg.evaluate(() => sheetOpen())), 'sigue abierta');
    await pg.evaluate(() => document.querySelector('#view [data-action=pf-pro]').click()); await pg.waitForTimeout(800);
    await pg.click('#sheet [data-action=pf-toggle]'); await pg.waitForTimeout(900);
    pone(pantalla, '«Activar el PRO» prende el PRO, como hoy', await pg.evaluate(() => proOn()), 'no prendió');
    pone(pantalla, 'sin errores de consola', !pg._err.length, pg._err.join(' | ')); await ctx.close();
    const [c2, p2] = await abrirPro(br, { estado: 'pro', tema: 'dark', w: 440, h: 956, cssExtra: cssSab, jsCambia: jsSab });
    pone(pantalla, 'con el PRO prendido el botón dice «Apagar el PRO»', (await p2.evaluate(() => document.querySelector('#sheet [data-action=pf-toggle]').textContent)) === 'Apagar el PRO', ''); await c2.close();
    // en dólares, las mismas cifras entre 500 (6ag): $200 de $600 y −$18
    const [c3, p3] = await abrirPro(br, { estado: 'dolares', tema: 'dark', w: 440, h: 956, cssExtra: cssSab, jsCambia: jsSab });
    const f3 = await p3.evaluate(() => [...document.querySelectorAll('#sheet .pm-g')].map(g => g.querySelector('.pm-gn').textContent + '|' + g.querySelector('.pm-amt').textContent + '|' + g.querySelector('.pm-de').textContent));
    pone(pantalla, 'en dólares: Casa $200 de $600 y Gustitos −$18', JSON.stringify(f3) === JSON.stringify(['Casa|$200|de $600', 'Gustitos|−$18|te pasaste']), JSON.stringify(f3)); await c3.close();
  }
  await br.close();
  const total = nOk + nMal; console.log(`\n${nOk} de ${total} en verde` + (nMal ? ` · ${nMal} en rojo` : '') + ` · ${Math.round((Date.now() - t0) / 1000)} s` + (SAB ? ` · SABOTAJE ${SAB}` : ''));
  for (const x of MED.filter(x => / · noche · es$/.test(x.pantalla))) console.log(`  botón «Activar el PRO» · ${x.pantalla}: termina en ${x.abajo}; con la barra de arriba, ${x.conBarras} de ${x.visible} visibles · ${x.seVe ? 'se ve' : 'hay que bajar'}`);
  fs.writeFileSync(path.join(TMP, 'resultado' + (SAB ? '-sabotaje' + SAB : '') + (SOLO ? '-solo' : '') + '.json'), JSON.stringify({ ok: nOk, total, R, MED }, null, 1));
  process.exit(nMal ? 1 : 0);
})();
