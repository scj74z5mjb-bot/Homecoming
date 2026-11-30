// Forma de donar con Ko-fi (spec 6v8.52): la línea al pie de Ajustes y la hoja que abre. El enlace va escrito en el código (voto de Wil, 18 nov 05:41:49Z).
// Escrita por Diseño; la revisión independiente agrega 360 px, mutantes de día, teclado y letra grande (regla 12).
// Sale con 1 si algo falla. La prueba no sale a internet: toda dirección http(s) se responde aquí mismo con una página de relleno.
//  1. Diccionario: las 4 frases, exactas, en I18N.es e I18N.en; no quedan frases del SINPE Móvil ni de PayPal.
//  2. El enlace está en el código una sola vez, y es el único de ko-fi.com; no quedan el marcador ni la puerta de pruebas del borrador anterior.
//  3. La línea es lo último de Ajustes, dice «Hecho con amor · Comprame un cafecito» (EN «Made with love · Buy me a cafecito»), en un renglón,
//     centrada, sin salirse ni mover la página de lado; el enlace mide 44 px o más de alto, va subrayado y tiene el color del enlace «Atrás» de Ajustes;
//     si Ajustes no llena la pantalla la línea queda a 44 px del borde de abajo y la página no se alarga; si la llena queda 40 px debajo de lo que tiene arriba
//     («Ayuda» o, desde 6v8.48, «Lo que viene»; 6v8.52 g punto 2). Se mide desde el elemento de antes de la línea (Revisión 2, 29 nov).
//     320×568, 360×800, 375×667, 390×844 y 440×956, ES y EN, de noche; 320×568, 360×800 y 440×956 de día.
//  4. La hoja: título = el enlace; la frase; UNA fila «Abrir Ko-fi» con el enlace exacto, target=_blank, rel con noopener y noreferrer, 44 px o más,
//     sin ligadura; no dice «SINPE» ni «PayPal»; «Atrás» de último; nada fuera de la pantalla; «Atrás» la cierra y Ajustes sigue con una sola línea.
//  5. Abrir la hoja no guarda nada (localStorage igual). Tocar «Abrir Ko-fi» abre ese enlace en otra pestaña, sin window.opener, y la app sigue donde estaba.
//  8. El idioma cambia la línea. 9. Sin errores de consola. 11. Tab, Enter y Escape. 12. La hoja con letra grande.
// 13. 6v8.52 g punto 3 («Nunca cortada», Wil 21 nov 16:54:20Z): con Ajustes alargado a mano para que el renglón caiga cerca del borde de abajo
//     (a 440×956, 390×844, 440×1150 y 390×1040, sin y con el área segura del iPhone simulada, 34 px abajo; el caso se arma desde lo último de arriba de la línea), el renglón termina a 16 px o más del área segura, o la caja
//     de la línea empieza en el borde de abajo (innerHeight); nunca cortado. Casos a −5, 5, 13, 19, 30 y 60 px del borde, y uno todo debajo
//     (el área segura solo a 440: a 390, con los 62 px de arriba, Ajustes ya llena la pantalla). La cuenta del lugar natural tiene 1 px de holgura.
// 14. 6v8.52 g punto 4: un cambio de solo el alto no mueve la línea; un cambio de ancho sí, y un «resize» sin cambio también (6v8.48 punto 5).
// Uso (desde pruebas/): NODE_PATH=$(npm root -g) CHROME=/ruta/chrome node v8/donar.cjs      APP=ruta/al/index.html
//   MUTANTE=1..18 cambia una copia de la app y la prueba tiene que fallar (no toca el repo). MUTANTE= (vacío) los lista.
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs'); const os = require('os'); const { spawnSync } = require('child_process');
const REPO = path.join(__dirname, '..', '..');
let APP = path.resolve(process.env.APP || path.join(REPO, 'app', 'index.html'));
const SPEC = { es: { dn_love: 'Hecho con amor', dn_link: 'Comprame un cafecito', dn_hint: 'Solo si querés y podés.', dn_kofi: 'Abrir Ko-fi' },
  en: { dn_love: 'Made with love', dn_link: 'Buy me a cafecito', dn_hint: 'Only if you want to and can afford it.', dn_kofi: 'Open Ko-fi' } };
const VIEJAS = ['dn_sinpe', 'dn_pp'];
const ENLACE = 'https://ko-fi.com/homecomingcr';   // el que Wil mandó en el chat del proyecto, 18 nov 05:04:29Z

const cambia = (f, de, a) => { const s = fs.readFileSync(f, 'utf8'); const n = s.split(de).length - 1; if (n !== 1) throw new Error(`el mutante no calza (${n} veces): ${de.slice(0, 70)}`); fs.writeFileSync(f, s.replace(de, () => a)); };
const MUTANTES = {
  1: ['dn_link (ES) vuelve a «Buy me a cafecito»', f => cambia(f, "dn_link: 'Comprame un cafecito'", "dn_link: 'Buy me a cafecito'")],
  2: ['el enlace lleva a otra página de Ko-fi', f => cambia(f, `const KOFI = '${ENLACE}';`, "const KOFI = 'https://ko-fi.com/otra';")],
  3: ['la línea a 14 px del borde, no a 44', f => cambia(f, 'const PIE = 31;', 'const PIE = 1;')],
  4: ['el enlace de Ko-fi sin noreferrer', f => cambia(f, 'rel="noopener noreferrer"><span class="dn-acc">', 'rel="noopener"><span class="dn-acc">')],
  5: ['el enlace de Ko-fi va por http', f => cambia(f, `const KOFI = '${ENLACE}';`, `const KOFI = '${ENLACE.replace('https:', 'http:')}';`)],
  6: ['el botón dice «Ir a Ko-fi»', f => cambia(f, "dn_kofi: 'Abrir Ko-fi'", "dn_kofi: 'Ir a Ko-fi'")],
  7: ['el enlace de la línea con 26 px de toque', f => cambia(f, 'margin:-13px 0;padding:13px 2px;font:600 13px/18px var(--cr-ui);color:var(--cr-indigo)', 'margin:-4px 0;padding:4px 2px;font:600 13px/18px var(--cr-ui);color:var(--cr-indigo)')],
  8: ['la hoja sin la frase', f => cambia(f, "<p class=\"hint dn-frase\">${esc(t('dn_hint'))}</p>", '')],
  9: ['el enlace de la línea en gris, no en el color de los enlaces', f => cambia(f, 'margin:-13px 0;padding:13px 2px;font:600 13px/18px var(--cr-ui);color:var(--cr-indigo)', 'margin:-13px 0;padding:13px 2px;font:600 13px/18px var(--cr-ui);color:var(--cr-muted)')],
  10: ['abrir la hoja guarda algo en el teléfono', f => cambia(f, "{ k: 'donar', f: hoja });", "{ k: 'donar', f: hoja }); localStorage.setItem('dn_visto', '1');")],
  11: ['la línea baja 60 px de más y la página se alarga', f => cambia(f, 'const falta = innerHeight - PIE -', 'const falta = innerHeight + 60 - PIE -')],
  12: ['«Ko-fi» con la «fi» pegada (ligadura)', f => cambia(f, 'font-variant-ligatures:none;', '')],
  13: ['el área de toque sobresale de la línea y la página se alarga 13 px', f => cambia(f, 'margin:27px 0 0;padding:13px 0 calc(13px + env(safe-area-inset-bottom,0px));', 'margin:40px 0 0;padding:0 0 env(safe-area-inset-bottom,0px);') || cambia(f, 'const PIE = 31;', 'const PIE = 44;')],
  16: ['sin «Nunca cortada»: el renglón puede quedar cortado en el borde', f => cambia(f, 'if (ini < innerHeight && fin > innerHeight - area - AIRE) p.style', 'if (false) p.style')],
  17: ['la línea se vuelve a colocar cuando solo cambia el alto', f => cambia(f, 'if (!soloAlto) correr();', 'correr();')],
  18: ['«Nunca cortada» sin contar el área segura del iPhone', f => cambia(f, 'const area = Math.max(0, (parseFloat(getComputedStyle(p).paddingBottom) || 0) - 13)', 'const area = 0')],
  14: ['Enter en el enlace ya no abre la hoja', f => cambia(f, 'class="dn-link" data-action="dn-open"', 'class="dn-link" data-action="dn-inactivo"')],
  15: ['«Abrir Ko-fi» con letra espaciada se sale de la hoja', f => cambia(f, '#sheet .dn-acc{', '#sheet .dn-acc{white-space:nowrap;letter-spacing:80px;')] };
const M = process.env.MUTANTE;
if (M === '') { for (const [k, [d]] of Object.entries(MUTANTES)) console.log(k + '. ' + d); process.exit(0); }
const TEMPORALES = []; const tmp = () => { const d = fs.mkdtempSync(path.join(os.tmpdir(), 'donar-')); TEMPORALES.push(d); return d; };
process.on('exit', () => { for (const d of TEMPORALES) try { fs.rmSync(d, { recursive: true, force: true }); } catch (e) {} });
if (M && !MUTANTES[M]) throw new Error('no hay mutante ' + M);
if (M) { const d = tmp(); fs.cpSync(path.dirname(APP), path.join(d, 'app'), { recursive: true }); APP = path.join(d, 'app', 'index.html'); MUTANTES[M][1](APP); console.log(`MUTANTE ${M}: ${MUTANTES[M][0]}`); }

const res = {}, det = {};
const ok = (k, c, d) => { (res[k] = res[k] || { bien: 0, de: 0 }).de++; if (c) res[k].bien++; else { det[k] = det[k] || []; if (det[k].length < 3) det[k].push((typeof d === 'string' ? d : JSON.stringify(d)) || ''); } };
const cerca = (a, b, t) => Math.abs(a - b) <= (t || 1);

// lo que hay en pantalla, medido dentro de la página
const LINEA = () => { const ps = [...document.querySelectorAll('.dn-pie')], scr = document.querySelector('#view .set-scr'); const p = ps[0];
  // 6v8.52 g punto 2: 40 px debajo de lo que la línea tiene arriba («Ayuda» o, desde 6v8.48, «Lo que viene»): se mide desde el elemento de antes
  const gs = [...document.querySelectorAll('#view .aj-grupo')], arriba = p ? p.previousElementSibling : (gs.length ? gs[gs.length - 1] : null), ay = arriba ? arriba.getBoundingClientRect().bottom + scrollY : null;
  if (!p) return { n: 0, cuerpo: document.body.innerText, ay };
  const r0 = p.getBoundingClientRect(), cp = getComputedStyle(p), pt = parseFloat(cp.paddingTop) || 0, pb = parseFloat(cp.paddingBottom) || 0;
  const r = { left: r0.left, right: r0.right, top: r0.top + pt, bottom: r0.bottom - pb, height: r0.height - pt - pb };   // la caja del TEXTO: la de la línea sin su relleno
  const b = p.querySelector('button'), l = b.getBoundingClientRect(), at = document.querySelector('#view .onb-back');
  return { n: ps.length, texto: p.innerText.replace(/\s+/g, ' ').trim(), link: b.innerText.trim(), ultimo: scr && scr.lastElementChild === p, x0: r.left, x1: r.right, arriba: r.top + scrollY, abajo: r.bottom + scrollY, alto: r.height, toqueDentro: l.top >= r0.top - 0.5 && l.bottom <= r0.bottom + 0.5,
    lw: l.width, lh: l.height, lx0: l.left, lx1: l.right, centro: (p.firstElementChild.getBoundingClientRect().left + l.right) / 2, vw: innerWidth, vh: innerHeight, sx: document.documentElement.scrollWidth, doc: document.documentElement.scrollHeight, ay,
    subrayado: getComputedStyle(b).textDecorationLine, color: getComputedStyle(b).color, colorAtras: at ? getComputedStyle(at).color : null, set: document.body.classList.contains('set-mode') }; };
const HOJA = () => { const s = document.querySelector('#sheet.open'); if (!s) return { abierta: false };
  const caja = e => { if (!e) return null; const b = e.getBoundingClientRect(); return { x0: b.left, x1: b.right, y0: b.top, y1: b.bottom, w: b.width, h: b.height }; }; const tx = e => e ? e.innerText.replace(/\s+/g, ' ').trim() : null;
  const a = s.querySelector('a.dn-fila'), acc = s.querySelector('.dn-acc'), bs = [...s.querySelectorAll('button, a')].filter(e => e.getBoundingClientRect().height > 0);
  return { abierta: true, h3: tx(s.querySelector('h3')), frase: tx(s.querySelector('.dn-frase')), filas: s.querySelectorAll('.dn-fila').length, kofi: tx(acc), lig: acc ? getComputedStyle(acc).fontVariantLigatures : null,
    cKofi: caja(a), textoKofi: caja(acc), textoCorto: acc ? acc.scrollWidth > acc.clientWidth + 1 : null, href: a && a.getAttribute('href'), target: a && a.getAttribute('target'), rel: a && (a.getAttribute('rel') || ''),
    ultimo: tx(bs[bs.length - 1]), cajas: bs.map(caja), hoja: caja(s), vw: innerWidth, vh: innerHeight, sx: document.documentElement.scrollWidth, texto: s.innerText }; };
const GUARDADO = () => JSON.stringify(Object.keys(localStorage).sort().map(k => [k, localStorage.getItem(k)]));

(async () => {
  const br = await chromium.launch({ executablePath: process.env.CHROME || undefined }); const errores = [];
  const nueva = async ({ w, h, th, app }) => { const ctx = await br.newContext({ viewport: { width: w, height: h }, serviceWorkers: 'block', colorScheme: th === 'dark' ? 'dark' : 'light', locale: 'es-CR' });
    await ctx.route(/^https?:\/\//, r => r.fulfill({ status: 200, contentType: 'text/html', body: '<title>relleno</title>' }));   // la prueba no sale a internet
    const pg = await ctx.newPage(); pg.setDefaultTimeout(8000);
    pg.on('pageerror', e => errores.push(String(e.message).slice(0, 160))); pg.on('console', m => { if (m.type() === 'error' && !/favicon/.test(m.text())) errores.push((m.text() + ' ' + ((m.location() || {}).url || '')).slice(0, 220)); });
    pg.__app = app || APP; return [ctx, pg]; };
  const abrirApp = async pg => { await pg.goto('file://' + pg.__app); await pg.waitForFunction(() => typeof render === 'function' && typeof I18N === 'object', null, { timeout: 20000 }); };
  const ajustes = async (pg, th, lang) => { await abrirApp(pg);
    await pg.evaluate(([th, lang]) => { loadDemo('base'); S.toured = true; S.tips = { today: true, debts: true, savings: true, money: true, progress: true }; S.swHint = true; S.proTour = 0; S.theme = th; S.lang = lang; save(true); applyTheme(); tab = 'today'; render(); }, [th, lang]);
    await pg.goto('about:blank'); await abrirApp(pg); await pg.waitForTimeout(600); await pg.click('header [data-action=settings]'); await pg.waitForTimeout(900); await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(200); };

  // 1 · diccionario
  { const [ctx, pg] = await nueva({ w: 390, h: 844, th: 'dark' }); await abrirApp(pg);
    const D = await pg.evaluate(([ks, vs]) => ({ es: ks.map(k => I18N.es[k]), en: ks.map(k => I18N.en[k]), viejas: vs.filter(k => k in I18N.es || k in I18N.en) }), [Object.keys(SPEC.es), VIEJAS]);
    for (const l of ['es', 'en']) Object.keys(SPEC[l]).forEach((k, i) => ok('1 las 4 frases del diccionario, exactas', D[l][i] === SPEC[l][k], `${l}.${k}: «${D[l][i]}»`));
    ok('1 no quedan frases del SINPE Móvil ni de PayPal', D.viejas.length === 0, D.viejas); await ctx.close(); }

  // 2 · el enlace en el código
  { const src = fs.readFileSync(APP, 'utf8');
    ok('2 el enlace está en el código una sola vez y es el único de ko-fi.com', src.split(`'${ENLACE}'`).length - 1 === 1 && src.split('ko-fi.com').length - 1 === 1, { enlace: src.split(`'${ENLACE}'`).length - 1, kofi: src.split('ko-fi.com').length - 1 });
    ok('2 no quedan el marcador ni la puerta de pruebas del borrador anterior', !src.includes('__DN_') && !src.includes('__v8Donar'), { marcador: src.includes('__DN_'), puerta: src.includes('__v8Donar') }); }

  // 3, 4, 5, 8, 10 (360 px), 11 (teclado) y 12 (letra grande)
  const CASOS = []; for (const [w, h] of [[320, 568], [360, 800], [375, 667], [390, 844], [440, 956]]) for (const lang of ['es', 'en']) CASOS.push([w, h, 'dark', lang]);
  for (const [w, h] of [[320, 568], [360, 800], [440, 956]]) for (const lang of ['es', 'en']) CASOS.push([w, h, 'light', lang]);
  if (M) CASOS.splice(0, CASOS.length, [440, 956, 'light', 'es'], [320, 568, 'dark', 'en'], [360, 800, 'dark', 'es'], [390, 844, 'dark', 'es']);   // incluye día, 360, letra grande y teclado
  let cortos = 0;
  for (const [w, h, th, lang] of CASOS) { const k = `${w}×${h} ${th} ${lang}`, L = SPEC[lang]; const [ctx, pg] = await nueva({ w, h, th }); await ajustes(pg, th, lang);
    const x = await pg.evaluate(LINEA);
    ok('3 una sola línea, lo último de Ajustes', x.n === 1 && x.ultimo === true && x.set === true, { k, n: x.n, ultimo: x.ultimo });
    if (x.n === 1) {
      ok('3 el texto de la línea', x.texto === `${L.dn_love} · ${L.dn_link}` && x.link === L.dn_link, { k, t: x.texto });
      ok('3 en un renglón', cerca(x.alto, 18, 1), { k, alto: x.alto });
      ok('3 centrada y dentro de la pantalla', cerca(x.centro, x.vw / 2, 2) && x.x0 >= 0 && x.x1 <= x.vw + 0.5 && x.lx0 >= 0 && x.lx1 <= x.vw + 0.5 && x.sx <= x.vw, { k, centro: x.centro, sx: x.sx });
      ok('3 el enlace mide 44 px o más de alto y va subrayado', x.lh >= 44 && /underline/.test(x.subrayado), { k, lh: x.lh, s: x.subrayado });
      ok('3 el área de toque del enlace no sobresale de la caja de la línea', x.toqueDentro === true, { k });
      ok('3 el enlace tiene el color del enlace «Atrás» de Ajustes', x.colorAtras !== null && x.color === x.colorAtras, { k, color: x.color, atras: x.colorAtras });
      const corto = x.ay + 40 + 18 <= x.vh - 44, nat = Math.max(x.vh - 44, x.ay + 40 + 18), esperado = (nat - 18 < x.vh && nat > x.vh - 16) ? x.vh + 31 : nat; if (corto) cortos++;   // 6v8.52 g: cortado o pegado al borde, baja a empezar en el borde
      ok('3 a 44 px del borde si Ajustes no llena la pantalla; si la llena, 40 px debajo de lo que tiene arriba', cerca(x.abajo, esperado, 1), { k, abajo: x.abajo, esperado, ay: x.ay, vh: x.vh });
      if (corto) ok('3 si Ajustes no llena la pantalla, la página no se alarga', x.doc <= x.vh, { k, doc: x.doc, vh: x.vh });
      // 4 y 5 · la hoja
      const antes = await pg.evaluate(GUARDADO);
      await pg.click('.dn-pie button'); await pg.waitForTimeout(900); const y = await pg.evaluate(HOJA);
      ok('4 tocar el enlace abre la hoja con el título del enlace', y.abierta && y.h3 === L.dn_link, { k, h3: y.h3 });
      if (y.abierta) {
        ok('4 la frase debajo del título', y.frase === L.dn_hint, { k, frase: y.frase });
        ok('4 una sola fila: «Abrir Ko-fi», enlace exacto, _blank, noopener y noreferrer, 44 px o más', y.filas === 1 && y.kofi === L.dn_kofi && y.href === ENLACE && y.target === '_blank' && /\bnoopener\b/.test(y.rel) && /\bnoreferrer\b/.test(y.rel) && y.cKofi.h >= 44, { k, kofi: y.kofi, href: y.href, rel: y.rel, filas: y.filas });
        ok('4 «Ko-fi» sin ligadura', y.lig === 'none', { k, lig: y.lig });
        ok('4 la hoja no dice «SINPE» ni «PayPal»', !/sinpe|paypal/i.test(y.texto), k);
        ok('4 nada fuera de la pantalla en la hoja', y.sx <= y.vw && y.hoja.y1 <= y.vh + 0.5 && y.hoja.y0 >= 0 && y.cajas.every(c => c.x0 >= 0 && c.x1 <= y.vw + 0.5 && c.y1 <= y.vh + 0.5), { k, sx: y.sx, hoja: y.hoja });
        ok('4 «Atrás» es lo último de la hoja', y.ultimo === await pg.evaluate(() => I18N[S.lang].ob_back), { k, ultimo: y.ultimo });
        ok('4 en la hoja no se lee ningún marcador', !/__DN_/.test(y.texto), k);
        // 5 · el toque de verdad
        let otra = null; try { [otra] = await Promise.all([ctx.waitForEvent('page', { timeout: 5000 }), pg.click('#sheet a.dn-fila')]); await otra.waitForLoadState('domcontentloaded', { timeout: 5000 }); } catch (e) {}
        const u = otra ? otra.url() : null, op = otra ? await otra.evaluate(() => window.opener === null).catch(() => null) : null; if (otra) await otra.close();
        const sigue = await pg.evaluate(HOJA);
        ok('5 «Abrir Ko-fi» abre ese enlace en otra pestaña, sin window.opener', u === ENLACE && op === true, { k, u, op });
        ok('5 después del toque la app sigue en la hoja', pg.url().startsWith('file://') && sigue.abierta && sigue.h3 === L.dn_link, { k, url: pg.url().slice(0, 40), abierta: sigue.abierta });
        await pg.click('#sheet [data-action="sheet-back"]'); await pg.waitForTimeout(900); const z = await pg.evaluate(LINEA), z2 = await pg.evaluate(HOJA);
        ok('4 «Atrás» cierra la hoja y Ajustes sigue con una sola línea', !z2.abierta && z.n === 1 && z.set === true && z.ultimo === true, { k, n: z.n, hoja: z2.abierta });
        const despues = await pg.evaluate(GUARDADO);
        ok('5 abrir y cerrar la hoja no guarda nada en el teléfono', despues === antes, { k, antes: antes.length, despues: despues.length });
      }
      if (w === 390) {
        await pg.evaluate(() => { if (document.activeElement) document.activeElement.blur(); });
        let llega = false; for (let i = 0; i < 80 && !llega; i++) { await pg.keyboard.press('Tab'); llega = await pg.evaluate(() => document.activeElement && document.activeElement.classList.contains('dn-link')); }
        ok('11 Tab llega al enlace de la línea', llega, k);
        await pg.keyboard.press('Enter'); await pg.waitForTimeout(900);
        ok('11 Enter abre la hoja', await pg.evaluate(() => !!document.querySelector('#sheet.open .dn-fila')), k);
        llega = false; for (let i = 0; i < 8 && !llega; i++) { await pg.keyboard.press('Tab'); llega = await pg.evaluate(() => document.activeElement && document.activeElement.classList.contains('dn-fila')); }
        ok('11 Tab llega a «Abrir Ko-fi»', llega, k);
        await pg.keyboard.press('Escape'); await pg.waitForTimeout(900);
        ok('11 Escape cierra la hoja', await pg.evaluate(() => !document.querySelector('#sheet.open')), k);
      }
      if (w === 320 || w === 440) {
        await pg.click('.dn-pie button'); await pg.waitForTimeout(900);
        await pg.addStyleTag({ content: '#sheet h3{font-size:30px!important;line-height:38px!important}#sheet .dn-frase,#sheet .dn-acc{font-size:24px!important;line-height:32px!important}' });
        await pg.waitForTimeout(200); const grande = await pg.evaluate(HOJA);
        ok('12 la hoja con letra grande queda dentro de la pantalla', grande.abierta && grande.sx <= grande.vw && grande.hoja.y0 >= 0 && grande.hoja.y1 <= grande.vh + 0.5 && !grande.textoCorto && grande.textoKofi.x0 >= 0 && grande.textoKofi.x1 <= grande.vw + 0.5 && grande.cajas.every(c => c.x0 >= 0 && c.x1 <= grande.vw + 0.5 && c.y1 <= grande.vh + 0.5), { k, sx: grande.sx, vw: grande.vw, texto: grande.textoKofi, corta: grande.textoCorto, cajas: grande.cajas });
        if (grande.abierta) { await pg.click('#sheet [data-action="sheet-back"]'); await pg.waitForTimeout(900); }
      }
      // 8 · el idioma
      if (th === 'dark' && w === 390) { const otro = lang === 'es' ? 'en' : 'es'; await pg.evaluate(l => { S.lang = l; render(); }, otro); await pg.waitForTimeout(600); const v = await pg.evaluate(LINEA);
        ok('8 el idioma cambia la línea', v.n === 1 && v.texto === `${SPEC[otro].dn_love} · ${SPEC[otro].dn_link}`, { k, t: v.texto }); }
    }
    await ctx.close(); }
  // 13 · «Nunca cortada» (6v8.52 g punto 3)
  // el caso se arma desde lo último de arriba de la línea (Revisión 2, 29 nov: con «Lo que viene» en medio, medir desde «Ayuda» dejaba cada caso 62 px más abajo)
  const CERCA = async (pg, d) => pg.evaluate(d => { const gs = [...document.querySelectorAll('#view .aj-grupo')], g = gs[gs.length - 1], arriba = document.querySelector('#view .dn-pie').previousElementSibling;
    if (g.dataset.pb0 === undefined) g.dataset.pb0 = parseFloat(getComputedStyle(g).paddingBottom) || 0;
    g.style.paddingBottom = g.dataset.pb0 + 'px'; const ay0 = arriba.getBoundingClientRect().bottom + scrollY;
    const P = innerHeight - d - 58 - ay0; if (P < 0) return { nope: P }; g.style.paddingBottom = (+g.dataset.pb0 + P) + 'px'; dispatchEvent(new Event('resize')); return { P }; }, d);
  const MED = () => { const p = document.querySelector('#view .dn-pie'), a = p.querySelector('.dn-amor'), ra = a.getBoundingClientRect(), rp = p.getBoundingClientRect();
    const e = document.createElement('div'); e.style.cssText = 'position:fixed;bottom:0;width:1px;height:env(safe-area-inset-bottom,0px)'; document.body.appendChild(e); const area = e.getBoundingClientRect().height; e.remove();   // aparte, con env(), no con el relleno de la línea
    return { ini: ra.top + scrollY, fin: ra.bottom + scrollY, caja: rp.top + scrollY, vh: innerHeight, area, ultimo: p.parentElement.lastElementChild === p, sy: scrollY }; };
  let conArea = 0; const noArmados = [];
  // 440×1150: con el área de arriba (62 px) Ajustes ya llena 440×956, y los casos del área segura de abajo (d = 19, 30, 60) no se pueden armar ahí; más alta, sí (los que cazan MUTANTE=18)
  // 390×1040: a 390×844 los casos d = 5, 13, 19, 30 y 60 no caben; se arman en un alto mayor al mismo ancho (Revisión, 30 nov, P193)
  const ALTO = { 440: 1150, 390: 1040 };
  for (const [w, h] of [[440, 956], [390, 844], [440, 1150], [390, 1040]]) for (const area of [0, 34]) { if (w === 390 && (area || (M && h === 844))) continue;   // a 390 con el área de arriba (62 px) Ajustes ya llena la pantalla; con MUTANTE, 390×1040 sí corre
    const [ctx, pg] = await nueva({ w, h, th: 'dark' });
    if (area) { const cdp = await ctx.newCDPSession(pg); await cdp.send('Emulation.setSafeAreaInsetsOverride', { insets: { top: 62, topMax: 62, left: 0, right: 0, bottom: area, bottomMax: area } }); }
    await ajustes(pg, 'dark', 'es');
    for (const d of [-5, 5, 13, 19, 30, 60, -40]) { const k = `${w}×${h} área ${area} a ${d} px`;
      // a 440×956 con el área de arriba algunos casos no caben (Ajustes ya es más alto): se dicen y se arman a 440×1150, donde tienen que caber
      const c = await CERCA(pg, d); if (c.nope !== undefined) { if (h === ALTO[w]) ok(`13 el caso se pudo armar a ${w}×${h}`, false, { k, falta: c.nope }); else noArmados.push(`${k} (se arma a ${w}×${ALTO[w]})`); continue; }
      await pg.waitForTimeout(250); const m = await pg.evaluate(MED); if (m.area > 0) conArea++;
      const natFin = Math.max(m.vh - d, m.vh - 44 - m.area), natIni = natFin - 18, mover = natIni < m.vh && natFin > m.vh - m.area - 16;
      const enteroConAire = m.fin <= m.vh - m.area - 16 + 0.5, debajo = m.ini >= m.vh - 0.5;
      ok('13 el renglón se ve entero con 16 px sobre el área segura, o empieza debajo del borde', m.ultimo && (enteroConAire || debajo) && m.sy === 0, { k, ...m });
      ok('13 si estaba cortado o pegado, la caja de la línea empieza justo en el borde; si no, no se mueve', mover ? Math.abs(m.caja - m.vh) <= 1      : Math.abs(m.fin - natFin) <= 1.5, { k, mover, caja: m.caja, fin: m.fin, natFin, vh: m.vh, area: m.area }); }
    await ctx.close(); }
  ok('13 el área segura simulada llega a la línea', conArea > 0, { conArea });
  if (noArmados.length) console.log('INFORMA 13: casos que no caben en esa pantalla y se arman en la más alta del mismo ancho: ' + noArmados.join(' · '));

  // 14 · el «resize» (6v8.52 g punto 4)
  { const [ctx, pg] = await nueva({ w: 440, h: 956, th: 'dark' }); await ajustes(pg, 'dark', 'es');
    const fin = async () => (await pg.evaluate(MED)).fin;
    // dónde va la línea según 6v8.52 g puntos 2 y 3: a 44 px del borde, o 40 px debajo de lo que tiene arriba si Ajustes llena la pantalla; cortada o pegada, baja al borde
    const lugar = async () => pg.evaluate(() => { const ay = document.querySelector('#view .dn-pie').previousElementSibling.getBoundingClientRect().bottom + scrollY, vh = innerHeight;
      const nat = Math.max(vh - 44, ay + 40 + 18); return (nat - 18 < vh && nat > vh - 16) ? vh + 31 : nat; });
    const f0 = await fin();
    await pg.setViewportSize({ width: 440, height: 856 }); await pg.waitForTimeout(500); const f1 = await fin();
    ok('14 si solo cambia el alto, la línea no se mueve', Math.abs(f1 - f0) <= 0.5, { antes: f0, despues: f1 });
    await pg.setViewportSize({ width: 400, height: 856 }); await pg.waitForTimeout(500); const f2 = await fin(), l2 = await lugar();
    ok('14 si cambia el ancho, la línea se vuelve a colocar en su lugar (6v8.52 g)', Math.abs(f2 - l2) <= 1, { fin: f2, esperado: l2 });
    await pg.setViewportSize({ width: 400, height: 956 }); await pg.waitForTimeout(500); const f3 = await fin();
    await pg.evaluate(() => dispatchEvent(new Event('resize'))); await pg.waitForTimeout(400); const f4 = await fin(), l4 = await lugar();
    ok('14 un «resize» sin cambio de tamaño la vuelve a colocar', Math.abs(f3 - f2) <= 0.5 && Math.abs(f4 - l4) <= 1 && Math.abs(f4 - f2) > 1, { soloAlto: f3, trasElEvento: f4, esperado: l4 });
    await ctx.close(); }

  ok('3 hubo casos donde Ajustes no llena la pantalla y casos donde sí', M ? true : (cortos > 0 && cortos < CASOS.length), { cortos, de: CASOS.length });

  await br.close();
  ok('9 sin errores de consola', errores.length === 0, errores.slice(0, 3).join(' / '));
  let bien = 0, de = 0, malas = 0; for (const [k, v] of Object.entries(res)) { bien += v.bien; de += v.de; if (v.bien !== v.de) malas++; console.log(`${v.bien === v.de ? 'OK' : 'FALLA'} ${k}: ${v.bien} de ${v.de}`); if (v.bien !== v.de) for (const d of det[k]) console.log('      ' + d.slice(0, 400)); }
  console.log(`${bien} de ${de} comprobaciones · ${Object.keys(res).length - malas} de ${Object.keys(res).length} reglas bien`);
  process.exit(malas ? 1 : 0); })().catch(e => { console.log('FALLA la prueba no terminó: ' + String(e.stack).slice(0, 500)); process.exit(1); });
