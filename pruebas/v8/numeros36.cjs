// spec 6v8.67 (P208, Wil 24 nov 06:20:31Z, «Números a 36»): en la bienvenida el número de #onbIn en 36/700 y el campo de 64 px;
// el ₡ crece con el número (capa 66) y el número empieza después; si no cabe, la letra baja de 4 en 4 hasta 20 y después a 17, como ya hacía la capa 07; «Día de pago»
// del mismo alto con su letra de 20; el nombre, el rótulo y la caja de vidrio quedan igual; los botones bajan 8 px; el error, debajo.
// Llega por los toques de la persona («Empezar», «Saltar», «Siguiente», «Otro número», la píldora del idioma y el botón del tema) y compara
// cada pantalla con la capa apagada (window.__v8Numeros36=false) en la misma app. La letra esperada se calcula aparte: un <span> con la
// letra del campo mide el número y el símbolo en 36, 32, 28, 24, 20 y 17, y gana la más grande que cabe en el campo.
// 440×956, 390×844 y 320×568, día y noche, ES y EN. Con el teclado del iPhone (378 px a 440×956) dice dónde queda el botón; no falla por eso.
// MUTANTE=1 (la capa apagada), MUTANTE=2 (la letra no baja) y MUTANTE=3 (el símbolo no crece) tienen que fallar. Sale con 1 si algo falla.
const { chromium } = require('playwright');
const path = require('path');
const APP = path.resolve(__dirname, '../../app/index.html');
const MUT = process.env.MUTANTE || '';
const ANCHOS = (process.env.ANCHOS || '440,390,320').split(',').map(Number);
const TEMAS = (process.env.TEMAS || 'light,dark').split(',');
const IDIOMAS = (process.env.IDIOMAS || 'es,en').split(',');
const ALTO = { 440: 956, 390: 844, 320: 568 };
const R = {}; const fallas = []; let n = 0; const notas = [];
const ok = (k, c, d) => { R[k] = R[k] || [0, 0]; R[k][1]++; n++; if (c) R[k][0]++; else fallas.push(k + ': ' + d); };

function medir() {
  // y en la página (con lo que bajó la pantalla): a 320×568 el navegador sube la página para que el campo con el foco se vea
  const r = e => { if (!e) return null; const q = e.getBoundingClientRect(); return q.width || q.height ? { x: +q.left.toFixed(1), y: +(q.top + scrollY).toFixed(1), w: +q.width.toFixed(1), h: +q.height.toFixed(1) } : null; };
  const i = document.getElementById('onbIn'), nm = document.getElementById('onbName'), d = document.getElementById('onbDay'), e = document.getElementById('onbErr');
  const s = i && i.parentElement && i.parentElement.classList.contains('mn-amt') ? i.parentElement.querySelector(':scope>.mn-sym') : null;
  const bt = [...document.querySelectorAll('#view [data-action="onb-next"]')].find(x => x.offsetParent);
  const bl = document.querySelector('#view .bv-bloque'), lb = i ? document.querySelector(`label[for="onbIn"]`) : null;
  const ci = i && getComputedStyle(i), cb = bl && getComputedStyle(bl);
  // la letra esperada, medida aparte con un <span> que copia la letra del campo
  let esperada = null, anchos = null;
  if (i && i.value) {
    const sp = document.createElement('span'); sp.style.cssText = 'position:absolute;left:-9999px;top:0;white-space:pre;visibility:hidden';
    sp.style.fontFamily = ci.fontFamily; sp.style.fontWeight = ci.fontWeight; sp.style.letterSpacing = ci.letterSpacing; sp.style.fontVariantNumeric = ci.fontVariantNumeric;
    document.body.appendChild(sp); anchos = {};
    const cs = s && getComputedStyle(s);
    const base = 16, bord = parseFloat(ci.borderLeftWidth) || 0, chico = innerWidth < 360 && !!i.closest('.two'), pad = chico ? Math.min(base, 8) : base;
    const cuerpo = i.getBoundingClientRect().width - 2 * bord - parseFloat(ci.paddingRight);
    for (const f of [36, 32, 28, 24, 20, 17]) {
      sp.style.fontSize = f + 'px'; sp.textContent = i.value; const tw = sp.getBoundingClientRect().width;
      let sw = 0; if (s) { sp.style.fontFamily = cs.fontFamily; sp.style.fontWeight = cs.fontWeight; sp.style.letterSpacing = cs.letterSpacing; sp.textContent = s.textContent; sw = sp.getBoundingClientRect().width;
        sp.style.fontFamily = ci.fontFamily; sp.style.fontWeight = ci.fontWeight; sp.style.letterSpacing = ci.letterSpacing; }
      const libre = cuerpo - pad - (s ? sw + 6 : 0); anchos[f] = [+tw.toFixed(1), +libre.toFixed(1)];
      if (esperada === null && tw <= libre + 0.5) esperada = f;
    }
    if (esperada === null) esperada = 17; sp.remove();
  }
  const a = document.activeElement;
  return { vw: innerWidth, sw: document.documentElement.scrollWidth, campo: r(i), valor: i && i.value, fs: i && ci.fontSize, lh: i && ci.lineHeight, fw: i && ci.fontWeight,
    corta: i ? i.scrollWidth > i.clientWidth + 0.5 : null, borde: i && ci.borderLeftWidth, bordeColor: i && ci.borderLeftColor,
    sym: r(s), symFs: s && getComputedStyle(s).fontSize, padIzq: i && parseFloat(ci.paddingLeft),
    err: e && e.textContent.trim() ? { t: e.textContent.trim(), r: r(e) } : null, dia: r(d), diaFs: d && getComputedStyle(d).fontSize,
    boton: r(bt), bloque: r(bl), vidrio: cb && cb.backgroundColor, filtro: cb && (cb.backdropFilter || cb.webkitBackdropFilter), rotulo: r(lb),
    nombre: r(nm), nombreFont: nm && getComputedStyle(nm).font, esperada, anchos, foco: a && (a.id || a.tagName), lang: typeof S === 'object' ? S.lang : null };
}

async function recorrido(br, W, tema, lang, apagada) {
  const ctx = await br.newContext({ serviceWorkers: 'block', viewport: { width: W, height: ALTO[W] }, colorScheme: tema, reducedMotion: 'reduce', locale: 'es-CR', timezoneId: 'America/Costa_Rica' });
  if (apagada) await ctx.addInitScript(() => { window.__v8Numeros36 = false; });
  if (MUT === '2' || MUT === '3') await ctx.addInitScript(m => { window.__v8Numeros36Mal = m; }, MUT === '2' ? 'nobaja' : 'simbolo');
  const pg = await ctx.newPage(); const err = [];
  pg.on('pageerror', e => err.push(String(e.message).slice(0, 160)));
  pg.on('console', m => { if (m.type() === 'error') err.push(m.text().slice(0, 160)); });
  await pg.clock.setFixedTime(new Date('2026-11-24T10:00:00-06:00'));
  await pg.goto('file://' + APP); await pg.waitForTimeout(1200);
  await pg.addStyleTag({ content: '#toast{display:none!important}' });
  const toca = async (sel, ms = 700) => { const el = pg.locator(sel).filter({ visible: true }).first(); await el.click(); await pg.waitForTimeout(ms); };
  const escribe = async v => { await pg.fill('#onbIn', v); await pg.waitForTimeout(250); };
  const M = {}; const foto = async k => { await pg.waitForTimeout(150); M[k] = await pg.evaluate(medir); };
  if (lang === 'en') await toca('#langPill');
  await toca('#view [data-action="onb-next"]');            // «Empezar»
  await foto('nombre');
  await toca('#view [data-action="onb-skip"]');            // «Saltar»
  await foto('deuda-vacio');
  await toca('#view [data-action="onb-next"]');            // «Siguiente» sin monto: el error
  await foto('deuda-error');
  await escribe('500000'); await foto('deuda-monto');
  await escribe('125000000'); await foto('deuda-largo');
  await escribe('1116220000'); await foto('deuda-muylargo');
  await toca('[data-action="theme"]', 500); await foto('tras-tema');
  await toca('#langPill', 500); await foto('tras-idioma');
  await toca('#langPill', 500);
  if (W === 440 && !apagada) { await pg.setViewportSize({ width: 320, height: 568 }); await pg.waitForTimeout(500); await foto('girar-320');
    await pg.setViewportSize({ width: 440, height: 956 }); await pg.waitForTimeout(500); await foto('girar-440'); }
  await escribe('500000');
  await toca('#view [data-action="onb-next"]');
  await escribe('50000'); await foto('pago');
  await toca('#view [data-action="onb-next"]');
  await foto('salario-vacio');
  await escribe('1450000'); await pg.selectOption('#onbDay', '24'); await pg.waitForTimeout(250); await foto('salario');
  await escribe('1116220000'); await foto('salario-largo');
  await escribe('1450000');
  await toca('#view [data-action="onb-next"]');
  await toca('#view [data-action="onb-hw-other"]');
  await escribe('45'); await foto('horas-otro');
  await ctx.close();
  return { M, err };
}

(async () => {
  const br = await chromium.launch(process.env.CHROME ? { executablePath: process.env.CHROME } : {});
  for (const W of ANCHOS) for (const tema of TEMAS) for (const lang of IDIOMAS) {
    const et0 = `${W}_${tema === 'dark' ? 'noche' : 'dia'}_${lang}`;
    const off = await recorrido(br, W, tema, lang, true);
    const on = await recorrido(br, W, tema, lang, MUT === '1');
    ok('sin errores de consola', !on.err.length && !off.err.length, `${et0}: ${on.err.concat(off.err).slice(0, 2).join(' | ')}`);
    for (const k of Object.keys(on.M)) {
      const m = on.M[k], o = off.M[k], et = `${et0}_${k}`;
      ok('nada fuera de la pantalla', m.sw <= m.vw, `${et}: ancho ${m.sw} > ${m.vw}`);
      if (k === 'nombre') {
        ok('el nombre no cambia', JSON.stringify(m.nombre) === JSON.stringify(o.nombre) && m.nombreFont === o.nombreFont, `${et}: ${JSON.stringify(m.nombre)} ${m.nombreFont} contra ${JSON.stringify(o.nombre)} ${o.nombreFont}`);
        ok('el botón no se mueve en el nombre', m.boton && o.boton && m.boton.y === o.boton.y, `${et}: ${m.boton && m.boton.y} contra ${o.boton && o.boton.y}`);
        continue;
      }
      if (!m.campo || (!o && !k.startsWith('girar'))) { ok('pantalla abierta', false, `${et}: sin campo`); continue; }
      ok('pantalla abierta', true, '');
      ok('el campo mide 64 de alto', Math.abs(m.campo.h - 64) <= 0.5, `${et}: ${m.campo.h}`);
      const f = parseFloat(m.fs), e = m.valor ? m.esperada : 36;
      ok('la letra es la más grande que cabe (36, 32, 28, 24, 20 o 17)', f === e, `${et}: letra ${f}, espera ${e}; valor ${m.valor}; ${JSON.stringify(m.anchos)}`);
      ok('alto de línea = letra + 8, peso 700', parseFloat(m.lh) === f + 8 && m.fw === '700', `${et}: ${m.lh} ${m.fw}`);
      if (f > 17) ok('el número cabe', m.corta === false, `${et}: cortado con ${f}`);
      if (m.sym) {
        ok('el símbolo tiene la letra del número', m.symFs === m.fs, `${et}: símbolo ${m.symFs}, número ${m.fs}`);
        ok('el número empieza después del símbolo', m.campo.x + parseFloat(m.borde) + m.padIzq >= m.sym.x + m.sym.w + 5.5 && m.sym.x >= m.campo.x + parseFloat(m.borde) - 0.5, `${et}: campo ${m.campo.x}+${m.padIzq}, símbolo ${m.sym.x}+${m.sym.w}`);
        ok('el símbolo va centrado en el campo', Math.abs((m.sym.y + m.sym.h / 2) - (m.campo.y + m.campo.h / 2)) <= 1, `${et}: ${JSON.stringify(m.sym)} ${JSON.stringify(m.campo)}`);
      }
      if (!o) continue;   // girar: sin la capa apagada para comparar
      ok('el campo queda en su lugar y su ancho', m.campo.x === o.campo.x && m.campo.w === o.campo.w && m.campo.y === o.campo.y, `${et}: ${JSON.stringify(m.campo)} contra ${JSON.stringify(o.campo)}`);
      ok('el rótulo no se mueve', JSON.stringify(m.rotulo) === JSON.stringify(o.rotulo), `${et}: ${JSON.stringify(m.rotulo)} contra ${JSON.stringify(o.rotulo)}`);
      ok('el borde no cambia', m.borde === o.borde && m.bordeColor === o.bordeColor, `${et}: ${m.borde} ${m.bordeColor} contra ${o.borde} ${o.bordeColor}`);
      ok('la caja de vidrio queda igual', m.bloque && o.bloque && m.bloque.x === o.bloque.x && m.bloque.y === o.bloque.y && m.bloque.w === o.bloque.w && m.vidrio === o.vidrio && m.filtro === o.filtro,
        `${et}: ${JSON.stringify(m.bloque)} ${m.vidrio} ${m.filtro} contra ${JSON.stringify(o.bloque)} ${o.vidrio} ${o.filtro}`);
      if (m.bloque && o.bloque) ok('la caja crece 8 px', Math.abs(m.bloque.h - o.bloque.h - 8) <= 0.5, `${et}: ${m.bloque.h} contra ${o.bloque.h}`);
      if (m.boton && o.boton) ok('el botón baja 8 px', Math.abs(m.boton.y - o.boton.y - 8) <= 0.5, `${et}: ${m.boton.y} contra ${o.boton.y}`);
      if (m.err) ok('el error va debajo del campo', m.err.r && m.err.r.y >= m.campo.y + m.campo.h && m.err.t === o.err.t, `${et}: ${JSON.stringify(m.err)}`);
      if (m.dia) ok('«Día de pago» a la par del campo, 64 de alto, letra 20', m.dia.y === m.campo.y && m.dia.h === m.campo.h && m.diaFs === '20px', `${et}: día ${JSON.stringify(m.dia)} ${m.diaFs}, campo ${JSON.stringify(m.campo)}`);
      ok('el texto escrito no cambia', m.valor === o.valor, `${et}: «${m.valor}» contra «${o.valor}»`);
      if (k === 'horas-otro' && W === 440 && m.boton) notas.push(`${et0}: con el teclado del iPhone (empieza en 578) el botón termina en ${m.boton.y + m.boton.h} (sin la capa ${o.boton.y + o.boton.h})`);
    }
  }
  await br.close();
  for (const k in R) console.log((R[k][0] === R[k][1] ? 'ok ' : 'MAL') + ' ' + k + ': ' + R[k][0] + ' de ' + R[k][1]);
  notas.forEach(x => console.log('teclado (no falla): ' + x));
  const bien = n - fallas.length; console.log(`numeros36: ${bien} de ${n}` + (MUT ? ` (MUTANTE=${MUT})` : ''));
  fallas.slice(0, 15).forEach(x => console.log('  ' + x));
  process.exit(fallas.length ? 1 : 0);
})().catch(e => { console.log('ERR', String(e && e.stack || e).slice(0, 800)); process.exit(1); });
