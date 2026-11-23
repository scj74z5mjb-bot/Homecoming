// spec 6v8.57 (P141, WCAG 2.2.2; Wil 23 nov 20:26:27Z «Sí, así») · la pausa de la franja de la bienvenida. Sale con 1 si algo falla.
// Teléfono nuevo, 440/390/360/320, día y noche (inglés a 440 y 320). Mide:
//  a. el botón está fijo abajo a la derecha (12 px de los bordes, sin área segura), 44 × 44, dice fl_pause al lector, aria-pressed false;
//  b. la franja se mueve antes de tocar y sigue moviéndose a los 8 s (ya no para sola);
//  c. tocarlo: nada se mueve en 1 s, ninguna animación sin fin corriendo, dice fl_play, aria-pressed true, el ícono cambia;
//  d. tema e idioma con la franja en pausa: la franja nueva sigue en pausa y el botón dice fl_play del idioma nuevo;
//  e. tocarlo otra vez: se mueve; f. el círculo no toca texto y los 44 px no tocan ningún enlace ni botón;
//  g. en pausa, «Empezar» saca los dibujos y llega al nombre, donde no hay botón; Atrás vuelve con la franja en pausa;
//  h. con «Reducir movimiento» no hay botón; i. en Hoy no hay botón; j. sin errores de consola.
// Uso (desde pruebas/): node v8/franja-pausa.cjs   (APP=ruta; ANCHOS=440,320; MUTANTE=1 apaga la capa → tiene que fallar)
const { chromium } = require('playwright'); const path = require('path');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html'); const MUT = process.env.MUTANTE === '1';
const ALTO = { 320: 568, 360: 780, 390: 844, 440: 956 }; const ANCHOS = (process.env.ANCHOS || '440,390,360,320').split(',').map(Number);
const CAJAS = () => [...document.querySelectorAll('#view .fl-cielo .fl-obj')].slice(0, 12).map(o => { const r = o.getBoundingClientRect(); return [r.left, r.top]; });
const dif = (a, b) => a.length && a.length === b.length ? Math.max(...a.map((p, i) => Math.max(Math.abs(p[0] - b[i][0]), Math.abs(p[1] - b[i][1])))) : NaN;
const BOTON = () => { const b = document.querySelector('#view .fl-pausa'); if (!b) return null; const r = b.getBoundingClientRect(), i = b.querySelector('i'), ci = getComputedStyle(i);
  return { box: [r.left, r.top, r.right, r.bottom], W: innerWidth, H: innerHeight, label: b.getAttribute('aria-label'), pressed: b.getAttribute('aria-pressed'), icono: ci.borderLeftWidth + '/' + ci.borderRightWidth + '/' + ci.borderTopWidth,
    pause: t('fl_pause'), play: t('fl_play'), visible: getComputedStyle(b).display !== 'none' }; };
const CHOQUES = () => { const b = document.querySelector('#view .fl-pausa'); if (!b) return null; const r = b.getBoundingClientRect(); const c = [r.left + 8, r.top + 8, r.right - 8, r.bottom - 8];
  const cruza = (q, x) => q.right > x[0] && q.left < x[2] && q.bottom > x[1] && q.top < x[3]; const out = [];
  const w = document.createTreeWalker(document.querySelector('#view'), NodeFilter.SHOW_TEXT); let n; while ((n = w.nextNode())) { if (!n.textContent.trim() || b.contains(n)) continue; const g = document.createRange(); g.selectNodeContents(n); for (const q of g.getClientRects()) if (q.width > 0 && cruza(q, c)) out.push('texto «' + n.textContent.trim().slice(0, 20) + '»'); }
  document.querySelectorAll('#view a, #view button, #view [role=button], #view select, #view input').forEach(e => { if (e === b) return; const q = e.getBoundingClientRect(); if (q.width > 0 && cruza(q, [r.left, r.top, r.right, r.bottom])) out.push('toque ' + (e.textContent.trim().slice(0, 20) || e.tagName)); });
  return out; };
(async () => { const br = await chromium.launch({ executablePath: process.env.CHROME || undefined }); const fallas = []; let comprob = 0; const ok = (c, m) => { comprob++; if (!c) fallas.push(m); };
  const nueva = async (w, th, lang, reduce) => { const ctx = await br.newContext({ viewport: { width: w, height: ALTO[w] }, serviceWorkers: 'block', reducedMotion: reduce ? 'reduce' : 'no-preference', hasTouch: false }); const pg = await ctx.newPage(); pg.__err = [];
    pg.on('pageerror', e => pg.__err.push(String(e.message).slice(0, 150))); pg.on('console', m => { if (m.type() === 'error' && !/favicon/.test(m.text())) pg.__err.push(m.text().slice(0, 150)); });
    if (MUT) await pg.addInitScript(() => { window.__v8FranjaPausa = false; });
    await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof render === 'function', null, { timeout: 20000 });
    await pg.evaluate(([th, lang]) => { S.theme = th; S.lang = lang; applyTheme(); render(); }, [th, lang]); await pg.waitForTimeout(1200); return [ctx, pg]; };
  const mueve = async pg => { const a = await pg.evaluate(CAJAS); await pg.waitForTimeout(400); const b = await pg.evaluate(CAJAS); return dif(a, b); };
  const vivas = pg => pg.evaluate(() => { const c = document.querySelector('#view .fl-cielo'); return c ? c.getAnimations({ subtree: true }).filter(x => x.effect.getTiming().iterations === Infinity && x.playState !== 'paused').length : -1; });
  const casos = []; for (const w of ANCHOS) for (const th of ['light', 'dark']) casos.push([w, th, 'es']); for (const w of [440, 320]) if (ANCHOS.includes(w)) casos.push([w, 'light', 'en']);
  for (const [w, th, lang] of casos) { const k = `${w} ${th} ${lang}`; const [ctx, pg] = await nueva(w, th, lang); try {
      let B = await pg.evaluate(BOTON); ok(!!B && B.visible, `${k}: no hay botón de pausa`);
      if (B) { ok(Math.abs(B.box[2] - (B.W - 12)) <= 0.5 && Math.abs(B.box[3] - (B.H - 12)) <= 0.5, `${k}: el botón no está a 12 px de la esquina (${B.box.map(Math.round)})`);
        ok(Math.abs(B.box[2] - B.box[0] - 44) <= 0.5 && Math.abs(B.box[3] - B.box[1] - 44) <= 0.5, `${k}: el botón no mide 44 × 44`);
        ok(B.label === B.pause && B.pressed === 'false', `${k}: antes de tocar dice «${B.label}» / ${B.pressed}`); }
      let d = await mueve(pg); ok(d > 0.5, `${k}: la franja no se mueve al abrir (${d})`);
      if (w === 440 && th === 'light' && lang === 'es') { await pg.waitForTimeout(7000); d = await mueve(pg); ok(d > 0.5, `${k}: a los 8 s la franja ya no se mueve (${d})`); }
      const ch = await pg.evaluate(CHOQUES); ok(ch && ch.length === 0, `${k}: el botón choca con ${ch && ch.join(', ')}`);
      const ico0 = B && B.icono;
      // c. pausar
      if (B) await pg.click('#view .fl-pausa');
      await pg.waitForTimeout(100); d = await mueve(pg); ok(d <= 0.5, `${k}: en pausa se movió ${d} px`); ok((await vivas(pg)) === 0, `${k}: en pausa quedan animaciones corriendo`);
      B = await pg.evaluate(BOTON); ok(B && B.label === B.play && B.pressed === 'true' && B.icono !== ico0, `${k}: en pausa dice «${B && B.label}» / ${B && B.pressed} (ícono ${B && B.icono})`);
      // d. tema e idioma en pausa
      await pg.click('[data-action=theme]'); await pg.waitForTimeout(400); await pg.click('#langPill'); await pg.waitForTimeout(600);
      d = await mueve(pg); ok(d <= 0.5, `${k}: después de tema e idioma la franja se mueve (${d})`);
      B = await pg.evaluate(BOTON); ok(B && B.label === B.play && B.pressed === 'true', `${k}: después de tema e idioma el botón dice «${B && B.label}»`);
      // e. seguir
      if (B) await pg.click('#view .fl-pausa'); await pg.waitForTimeout(100); d = await mueve(pg); ok(d > 0.5, `${k}: «Seguir» no la mueve (${d})`);
      B = await pg.evaluate(BOTON); ok(B && B.label === B.pause && B.pressed === 'false', `${k}: después de seguir dice «${B && B.label}»`);
      // g. pausa y «Empezar»; Atrás
      if (B) await pg.click('#view .fl-pausa'); await pg.waitForTimeout(100);
      await pg.click('#view [data-action=onb-next]'); await pg.waitForTimeout(150);
      ok((await pg.evaluate(() => document.querySelectorAll('#view .fl-obj[data-salida]').length)) > 0, `${k}: en pausa «Empezar» no saca los dibujos`);
      await pg.waitForTimeout(900); ok((await pg.evaluate(() => onbStep)) === 1, `${k}: «Empezar» no llega al nombre`); ok(!(await pg.evaluate(BOTON)), `${k}: en la pantalla del nombre hay botón de pausa`);
      await pg.goBack().catch(() => {}); await pg.waitForTimeout(900); ok((await pg.evaluate(() => onbStep)) === 0, `${k}: Atrás no vuelve a la bienvenida`);
      d = await mueve(pg); ok(d <= 0.5, `${k}: después de Atrás la franja ya no está en pausa (${d})`);
      ok(!pg.__err.length, `${k}: errores de consola ${pg.__err.join(' | ')}`);
    } catch (e) { fallas.push(`${k}: ${String(e.message).slice(0, 200)}`); } await ctx.close(); }
  // h. reducir movimiento
  { const [ctx, pg] = await nueva(440, 'light', 'es', true); ok(!(await pg.evaluate(BOTON)), 'reducir: hay botón de pausa'); ok(!pg.__err.length, 'reducir: errores de consola'); await ctx.close(); }
  // i. en Hoy
  { const [ctx, pg] = await nueva(390, 'light', 'es'); await pg.evaluate(() => { onbData.debt = 570000; onbData.pay = 50000; onbData.sal = 520000; onbData.hw = 40; onbData.day = '30'; onbFinish(); }); await pg.waitForTimeout(1200);
    ok(!(await pg.evaluate(BOTON)), 'Hoy: hay botón de pausa'); await ctx.close(); }
  await br.close(); console.log(JSON.stringify({ prueba: 'franja-pausa', mutante: MUT, comprobaciones: comprob, pasan: comprob - fallas.length, fallas: fallas.slice(0, 40) }, null, 1)); process.exit(fallas.length ? 1 : 0); })();
