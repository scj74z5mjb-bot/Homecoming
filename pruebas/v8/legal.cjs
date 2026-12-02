// spec 6v8.10 · Términos y privacidad. Prueba independiente (regla 12): sale del spec y de /mnt/project-files/legal/, no del código. Sale con 1 si algo falla.
//  1. Páginas app/terminos.html y app/privacidad.html: el texto visible es el de los .frag.html, párrafo por párrafo y sin nada más que el título;
//     «San José», sin «[provincia]», «[operador]» ni «[correo]»; «[fecha]» marcado (fondo distinto; de día, durazno #F8DCC8); título, lang="es-CR",
//     viewport; ninguna URL http(s) cargada ni escrita en script/link/url()/@import; papel y tinta de día, #1A1E29 y #F6F1E7 de noche; columna de 560 px
//     como máximo y 16 px a los lados; sin desbordes a 320/390/440; contraste de todo texto ≥ 4,5:1, de día y de noche; ninguna de las tres páginas legales (también app/privacy.html) está en CORE de sw.js.
//  2. Diccionario: las 8 claves en I18N.es e I18N.en con el texto exacto del spec (lg_onb sin etiquetas, con 2 enlaces); {date} en lg_ver; LEGAL_MARCA = «[fecha]» (hasta el 2 dic se llamaba LEGAL_FECHA; spec 6v8.10, cuarta vuelta d).
//  3. Bienvenida, primera pantalla (app recién abierta, sin datos): la línea lg_onb debajo de ob_privacy a 4 px (±1), misma letra (13/18, centrada, peso,
//     familia, color); dos enlaces subrayados a terminos.html y privacidad.html con target=_blank y 44 px o más de toque (medido con elementFromPoint);
//     nada fuera de la pantalla ni encimado a 320×568, 375×667, 390×844 y 440×956, día y noche, ES y EN; solo en la primera pantalla; el idioma la cambia;
//     tocar cada enlace abre la página aparte.
//  4. Ajustes › «Tus datos» (loadDemo('base')): primera fila lg_row con «›», encima de «Descargar respaldo», mismo alto y estilo; abre la hoja: título lg_row,
//     lg_p1-3 en orden, «Leer la política…» (lleno) y «Leer los términos» (suave) con href y target=_blank, pie «Versión del [fecha]» en letra de ayuda,
//     «Atrás» al final; Atrás y history.back() cierran la hoja y dejan Ajustes con «Tus datos» abierto; ES y EN, día y noche, 320 y 440; toques ≥ 44 px.
//  5. Encuesta: sin pago, rebajo ni bancos (campos, textos, LABELS y el mensaje de «Copiar» y de WhatsApp); las demás preguntas como antes (git 567352ea~1).
//  6. pruebas/politica_vs_codigo.py existe y pasa sin argumentos.   7. Sin errores de consola.
// Uso (desde pruebas/): NODE_PATH=$(npm root -g) CHROME=/ruta/chrome node v8/legal.cjs
//   APP=ruta/al/index.html (las páginas, la encuesta, sw.js y ../pruebas/politica_vs_codigo.py se buscan junto a esa app)
//   LEGAL=carpeta con los .frag.html (por defecto /mnt/project-files/legal/beta-2026-11-30, 6v8.10 punto 8); ENC_ANTES=encuesta de antes (por defecto git show 567352ea~1:app/encuesta.html)
//   MUTANTE=1..N: copia la app a una carpeta temporal, le hace un cambio y la prueba tiene que fallar (no toca el repo). MUTANTE=lista los muestra.
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs'); const os = require('os'); const { execFileSync, spawnSync } = require('child_process');
const REPO = path.join(__dirname, '..', '..');
let APP = path.resolve(process.env.APP || path.join(REPO, 'app', 'index.html'));
const LEGAL = process.env.LEGAL || '/mnt/project-files/legal/beta-2026-11-30';   // 6v8.10 punto 8 (P139): el texto de la beta, sin el respaldo; el de antes en /mnt/project-files/legal

// ---------- lo que dice el spec (6v8.10 punto 2), copiado a mano ----------
const SPEC = {
  es: { lg_onb: 'Al empezar, aceptás los <a>Términos de uso</a> y la <a>Política de privacidad</a>.', lg_row: 'Privacidad y términos',
    // spec 6v8.10 punto 8 (P139, Wil 30 nov 18:00:35Z «Sí, quitar esas frases»): sin el respaldo automático mientras esté apagado
    lg_p1: 'Lo que anotás se queda en tu teléfono. No hay cuentas.',
    lg_p2: 'Lo que anotás solo sale del teléfono si encendés los recordatorios del calendario, o si nos escribís por WhatsApp.',
    lg_p3: 'Homecoming no es un banco ni da asesoría. Los números son estimaciones y las decisiones son tuyas.',
    lg_read_priv: 'Leer la política de privacidad', lg_read_terms: 'Leer los términos', lg_ver: 'Versión del {date}' },
  en: { lg_onb: 'By starting, you agree to the <a>Terms of Use</a> and the <a>Privacy Policy</a>.', lg_row: 'Privacy and terms',
    lg_p1: 'What you enter stays on your phone. There are no accounts.',
    lg_p2: 'What you enter only leaves your phone if you turn on calendar reminders, or write to us on WhatsApp.',
    lg_p3: 'Homecoming is not a bank and does not give advice. The numbers are estimates and the decisions are yours.',
    lg_read_priv: 'Read the privacy policy', lg_read_terms: 'Read the terms', lg_ver: 'Version of {date}' } };
const FECHA = '[fecha]';
const sinEtiquetas = s => s.replace(/<[^>]*>/g, '');
const TXT = l => ({ ...SPEC[l], onb: sinEtiquetas(SPEC[l].lg_onb), ver: SPEC[l].lg_ver.replace('{date}', DIA ? DIA[l] : FECHA) });
const PAGINAS = { terminos: 'Términos de uso', privacidad: 'Política de privacidad' };

// ---------- mutantes: sobre una copia temporal de app/ (y de pruebas/politica_vs_codigo.py) ----------
const cambia = (f, de, a) => { const s = fs.readFileSync(f, 'utf8'); let n;
  if (typeof de === 'string') { n = s.split(de).length - 1; if (n !== 1) throw new Error(`el mutante no calza en ${path.basename(f)} (${n} veces): ${de.slice(0, 60)}`); fs.writeFileSync(f, s.replace(de, () => a)); }
  else { n = (s.match(new RegExp(de.source, de.flags.includes('g') ? de.flags : de.flags + 'g')) || []).length; if (n !== 1) throw new Error(`el mutante no calza en ${path.basename(f)} (${n} veces): ${de}`); fs.writeFileSync(f, s.replace(de, a)); } };
const ENC_PAGO = '      <div class="q"><span>¿Cada cuánto te pagan?</span>\n        <div class="opts"><label><input type="radio" name="pago" value="una vez al mes"> Una vez al mes</label><label><input type="radio" name="pago" value="cada quincena"> Cada quincena</label></div></div>\n';
const MUTANTES = {
  1: ['lg_onb (ES) sin el enlace de la política', d => cambia(path.join(d, 'index.html'), "${LINK('privacidad.html', 'Política de privacidad')}", 'Política de privacidad')],
  2: ['lg_p2 (ES) sin «por WhatsApp»', d => cambia(path.join(d, 'index.html'), 'o si nos escribís por WhatsApp.', 'o si nos escribís.')],
  3: ['lg_row (EN) «Privacy & terms»', d => cambia(path.join(d, 'index.html'), /(lg_row\s*:\s*["'`])Privacy and terms/, '$1Privacy & terms')],
  4: ['la encuesta vuelve a preguntar «¿Cada cuánto te pagan?» y lo manda', d => { const f = path.join(d, 'encuesta.html'); const s = fs.readFileSync(f, 'utf8'); const i = s.indexOf('      <div class="q">');
    if (i < 0) throw new Error('el mutante no calza: <div class="q">'); fs.writeFileSync(f, s.slice(0, i) + ENC_PAGO + s.slice(i)); cambia(f, "tel:'Celular',", "tel:'Celular',pago:'Cómo me pagan',"); }],
  5: ['terminos.html con «[provincia]» en vez de la primera «San José»', d => { const f = path.join(d, 'terminos.html'), s = fs.readFileSync(f, 'utf8'); if (!s.includes('San José')) throw new Error('el mutante no calza'); fs.writeFileSync(f, s.replace('San José', '[provincia]')); }],
  6: ['privacidad.html carga una letra de Google Fonts', d => cambia(path.join(d, 'privacidad.html'), /<\/head>/i, '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter&display=swap"></head>')],
  7: ['terminos.html con «[fecha]» sin marcar', d => cambia(path.join(d, 'terminos.html'), /<(\w+)\b[^>]*>\[fecha\]<\/\1>/, '[fecha]')],
  8: ['terminos.html: «18 años» → «16 años»', d => cambia(path.join(d, 'terminos.html'), 'Tenés que tener 18 años o más.', 'Tenés que tener 16 años o más.')],
  9: ['privacidad.html de noche con texto de poco contraste', d => cambia(path.join(d, 'privacidad.html'), /<\/head>/i, '<style>@media (prefers-color-scheme:dark){p{color:#4a5060!important}}</style></head>')],
  10: ['sw.js: terminos.html en CORE', d => cambia(path.join(d, 'sw.js'), 'const CORE=["./guia.html",', 'const CORE=["./terminos.html","./guia.html",')],
  20: ['sw.js: privacy.html en CORE', d => cambia(path.join(d, 'sw.js'), 'const CORE=["./guia.html",', 'const CORE=["./privacy.html","./guia.html",')],
  11: ['index.html con un fetch a otro destino (politica_vs_codigo.py)', d => cambia(path.join(d, 'index.html'), /<\/body>/i, '<script>function nuncaLlamada(){return fetch(OTRO_DESTINO);}</script></body>')],
  12: ['lg_onb (EN) sin los dos enlaces', d => cambia(path.join(d, 'index.html'), "${LINK('terms.html', 'Terms of Use')} and the ${LINK('privacy.html', 'Privacy Policy')}", 'Terms of Use and the Privacy Policy')],
};
// los mutantes de código (13 en adelante) se escribieron después de tener la prueba, leyendo el código del constructor
const IDX = d => path.join(d, 'index.html');
Object.assign(MUTANTES, {
  13: ['la fila va debajo de «Descargar respaldo»', d => cambia(IDX(d), 'if (f.firstElementChild !== b) f.insertBefore(b, f.firstElementChild);', 'if (f.children[1] !== b) f.insertBefore(b, f.firstElementChild === b ? f.children[2] : f.children[1]);')],
  14: ['la línea a 12 px de ob_privacy', d => cambia(IDX(d), '.onb-priv.lg-onb{margin-top:4px}', '.onb-priv.lg-onb{margin-top:12px}')],
  15: ['los enlaces de la línea sin target="_blank"', d => cambia(IDX(d), 'const LINK = (h, x) => `<a href="${h}" target="_blank" rel="noopener">${x}</a>`;', 'const LINK = (h, x) => `<a href="${h}">${x}</a>`;')],
  16: ['la hoja sin lg_p3', d => cambia(IDX(d), '<p class="body lg-p">${t(\'lg_p3\')}</p>', '')],
  17: ['«Leer la política…» como botón suave', d => cambia(IDX(d), '<a class="btn wide" style="text-decoration:none" href="${POLITICA()}"', '<a class="btn soft wide" style="text-decoration:none" href="${POLITICA()}"')],
  18: ['«Atrás» de la hoja sale de Ajustes', d => cambia(IDX(d), 'data-action="sheet-back">${t(\'ob_back\')}</button></div>`, { k: \'legal\'', 'data-action="set-close">${t(\'ob_back\')}</button></div>`, { k: \'legal\'')],
  19: ['la línea sin la letra de ob_privacy', d => cambia(IDX(d), "ln.className = 'hint onb-priv lg-onb'", "ln.className = 'hint lg-onb'")],
});
if (process.env.MUTANTE === '') { for (const [k, [d]] of Object.entries(MUTANTES)) console.log(k + '. ' + d); process.exit(0); }
let TMP = null;
if (process.env.MUTANTE) { const M = MUTANTES[process.env.MUTANTE]; if (!M) throw new Error('no hay mutante ' + process.env.MUTANTE);
  TMP = fs.mkdtempSync(path.join(os.tmpdir(), 'legal-mutante-')); const dir = path.dirname(APP); fs.cpSync(dir, path.join(TMP, 'app'), { recursive: true });
  const pol = path.join(dir, '..', 'pruebas', 'politica_vs_codigo.py'); fs.mkdirSync(path.join(TMP, 'pruebas')); if (fs.existsSync(pol)) fs.copyFileSync(pol, path.join(TMP, 'pruebas', 'politica_vs_codigo.py'));
  APP = path.join(TMP, 'app', 'index.html'); M[1](path.join(TMP, 'app')); console.log(`MUTANTE ${process.env.MUTANTE}: ${M[0]}`);
  process.on('exit', () => { try { fs.rmSync(TMP, { recursive: true, force: true }); } catch (e) {} }); }
const DIR = path.dirname(APP), URL_DE = f => 'file://' + path.join(DIR, f);
// P194 (Wil 23 nov 20:53:12Z, «La del día que sale la beta»; Revisión 3, 1 dic, hallazgo 2): con LEGAL_DIA puesto por herramientas/fecha_legal.py,
// lo que se espera en vez de «[fecha]» marcado es la fecha escrita según el idioma, una vez y sin marca; con LEGAL_DIA = null, «[fecha]» marcado como antes.
const DIA = (() => { const m = fs.readFileSync(path.join(DIR, 'index.html'), 'utf8').match(/const LEGAL_DIA = '(\d{4})-(\d{2})-(\d{2})';/); if (!m) return null;
  const ES = 'enero,febrero,marzo,abril,mayo,junio,julio,agosto,setiembre,octubre,noviembre,diciembre'.split(','), EN = 'January,February,March,April,May,June,July,August,September,October,November,December'.split(',');
  return { iso: `${m[1]}-${m[2]}-${m[3]}`, es: `${+m[3]} de ${ES[+m[2] - 1]} de ${m[1]}`, en: `${EN[+m[2] - 1]} ${+m[3]}, ${m[1]}` }; })();
// spec 6v8.51 (Wil 21 nov 07:02:25Z): la política sigue al idioma de la app; en inglés abre privacy.html. Los términos también desde 6v8.59: terms.html en inglés.
const POL = l => l === 'en' ? 'privacy.html' : 'privacidad.html';
const TER = l => l === 'en' ? 'terms.html' : 'terminos.html';   // 6v8.59 (P195, Wil 23 nov 21:03:02Z): los términos siguen al idioma

// ---------- registro: «OK/FALLA nombre: X de Y» ----------
const res = {}, det = {};
const ok = (k, c, d) => { (res[k] = res[k] || { bien: 0, de: 0 }).de++; if (c) res[k].bien++; else { det[k] = det[k] || []; if (det[k].length < (+process.env.DETALLES || 3)) det[k].push((typeof d === 'string' ? d : JSON.stringify(d)) || ''); } };
const N = s => (s || '').replace(/\s+/g, ' ').trim();

// ---------- ayudas dentro de la página (se ponen con addInitScript) ----------
const AYUDA = () => { const N = s => (s || '').replace(/\s+/g, ' ').trim();
  const vis = e => { if (!e) return false; for (let n = e; n && n.nodeType === 1; n = n.parentElement) { const c = getComputedStyle(n); if (c.display === 'none' || c.visibility === 'hidden' || +c.opacity === 0) return false; } const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0; };
  // el elemento más hondo, visible, cuyo texto es exactamente tx
  const hondo = (raiz, tx) => { const c = [...(raiz || document.body).querySelectorAll('*')].filter(e => N(e.textContent) === tx && vis(e)); return c.find(e => ![...e.children].some(h => N(h.textContent) === tx)) || null; };
  const est = e => { const c = getComputedStyle(e); return { fs: c.fontSize, lh: c.lineHeight, fw: c.fontWeight, ff: c.fontFamily, col: c.color, ta: c.textAlign }; };
  const rgba = s => { let m = /rgba?\(([^)]+)\)/.exec(s); if (m) { const p = m[1].split(/[\s,\/]+/).filter(Boolean).map(parseFloat); return [p[0], p[1], p[2], p.length > 3 ? p[3] : 1]; }
    m = /color\(srgb ([^)]+)\)/.exec(s); if (m) { const p = m[1].split(/[\s\/]+/).filter(Boolean).map(parseFloat); return [p[0] * 255, p[1] * 255, p[2] * 255, p.length > 3 ? p[3] : 1]; } return null; };
  const sobre = (a, b) => [0, 1, 2].map(i => a[i] * a[3] + b[i] * (1 - a[3])).concat(1);
  const fondo = e => { const capas = []; for (let n = e; n && n.nodeType === 1; n = n.parentElement) capas.push(getComputedStyle(n).backgroundColor);
    let base = matchMedia('(prefers-color-scheme: dark)').matches && /dark/.test(getComputedStyle(document.documentElement).colorScheme) ? [18, 18, 18, 1] : [255, 255, 255, 1];
    for (const c of capas.reverse()) { const v = rgba(c); if (v && v[3] > 0) base = sobre(v, base); } return base; };
  const lum = c => { const f = v => { v /= 255; return v <= .03928 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4); }; return .2126 * f(c[0]) + .7152 * f(c[1]) + .0722 * f(c[2]); };
  const contraste = e => { const b = fondo(e), t0 = rgba(getComputedStyle(e).color); if (!t0) return { r: 0, col: getComputedStyle(e).color }; const t = sobre(t0, b); const [x, y] = [lum(t), lum(b)].sort((p, q) => q - p); return { r: (x + .05) / (y + .05), col: getComputedStyle(e).color, bg: 'rgb(' + b.slice(0, 3).map(Math.round).join(',') + ')' }; };
  // alto y ancho del área que de verdad recibe el toque, por la mitad del pedazo más ancho del enlace
  const toque = a => { const rs = [...a.getClientRects()].filter(r => r.width > 0).sort((x, y) => y.width - x.width); if (!rs.length) return { h: 0, w: 0 }; const r = rs[0], x = r.left + r.width / 2, y0 = r.top + r.height / 2;
    const en = (x, y) => { if (y < 0 || y >= innerHeight || x < 0 || x >= innerWidth) return false; const e = document.elementFromPoint(x, y); return !!e && (e === a || a.contains(e)); };
    if (!en(x, y0)) return { h: 0, w: 0, tapado: (document.elementFromPoint(x, y0) || {}).outerHTML?.slice(0, 80) };
    let up = 0; while (up < 90 && en(x, y0 - up - 1)) up++; let dn = 0; while (dn < 90 && en(x, y0 + dn + 1)) dn++;
    let l = 0; while (l < 300 && en(x - l - 1, y0)) l++; let rr = 0; while (rr < 300 && en(x + rr + 1, y0)) rr++; return { h: up + dn + 1, w: l + rr + 1 }; };
  // cajas de texto (por renglón) y de botones, para «fuera de la pantalla» y «encimado»
  const cajas = (raices, fuera) => { const out = []; const due = n => n.closest('button, p, h1, h2, h3, h4, li, label, [data-action], .eyebrow') || n;
    for (const raiz of raices) { if (!raiz) continue; const tw = document.createTreeWalker(raiz, NodeFilter.SHOW_TEXT); let n;
      while ((n = tw.nextNode())) { if (!n.textContent.trim()) continue; const p = n.parentElement; if (!vis(p) || (fuera && p.closest(fuera))) continue; const rg = document.createRange(); rg.selectNodeContents(n);
        for (const r of rg.getClientRects()) if (r.width > 1 && r.height > 1) out.push({ r, d: due(p), t: N(n.textContent).slice(0, 28) }); }
      for (const b of raiz.querySelectorAll('button, input, select, textarea')) if (vis(b) && !(fuera && b.closest(fuera))) { const r = b.getBoundingClientRect(); if (r.width > 1 && r.height > 1) out.push({ r, d: b, t: '[' + N(b.textContent || b.value).slice(0, 26) + ']' }); } }
    return out; };
  const fueraDe = (cs, W, H) => cs.filter(c => c.r.left < -.5 || c.r.right > W + .5 || (H != null && (c.r.top < -.5 || c.r.bottom > H + .5))).map(c => `${c.t} ${Math.round(c.r.left)},${Math.round(c.r.top)}→${Math.round(c.r.right)},${Math.round(c.r.bottom)}`);
  const encimados = cs => { const o = []; for (let i = 0; i < cs.length; i++) for (let j = i + 1; j < cs.length; j++) { const a = cs[i], b = cs[j]; if (a.d === b.d || a.d.contains(b.d) || b.d.contains(a.d)) continue;
    const w = Math.min(a.r.right, b.r.right) - Math.max(a.r.left, b.r.left), h = Math.min(a.r.bottom, b.r.bottom) - Math.max(a.r.top, b.r.top); if (w > 1 && h > 1) o.push(`«${a.t}» × «${b.t}» (${Math.round(w)}×${Math.round(h)})`); } return o; };
  window.__lg = { N, vis, hondo, est, rgba, fondo, contraste, toque, cajas, fueraDe, encimados }; };

(async () => {
  const br = await chromium.launch({ executablePath: process.env.CHROME || undefined });
  const nueva = async ({ w, h, th = 'light', reduce = true, encuesta = false }) => {
    const ctx = await br.newContext({ viewport: { width: w, height: h }, serviceWorkers: 'block', reducedMotion: reduce ? 'reduce' : 'no-preference', colorScheme: th === 'dark' ? 'dark' : 'light', locale: 'es-CR' });
    await ctx.addInitScript(AYUDA); const pg = await ctx.newPage(); pg.setDefaultTimeout(8000); pg.__err = []; pg.__red = [];
    pg.on('pageerror', e => pg.__err.push(String(e.message).slice(0, 160))); pg.on('console', m => { if (m.type() === 'error' && !/favicon/.test(m.text())) pg.__err.push(m.text().slice(0, 160)); });
    ctx.on('request', r => { if (/^https?:/i.test(r.url())) pg.__red.push(r.url().slice(0, 120)); });
    if (encuesta) await ctx.route(/^https?:\/\//, r => { pg.__wa = r.request().url(); return r.abort(); });
    return [ctx, pg]; };
  const abrirApp = async pg => { await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof render === 'function' && typeof I18N === 'object', null, { timeout: 20000 }); };
  const consola = (k, pg) => ok('7 sin errores de consola', !pg.__err.length, `${k}: ${pg.__err.slice(0, 3).join(' | ')}`);

  // ================= 1. Las dos páginas =================
  const frag = {}; for (const p of Object.keys(PAGINAS)) { const f = path.join(LEGAL, p + '.frag.html'); frag[p] = fs.existsSync(f) ? fs.readFileSync(f, 'utf8') : null; if (!frag[p]) ok('1 los .frag.html del texto aprobado están', false, f); }
  for (const [p, titulo] of Object.entries(PAGINAS)) {
    const archivo = path.join(DIR, p + '.html'), existe = fs.existsSync(archivo); ok('1 la página existe', existe, archivo);
    if (!existe || !frag[p]) continue;
    const src = fs.readFileSync(archivo, 'utf8');
    ok('1 sin «[provincia]», «[operador]» ni «[correo]» en el archivo', !/\[(provincia|operador|correo)\]/.test(src), `${p}: ${(src.match(/\[(provincia|operador|correo)\]/g) || []).join(', ')}`);
    ok('1 sin scripts, hojas, letras ni @import de afuera en el archivo', !/<script\b[^>]*\bsrc\s*=\s*["']?\s*(https?:)?\/\//i.test(src) && !/<link\b[^>]*\bhref\s*=\s*["']?\s*(https?:)?\/\//i.test(src) && !/url\(\s*["']?\s*(https?:)?\/\//i.test(src) && !/@import/i.test(src),
      `${p}: ${(src.match(/(src|href)\s*=\s*["']?\s*(https?:)?\/\/[^"' >]*|url\([^)]*\/\/[^)]*\)|@import[^;]*/gi) || []).slice(0, 3).join(' | ')}`);
    for (const th of ['light', 'dark']) for (const w of [320, 390, 440, 1024]) { const k = `${p} ${th} ${w}`;
      const [ctx, pg] = await nueva({ w, h: 800, th }); await pg.goto('file://' + archivo); await pg.waitForTimeout(250);
      const x = await pg.evaluate(([fragHtml, titulo, FECHA, FE]) => { const { N, vis, contraste, fondo } = window.__lg;
        const dp = new DOMParser().parseFromString(fragHtml, 'text/html'); const esp = [...dp.body.querySelectorAll('p, h1, h2, h3, h4, li')].map(e => N(FE ? e.textContent.split(FECHA).join(FE) : e.textContent));
        const hay = [...document.body.querySelectorAll('p, h1, h2, h3, h4, li')].filter(vis).map(e => N(e.textContent));
        const textos = []; const tw = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); let n; while ((n = tw.nextNode())) if (n.textContent.trim() && vis(n.parentElement)) textos.push(n.parentElement);
        const bajo = [...new Set(textos)].map(e => ({ e, c: contraste(e) })).filter(o => o.c.r < 4.5).map(o => `«${N(o.e.textContent).slice(0, 30)}» ${o.c.r.toFixed(2)} (${o.c.col} sobre ${o.c.bg})`);
        const marcas = [...document.body.querySelectorAll('*')].filter(e => N(e.textContent) === FECHA && vis(e) && ![...e.children].some(h => N(h.textContent) === FECHA));
        const fechas = (document.body.innerText.match(/\[fecha\]/g) || []).length, escritas = FE ? document.body.innerText.split(FE).length - 1 : 0, phs = [...document.querySelectorAll('.ph')].filter(vis).length;
        const marcaInfo = marcas.map(e => { const a = fondo(e), b = fondo(e.parentElement); return { a: a.slice(0, 3).map(Math.round), b: b.slice(0, 3).map(Math.round), propio: getComputedStyle(e).backgroundColor }; });
        const W = innerWidth, fuera = [...document.body.querySelectorAll('*')].filter(vis).filter(e => { const r = e.getBoundingClientRect(); return r.left < -.5 || r.right > W + .5; }).map(e => e.tagName + ' ' + N(e.textContent).slice(0, 20));
        const ps = [...document.body.querySelectorAll('p, h1, h3')].filter(vis).map(e => e.getBoundingClientRect());
        const cuerpo = fondo(document.body), color = getComputedStyle(document.body).color;
        const vp = document.querySelector('meta[name=viewport]');
        return { lang: document.documentElement.getAttribute('lang'), title: document.title, h1: [...document.querySelectorAll('h1')].map(e => N(e.textContent)), esp, hay, todo: N(document.body.innerText),
          bajo, fechas, escritas, phs, marcaInfo, fuera, sx: document.documentElement.scrollWidth, W, izq: Math.min(...ps.map(r => r.left)), der: Math.max(...ps.map(r => r.right)), ancho: Math.max(...ps.map(r => r.width)),
          cuerpo: cuerpo.slice(0, 3).map(Math.round), color, vp: vp ? vp.content : null, scripts: document.scripts.length }; }, [frag[p], titulo, FECHA, DIA ? DIA.es : null]);
      const espTodo = [titulo, ...x.esp];
      if (th === 'light' && w === 390) {
        ok('1 lang="es-CR"', x.lang === 'es-CR', `${k}: ${x.lang}`);
        ok('1 título de la página y h1', x.h1.length === 1 && x.h1[0] === titulo && N(x.title).includes(titulo), `${k}: title «${x.title}», h1 ${JSON.stringify(x.h1)}`);
        ok('1 viewport con width=device-width', !!x.vp && /width=device-width/.test(x.vp), `${k}: ${x.vp}`);
        let i = 0; const faltan = []; for (const b of x.esp) { const j = x.hay.indexOf(b, i); if (j < 0) faltan.push(b.slice(0, 70)); else i = j + 1; }
        ok('1 cada párrafo del .frag.html, tal cual y en orden', !faltan.length, `${k}: faltan o cambian ${faltan.length}: ${faltan.slice(0, 2).join(' / ')}`);
        ok('1 nada más que el título y el texto aprobado a la vista', x.todo === N(espTodo.join(' ')), `${k}: sobra o falta ${(() => { const a = x.todo, b = N(espTodo.join(' ')); let q = 0; while (q < a.length && a[q] === b[q]) q++; return JSON.stringify({ hay: a.slice(q, q + 60), esp: b.slice(q, q + 60) }); })()}`);
        ok('1 «San José» a la vista', x.todo.includes('San José'), k);
        if (DIA) ok('1 con LEGAL_DIA: la fecha escrita una vez y ningún «[fecha]»', x.escritas === 1 && x.fechas === 0, `${k}: «${DIA.es}» ${x.escritas}, «[fecha]» ${x.fechas}`);
        else ok('1 «[fecha]» una vez', x.fechas === 1, `${k}: ${x.fechas}`); }
      if (DIA) ok('1 con LEGAL_DIA: la fecha sin marca', x.phs === 0 && !x.marcaInfo.length, `${k}: marcas ${x.phs}, ${JSON.stringify(x.marcaInfo)}`);
      else { ok('1 «[fecha]» marcado (fondo distinto al del texto)', x.marcaInfo.length === 1 && x.marcaInfo[0].a.join() !== x.marcaInfo[0].b.join(), `${k}: ${JSON.stringify(x.marcaInfo)}`);
      if (th === 'light') ok('1 de día, «[fecha]» en durazno #F8DCC8', x.marcaInfo.length === 1 && x.marcaInfo[0].a.every((v, i) => Math.abs(v - [248, 220, 200][i]) <= 3), `${k}: ${JSON.stringify(x.marcaInfo)}`); }
      ok('1 colores: papel y tinta de día, #1A1E29 y #F6F1E7 de noche', th === 'light' ? x.cuerpo.join() === '246,241,231' && x.color === 'rgb(37, 43, 58)' : x.cuerpo.join() === '26,30,41' && x.color === 'rgb(246, 241, 231)', `${k}: fondo ${x.cuerpo} letra ${x.color}`);
      ok('1 contraste de todo texto ≥ 4,5:1', !x.bajo.length, `${k}: ${x.bajo.slice(0, 3).join(' | ')}`);
      if (w <= 440) { ok('1 sin desbordes', !x.fuera.length && x.sx <= x.W, `${k}: ${x.fuera.slice(0, 3).join(' | ')} ancho ${x.sx}`);
        ok('1 16 px a los lados', x.izq >= 15.5 && x.der <= x.W - 15.5, `${k}: ${Math.round(x.izq)}…${Math.round(x.der)} de ${x.W}`); }
      else ok('1 una columna de 560 px como máximo', x.ancho <= 560.5 && x.ancho >= 400, `${k}: ${Math.round(x.ancho)}`);
      ok('1 ninguna URL http(s) cargada', !pg.__red.length, `${k}: ${pg.__red.slice(0, 3).join(' | ')}`);
      consola(k, pg); await ctx.close(); } }
  { const sw = path.join(DIR, 'sw.js'), s = fs.existsSync(sw) ? fs.readFileSync(sw, 'utf8') : ''; const core = (s.match(/const CORE\s*=\s*\[[^\]]*\]/) || [''])[0];
    ok('1 las páginas no están en CORE de sw.js', !!core && !/terminos\.html|privacidad\.html|privacy\.html/.test(core), core.slice(0, 200) || 'no encontré CORE'); }

  // ================= 2. Diccionario =================
  { const [ctx, pg] = await nueva({ w: 390, h: 844 }); await abrirApp(pg);
    const D = await pg.evaluate(() => { let f; try { f = LEGAL_MARCA; } catch (e) { f = undefined; }
      const c = {}; for (const l of ['es', 'en']) c[l] = Object.fromEntries(['lg_onb', 'lg_row', 'lg_p1', 'lg_p2', 'lg_p3', 'lg_read_priv', 'lg_read_terms', 'lg_ver'].map(k => [k, I18N[l][k]])); return { c, f }; });
    for (const l of ['es', 'en']) for (const k of Object.keys(SPEC[l])) { const v = D.c[l][k];
      if (k === 'lg_onb') { ok('2 lg_onb: el texto del spec sin etiquetas', typeof v === 'string' && sinEtiquetas(v) === sinEtiquetas(SPEC[l][k]), `${l}: ${v}`);
        ok('2 lg_onb: dos enlaces adentro, alrededor de los nombres', typeof v === 'string' && (v.match(/<a\b/g) || []).length === 2 && (v.match(/<\/a>/g) || []).length === 2 && /<a\b[^>]*>([^<]*)<\/a>[\s\S]*<a\b[^>]*>([^<]*)<\/a>/.test(v)
          && [...v.matchAll(/<a\b[^>]*>([^<]*)<\/a>/g)].map(m => m[1]).join('|') === [...SPEC[l][k].matchAll(/<a>([^<]*)<\/a>/g)].map(m => m[1]).join('|'), `${l}: ${v}`); }
      else ok('2 claves con el texto exacto del spec', v === SPEC[l][k], `${l}.${k}: ${JSON.stringify(v)}`); }
    ok('2 {date} en lg_ver en los dos idiomas', ['es', 'en'].every(l => typeof D.c[l].lg_ver === 'string' && D.c[l].lg_ver.includes('{date}')), JSON.stringify([D.c.es.lg_ver, D.c.en.lg_ver]));
    { const src = fs.readFileSync(APP, 'utf8').split('\n').filter(l => !l.includes('const WEBP=')).join('\n'); const m = [...src.matchAll(/\bLEGAL_MARCA\s*=\s*(['"`])([^'"`]*)\1/g)].map(x => x[2]);
      ok('2 la constante LEGAL_MARCA es «[fecha]»', D.f === FECHA || (D.f === undefined && m.length === 1 && m[0] === FECHA), `global ${D.f}; en el código ${JSON.stringify(m)}`); }
    consola('diccionario', pg); await ctx.close(); }

  // ================= 3. Bienvenida =================
  const PANT = [[320, 568], [375, 667], [390, 844], [440, 956]];
  const BIEN = ([L, priv]) => { const { N, vis, hondo, est, toque, cajas, fueraDe, encimados } = window.__lg;
    const v = document.getElementById('view') || document.body; const p = hondo(document.body, priv), ln = hondo(document.body, L.onb);
    const rect = e => e ? (r => ({ t: r.top, b: r.bottom, l: r.left, r: r.right }))(e.getBoundingClientRect()) : null;
    const btn = a => [...v.querySelectorAll(`[data-action="${a}"]`)].find(vis);
    const enl = ln ? [...ln.querySelectorAll('a')].map(a => ({ tx: N(a.textContent), href: a.getAttribute('href'), abs: a.href, target: a.getAttribute('target'), sub: getComputedStyle(a).textDecorationLine, ...toque(a) })) : [];
    const pill = [...document.querySelectorAll('[data-action=onb-lang]')].filter(vis);
    const cs = cajas([v, ...pill.map(b => b.parentElement)].filter((e, i, a) => a.indexOf(e) === i), '#sheet, #toast, #confirm');
    const dedup = cs.filter((c, i) => cs.findIndex(o => o.d === c.d && o.r.top === c.r.top && o.r.left === c.r.left && o.r.width === c.r.width) === i);
    return { primera: !!btn('onb-next') && !!btn('onb-demo'), priv: !!p, ln: !!ln, rp: rect(p), rl: rect(ln), rn: rect(btn('onb-next')), rd: rect(btn('onb-demo')), ep: p && est(p), el: ln && est(ln), enl,
      fuera: fueraDe(dedup, innerWidth, innerHeight), enc: encimados(dedup), sx: document.documentElement.scrollWidth, W: innerWidth, lang: S.lang,
      paso: typeof onbStep === 'number' ? onbStep : 0 }; };
  const SOLO_UNA = L => { const { N, vis } = window.__lg; const v = document.getElementById('view') || document.body;
    return { linea: [...document.body.querySelectorAll('*')].some(e => vis(e) && N(e.textContent).includes(L.onb)), enlaces: [...document.querySelectorAll('a[href$="terminos.html"], a[href$="terms.html"], a[href$="privacidad.html"], a[href$="privacy.html"]')].filter(vis).length, paso: typeof onbStep === 'number' ? onbStep : null, h1: N((v.querySelector('h1') || {}).textContent) }; };
  for (const [w, h] of PANT) for (const th of ['light', 'dark']) for (const lang of ['es', 'en']) { const k = `bienvenida ${w}×${h} ${th} ${lang}`; const L = TXT(lang);
    const [ctx, pg] = await nueva({ w, h, th }); try { await abrirApp(pg); await pg.waitForTimeout(1500);
    if (lang === 'en') { const b = await pg.$('[data-action=onb-lang][data-l=en]') || await pg.$('[data-action=onb-lang]'); if (b) await b.click().catch(() => {}); await pg.waitForTimeout(700);
      if (await pg.evaluate(() => S.lang) !== 'en') { ok('3 el botón del idioma pasa a inglés', false, k); await pg.evaluate(() => { S.lang = 'en'; render(); }); await pg.waitForTimeout(500); } }
    const x = await pg.evaluate(BIEN, [L, await pg.evaluate(() => I18N[S.lang].ob_privacy)]);
    ok('3 la app recién abierta (contexto sin nada guardado) en la primera pantalla', x.primera && x.paso === 0 && x.lang === lang, `${k}: ${JSON.stringify({ p: x.primera, paso: x.paso, l: x.lang })}`);
    ok('3 la línea lg_onb a la vista', x.ln, `${k}: no está «${L.onb}»`);
    if (x.ln && x.priv) {
      ok('3 la línea debajo de ob_privacy, a 4 px (±1)', Math.abs(x.rl.t - x.rp.b - 4) <= 1, `${k}: ${(x.rl.t - x.rp.b).toFixed(1)} px`);
      ok('3 ob_privacy debajo de «Empezar» y «Ver con datos de ejemplo»', x.rn && x.rd && x.rp.t >= Math.max(x.rn.b, x.rd.b) - .5, `${k}: ${JSON.stringify([x.rn, x.rd, x.rp])}`);
      ok('3 misma letra que ob_privacy (tamaño, alto, peso, familia, color, centrada)', JSON.stringify(x.el) === JSON.stringify(x.ep), `${k}: línea ${JSON.stringify(x.el)} frase ${JSON.stringify(x.ep)}`);
      ok('3 la letra es 13/18 centrada', x.el.fs === '13px' && x.el.lh === '18px' && x.el.ta === 'center', `${k}: ${JSON.stringify(x.el)}`);
      const hr = x.enl.map(e => decodeURI(e.abs)), qu = [TER(lang), POL(lang)].map(f => decodeURI(URL_DE(f)));
      ok('3 dos enlaces: Términos → terminos.html y Política → privacidad.html (en inglés terms.html, 6v8.59, y privacy.html, 6v8.51)', x.enl.length === 2 && hr[0] === qu[0] && hr[1] === qu[1], `${k}: ${JSON.stringify(x.enl.map(e => [e.tx, e.href]))}`);
      ok('3 los enlaces abren aparte (target="_blank")', x.enl.length === 2 && x.enl.every(e => e.target === '_blank'), `${k}: ${JSON.stringify(x.enl.map(e => e.target))}`);
      ok('3 los enlaces subrayados', x.enl.length === 2 && x.enl.every(e => /underline/.test(e.sub)), `${k}: ${JSON.stringify(x.enl.map(e => e.sub))}`);
      ok('3 cada enlace con 44 px o más de alto de toque', x.enl.length === 2 && x.enl.every(e => e.h >= 44), `${k}: ${JSON.stringify(x.enl.map(e => ({ tx: e.tx, h: e.h, w: e.w, tapado: e.tapado })))}`); }
    else ok('3 la línea debajo de ob_privacy, a 4 px (±1)', false, `${k}: falta ${x.ln ? 'ob_privacy' : 'la línea'}`);
    ok('3 nada de la pantalla fuera de ella', !x.fuera.length && x.sx <= x.W, `${k}: ${x.fuera.slice(0, 3).join(' | ')} ancho ${x.sx}`);
    ok('3 nada encimado', !x.enc.length, `${k}: ${x.enc.slice(0, 3).join(' | ')}`);
    { // tocar cada enlace (el centro de su pedazo más ancho, con el ratón) abre su página aparte
      for (const f of [TER(lang), POL(lang)]) { const c = await pg.evaluate(f => { const a = [...document.querySelectorAll(`a[href$="${f}"]`)].find(window.__lg.vis); if (!a) return null;
          const r = [...a.getClientRects()].filter(r => r.width > 0).sort((x, y) => y.width - x.width)[0]; return r ? { x: r.left + r.width / 2, y: r.top + r.height / 2 } : null; }, f); let u = null;
        if (c) { const [np] = await Promise.all([ctx.waitForEvent('page', { timeout: 4000 }).catch(() => null), pg.mouse.click(c.x, c.y)]); if (np) { await np.waitForLoadState().catch(() => {}); u = np.url(); await np.close(); } }
        ok('3 tocar el enlace abre su página en otra ventana', !!u && decodeURI(u) === decodeURI(URL_DE(f)), `${k} ${f}: abrió ${u}`); }
      ok('3 la bienvenida sigue en la primera pantalla después de tocar los enlaces', await pg.evaluate(() => typeof onbStep !== 'number' || onbStep === 0), k); }
    if (lang === 'es') { // el idioma la cambia
      const b = await pg.$('[data-action=onb-lang][data-l=en]') || await pg.$('[data-action=onb-lang]'); if (b) await b.click().catch(() => {}); await pg.waitForTimeout(700);
      const y = await pg.evaluate(([a, b]) => ({ en: !!window.__lg.hondo(document.body, a), es: !!window.__lg.hondo(document.body, b), l: S.lang }), [TXT('en').onb, L.onb]);
      ok('3 cambiar el idioma cambia la línea', y.en && !y.es && y.l === 'en', `${k}: ${JSON.stringify(y)}`); }
    if ((w === 390 && th === 'light' && lang === 'es') || (w === 320 && th === 'dark' && lang === 'en')) { // solo en la primera pantalla
      const Lx = TXT(await pg.evaluate(() => S.lang));
      for (let paso = 1; paso <= 3; paso++) {
        if (paso === 3) await pg.evaluate(() => { const f = document.getElementById('onbIn'); if (f) { f.value = '500000'; f.dispatchEvent(new Event('input', { bubbles: true })); } });
        const b = await pg.$('#view [data-action=onb-next]'); if (b) await b.click().catch(() => {}); await pg.waitForTimeout(700);
        const y = await pg.evaluate(SOLO_UNA, Lx);
        ok('3 la línea solo en la primera pantalla (no en el nombre ni en las preguntas)', y.paso !== 0 && !y.linea && !y.enlaces, `${k} paso ${paso}: ${JSON.stringify(y)}`); } }
    } catch (e) { ok('3 la bienvenida se pudo recorrer', false, `${k}: ${String(e.message).split('\n')[0]}`); }
    consola(k, pg); await ctx.close(); }

  // ================= 4. Ajustes › «Tus datos» y la hoja =================
  // Desde la fila 45 (spec 6v8.40, «Tus números a la vista») «Tus datos» no se abre en su lugar: abre una pantalla (#sheet .reac-pant[data-g=datos]).
  // Con la capa prendida, la fila se busca en esa pantalla y «Atrás» de la hoja legal vuelve a ella; con la capa apagada (__v8AjVista=false) mide como antes.
  const forma = () => { const p = document.querySelector('#sheet.open .reac-pant'); if (p) return 'p:' + p.dataset.g;
    return [...document.querySelectorAll('#view .aj-cab')].map(b => b.getAttribute('aria-expanded') === 'true' ? 1 : 0).join(''); };
  const FILA = L => { const { N, vis, hondo, cajas, fueraDe } = window.__lg;
    const cab = [...document.querySelectorAll('#view .aj-cab')].find(b => N(b.textContent) === N(I18N[S.lang].set_data)); if (!cab) return { cab: false };
    const pant = document.querySelector('#sheet.open .reac-pant[data-g="datos"]');
    const cuerpo = pant || document.getElementById(cab.getAttribute('aria-controls')) || cab.closest('.aj-grupo').querySelector('.aj-cuerpo');
    const cont = cuerpo.querySelector('.aj-filas') || cuerpo; const filas = [...cont.children].filter(vis);
    const sinChev = e => N(e.textContent).replace(/\s*›\s*$/, '');
    const est = (e, tx) => { const c = getComputedStyle(e), r = e.getBoundingClientRect(), lab = hondo(e, tx) || e, cl = getComputedStyle(lab);
      return { h: Math.round(r.height * 2) / 2, l: Math.round(r.left), w: Math.round(r.width), bg: c.backgroundColor, pl: c.paddingLeft, pr: c.paddingRight, bb: c.borderBottomWidth + ' ' + c.borderBottomStyle + ' ' + c.borderBottomColor,
        fs: cl.fontSize, fw: cl.fontWeight, ff: cl.fontFamily, col: cl.color }; };
    const f0 = filas[0], f1 = filas[1], f2 = filas[2];
    const W = innerWidth, fuera = fueraDe(cajas([document.getElementById('view')], '#sheet, #toast, #confirm'), W, null).concat(pant ? fueraDe(cajas([document.getElementById('sheet')], '#toast, #confirm'), W, null) : []);
    return { cab: true, pant: !!pant, abierto: pant ? true : cab.getAttribute('aria-expanded') === 'true', n: filas.length, t0: f0 && sinChev(f0), chev: !!f0 && /›/.test(f0.textContent), t1: f1 && N(f1.textContent), a1: f1 && f1.dataset.action, backup: N(I18N[S.lang].backup),
      encima: f0 && f1 && f0.getBoundingClientRect().bottom <= f1.getBoundingClientRect().top + .5, e0: f0 && est(f0, L.lg_row), e1: f1 && est(f1, N(f1.textContent)), e2: f2 && est(f2, N(f2.textContent)),
      toques: filas.filter(f => f.getBoundingClientRect().height < 44).map(f => sinChev(f) + ' ' + f.getBoundingClientRect().height), fuera, sx: document.documentElement.scrollWidth, W }; };
  const HOJA = L => { const { N, vis, hondo, toque } = window.__lg; const sh = document.querySelector('#sheet.open') || document.querySelector('#sheet'); if (!sh || !vis(sh)) return { abierta: false };
    const q = tx => hondo(sh, tx); const cl = e => e && (e.closest('a, button') || e);
    const h3 = [...sh.querySelectorAll('h1, h2, h3')].filter(vis).map(e => N(e.textContent));
    const ps = [L.lg_p1, L.lg_p2, L.lg_p3].map(q), pr = cl(q(L.lg_read_priv)), te = cl(q(L.lg_read_terms)), ver = q(L.ver);
    const atras = [...sh.querySelectorAll('button, a')].filter(vis).filter(b => N(b.textContent).replace(/^‹\s*/, '') === N(I18N[S.lang].ob_back));
    const orden = [...ps, pr, te, ver, atras[atras.length - 1]]; const tops = orden.map(e => e ? e.getBoundingClientRect().top : NaN);
    const boton = e => e ? { tag: e.tagName, href: e.getAttribute('href'), abs: e.href || null, target: e.getAttribute('target'), cls: e.className, h: e.getBoundingClientRect().height } : null;
    const hint = document.createElement('p'); hint.className = 'hint'; ver && ver.parentElement.appendChild(hint); const eh = getComputedStyle(hint), ev = ver && getComputedStyle(ver);
    const letraAyuda = !!ver && ev.fontSize === eh.fontSize && ev.color === eh.color && ev.fontWeight === eh.fontWeight; hint.remove();
    const W = innerWidth, fuera = [...sh.querySelectorAll('*')].filter(vis).filter(e => { const r = e.getBoundingClientRect(); return r.left < -.5 || r.right > W + .5; }).map(e => e.tagName + ' ' + N(e.textContent).slice(0, 24));
    const toques = [...sh.querySelectorAll('button, a, [data-action]')].filter(vis).filter(e => e.getBoundingClientRect().height < 44 && !e.closest('.sheet-grip, .grip')).map(e => N(e.textContent).slice(0, 24) + ' ' + Math.round(e.getBoundingClientRect().height));
    return { abierta: true, h3, titulo: h3[0] === L.lg_row, ps: ps.map(e => !!e), pr: boton(pr), te: boton(te), ver: !!ver, letraAyuda, atras: atras.length, atrasUlt: atras.length && [...sh.querySelectorAll('button, a')].filter(vis).pop() === atras[atras.length - 1],
      enOrden: tops.every((t, i) => i === 0 || t > tops[i - 1]), tops: tops.map(Math.round), fuera, toques }; };
  for (const [w, h] of [[320, 568], [440, 956]]) for (const th of ['light', 'dark']) for (const lang of ['es', 'en']) { const k = `ajustes ${w} ${th} ${lang}`; const L = TXT(lang);
    const [ctx, pg] = await nueva({ w, h, th }); try { await abrirApp(pg);
    await pg.evaluate(([th, lang]) => { loadDemo('base'); S.toured = true; S.tips = { today: true, debts: true, savings: true, money: true, progress: true }; S.swHint = true; S.proTour = 0; S.theme = th; S.lang = lang; save(true); applyTheme(); tab = 'today'; render(); }, [th, lang]);
    await pg.goto('about:blank'); await abrirApp(pg); await pg.addStyleTag({ content: '#toast{display:none!important}' }); await pg.waitForTimeout(700);
    await pg.click('header [data-action=settings]'); await pg.waitForTimeout(900);
    const cab = await pg.evaluateHandle(() => [...document.querySelectorAll('#view .aj-cab')].find(b => window.__lg.N(b.textContent) === window.__lg.N(I18N[S.lang].set_data)) || null);
    if (!cab.asElement()) { ok('4 «Tus datos» en Ajustes', false, k); throw new Error('sin «Tus datos»'); }
    await cab.asElement().click(); await pg.waitForTimeout(400);
    const F = await pg.evaluate(FILA, L), f0 = await pg.evaluate(forma);
    ok('4 «Tus datos» se abre tocando su rótulo', F.abierto, `${k}: ${f0}`);
    ok('4 «Tus datos» abre su pantalla (fila 45, 6v8.40)', F.pant, `${k}: ${f0}`);
    ok('4 la primera fila de «Tus datos» dice lg_row', F.t0 === L.lg_row, `${k}: «${F.t0}»`);
    ok('4 la fila lleva «›»', F.chev, k);
    ok('4 la fila está encima de «Descargar respaldo»', F.t1 === F.backup && F.encima, `${k}: segunda «${F.t1}» (${F.a1})`);
    const igual = (a, b) => a && b && ['h', 'l', 'w', 'bg', 'pl', 'bb', 'fs', 'fw', 'ff', 'col'].filter(p => a[p] !== b[p]);
    const d1 = igual(F.e0, F.e1), d2 = igual(F.e0, F.e2);
    ok('4 la fila con el mismo alto y estilo que sus vecinas', d1 && !d1.length && d2 && !d2.length, `${k}: distinto ${JSON.stringify(d1)} / ${JSON.stringify(d2)}: ${JSON.stringify([F.e0, F.e1])}`);
    ok('4 toques de 44 px o más en «Tus datos»', F.n > 0 && !F.toques.length, `${k}: ${F.toques.join(', ')}`);
    ok('4 Ajustes: nada fuera de la pantalla', !F.fuera.length && F.sx <= F.W, `${k}: ${F.fuera.slice(0, 3).join(' | ')} ancho ${F.sx}`);
    const filaH = async () => (await pg.evaluateHandle(L => { const { N } = window.__lg; const cab = [...document.querySelectorAll('#view .aj-cab')].find(b => N(b.textContent) === N(I18N[S.lang].set_data));
      const c = document.querySelector('#sheet.open .reac-pant[data-g="datos"]') || cab && (document.getElementById(cab.getAttribute('aria-controls')) || cab.closest('.aj-grupo').querySelector('.aj-cuerpo')); if (!c) return null; const cont = c.querySelector('.aj-filas') || c;
      return [...cont.children].find(e => N(e.textContent).replace(/\s*›\s*$/, '') === L.lg_row) || null; }, L)).asElement();
    for (const como of ['Atrás', 'history.back()']) {
      const fila = await filaH(); if (!fila) { ok('4 tocar la fila abre la hoja', false, `${k}: no hay fila`); break; }
      const antes = await pg.evaluate(forma); await fila.click(); await pg.waitForTimeout(900);
      const H = await pg.evaluate(HOJA, L);
      ok('4 tocar la fila abre la hoja', H.abierta, k);
      if (H.abierta && como === 'Atrás') {
        ok('4 la hoja: título lg_row', H.titulo, `${k}: ${JSON.stringify(H.h3)}`);
        ok('4 la hoja: lg_p1, lg_p2 y lg_p3', H.ps.every(Boolean), `${k}: ${JSON.stringify(H.ps)}`);
        ok('4 la hoja: frases, política, términos, pie y Atrás en ese orden', H.enOrden, `${k}: ${JSON.stringify(H.tops)}`);
        const pq = decodeURI(URL_DE(POL(lang))), tq = decodeURI(URL_DE(TER(lang)));
        ok('4 «Leer la política de privacidad» apunta a privacidad.html (privacy.html en inglés, 6v8.51) con target _blank', !!H.pr && H.pr.tag === 'A' && !!H.pr.abs && decodeURI(H.pr.abs) === pq && H.pr.target === '_blank', `${k}: ${JSON.stringify(H.pr)}`);
        ok('4 «Leer los términos» apunta a terminos.html (terms.html en inglés) con target _blank', !!H.te && H.te.tag === 'A' && !!H.te.abs && decodeURI(H.te.abs) === tq && H.te.target === '_blank', `${k}: ${JSON.stringify(H.te)}`);
        ok('4 la política botón lleno, los términos botón suave', !!H.pr && !!H.te && /\bbtn\b/.test(H.pr.cls) && !/\bsoft\b/.test(H.pr.cls) && /\bbtn\b/.test(H.te.cls) && /\bsoft\b/.test(H.te.cls), `${k}: «${H.pr && H.pr.cls}» / «${H.te && H.te.cls}»`);
        ok('4 el pie «Versión del [fecha]» en la letra de ayuda', H.ver && H.letraAyuda, `${k}: pie ${H.ver}, letra ${H.letraAyuda}`);
        ok('4 «Atrás» al final de la hoja', H.atras >= 1 && H.atrasUlt, `${k}: ${H.atras}`);
        ok('4 la hoja: nada fuera de la pantalla', !H.fuera.length, `${k}: ${H.fuera.slice(0, 3).join(' | ')}`);
        ok('4 la hoja: toques de 44 px o más', !H.toques.length, `${k}: ${H.toques.join(', ')}`);
        if (w === 440 && th === 'light') for (const [txt, f] of [[L.lg_read_priv, POL(lang)], [L.lg_read_terms, TER(lang)]]) {
          const b = (await pg.evaluateHandle(tx => { const e = window.__lg.hondo(document.querySelector('#sheet.open') || document.body, tx); return e && (e.closest('a, button') || e); }, txt)).asElement(); let u = null;
          if (b) { const [np] = await Promise.all([ctx.waitForEvent('page', { timeout: 4000 }).catch(() => null), b.click().catch(() => {})]); if (np) { await np.waitForLoadState().catch(() => {}); u = np.url(); await np.close(); } }
          ok('4 tocar el botón abre la página en otra ventana', !!u && decodeURI(u) === decodeURI(URL_DE(f)), `${k} ${f}: ${u}`); } }
      if (!H.abierta) break;
      if (como === 'Atrás') { const b = (await pg.evaluateHandle(() => { const sh = document.querySelector('#sheet.open') || document.querySelector('#sheet'); const a = [...sh.querySelectorAll('button, a')].filter(window.__lg.vis).filter(b => window.__lg.N(b.textContent).replace(/^‹\s*/, '') === window.__lg.N(I18N[S.lang].ob_back)); return a[a.length - 1] || null; })).asElement();
        if (b) await b.click(); else ok('4 «Atrás» al final de la hoja', false, `${k}: no hay Atrás`); }
      else await pg.evaluate(() => history.back());
      await pg.waitForTimeout(900);
      const y = await pg.evaluate(() => ({ hoja: !!document.querySelector('#sheet.open'), set: document.body.classList.contains('set-mode'), h3: [...document.querySelectorAll('#sheet.open h3')].map(e => window.__lg.N(e.textContent)), dat: window.__lg.N(I18N[S.lang].set_data) }));
      const despues = await pg.evaluate(forma), fila2 = await filaH();
      if (F.pant) ok(`4 ${como} cierra la hoja y vuelve a la pantalla «Tus datos» como estaba`, y.hoja && y.set && despues === antes && despues === 'p:datos' && y.h3[0] === y.dat && !!fila2, `${k}: hoja ${y.hoja}, ajustes ${y.set}, ${antes} → ${despues}, ${JSON.stringify(y.h3)}, fila ${!!fila2}`);
      else ok(`4 ${como} cierra la hoja y deja Ajustes con «Tus datos» abierto como estaba`, !y.hoja && y.set && despues === antes && /^..1/.test(despues) && !!fila2, `${k}: hoja ${y.hoja}, ajustes ${y.set}, ${antes} → ${despues}, fila ${!!fila2}`); }
    } catch (e) { ok('4 Ajustes se pudo recorrer', false, `${k}: ${String(e.message).split('\n')[0]}`); }
    consola(k, pg); await ctx.close(); }

  // ================= 5. La encuesta =================
  { const f = path.join(DIR, 'encuesta.html'); let antes = null;
    try { antes = process.env.ENC_ANTES ? fs.readFileSync(process.env.ENC_ANTES, 'utf8') : execFileSync('git', ['-C', REPO, 'show', '567352ea~1:app/encuesta.html'], { encoding: 'utf8' }); } catch (e) { ok('5 la encuesta de antes (567352ea~1) se pudo leer', false, String(e.message).slice(0, 100)); }
    if (!fs.existsSync(f)) ok('5 la encuesta existe', false, f);
    else if (antes) { const src = fs.readFileSync(f, 'utf8');
      const nombres = s => [...new Set([...s.matchAll(/<(?:input|textarea|select)\b[^>]*\bname="([^"]+)"/g)].map(m => m[1]))].sort();
      const nA = nombres(antes), nH = nombres(src), faltan = nA.filter(n => !nH.includes(n)), sobran = nH.filter(n => !nA.includes(n));
      ok('5 de los campos de antes faltan exactamente pago, rebajo y bancos', faltan.join() === 'bancos,pago,rebajo', `faltan ${faltan.join() || 'nada'}`);
      if (sobran.length) console.log(`(nota) la encuesta tiene campos nuevos que no estaban en 567352ea~1: ${sobran.join(', ')} (el hilo de la encuesta la reescribe aparte; no se juzgan aquí)`);
      ok('5 sin campos name=pago|rebajo|bancos', !/name\s*=\s*["']?(pago|rebajo|bancos)\b/.test(src), (src.match(/name\s*=\s*["']?(pago|rebajo|bancos)\b/g) || []).join());
      const PROH = [/¿Cada cuánto te pagan\?/, /Cómo me pagan/, /rebaj/i, /SINPE/i, /Con qué banco/i, /Banco Popular/, /\bpago\s*:/, /\brebajo\s*:/, /\bbancos\s*:/];
      ok('5 sin los textos de las tres preguntas ni sus rótulos', PROH.every(r => !r.test(src)), PROH.filter(r => r.test(src)).map(String).join(' '));
      const LA = (() => { const m = antes.match(/var LABELS=(\{[^}]*\})/); try { return m ? (new Function('return ' + m[1]))() : null; } catch (e) { return null; } })();
      const [ctx, pg] = await nueva({ w: 390, h: 844, encuesta: true });
      await ctx.addInitScript(() => { window.__copiado = null; try { Object.defineProperty(navigator, 'clipboard', { configurable: true, value: { writeText: t => { window.__copiado = t; return Promise.resolve(); }, readText: () => Promise.resolve(window.__copiado || '') } }); } catch (e) {}
        const ex = document.execCommand.bind(document); document.execCommand = c => { if (c === 'copy') { const a = document.activeElement; window.__copiado = a && a.value; return true; } return ex(c); }; });
      try { await pg.goto('file://' + f); await pg.waitForTimeout(300);
        const vista = await pg.evaluate(() => document.body.innerText);
        ok('5 a la vista no pregunta pago, rebajos ni bancos', !/te pagan|rebaj|SINPE|Con qué banco|Banco Popular/i.test(vista), (vista.match(/.{0,30}(te pagan|rebaj|SINPE|Con qué banco|Banco Popular).{0,30}/i) || [''])[0]);
        const llenos = await pg.evaluate(() => { const f = document.getElementById('f') || document.querySelector('form'); const vistos = new Set();
          for (const el of f.elements) { if (!el.name) continue; if (el.type === 'radio') { if (!vistos.has(el.name)) { el.checked = true; vistos.add(el.name); } } else if (el.type === 'checkbox') { el.checked = true; vistos.add(el.name); }
            else if (el.tagName === 'SELECT') { const o = [...el.options].find(o => o.value); if (o) { el.value = o.value; vistos.add(el.name); } } else if (/^(text|tel|number|search|email|url|textarea|)$/.test(el.type) || el.tagName === 'TEXTAREA') { el.value = el.type === 'tel' ? '88887777' : el.type === 'number' ? '5' : 'respuesta ' + el.name; vistos.add(el.name); } }
          return [...vistos]; });
        const copiar = await pg.$('#copy') || await pg.$('button:has-text("Copiar")'); if (copiar) await copiar.click(); await pg.waitForTimeout(300);
        const msg = await pg.evaluate(() => window.__copiado);
        ok('5 «Copiar las respuestas» arma el mensaje', typeof msg === 'string' && msg.length > 20, String(msg).slice(0, 80));
        const prohMsg = [/Cómo me pagan/, /te pagan/i, /rebaj/i, /SINPE/i, /banco te llegan/i, /Banco Popular/, /BAC, BN/, /una vez al mes/i];
        ok('5 el mensaje no lleva pago, rebajos ni bancos', typeof msg === 'string' && prohMsg.every(r => !r.test(msg)), String(msg).split('\n').filter(l => prohMsg.some(r => r.test(l))).join(' | ').slice(0, 300));
        if (LA) { const quedan = llenos.filter(n => LA[n]), sinRot = quedan.filter(n => !(msg || '').split('\n').some(l => l.startsWith(LA[n] + ': ')));
          ok('5 las demás preguntas de antes siguen en el mensaje, con su rótulo de antes', !!msg && quedan.length === Object.keys(LA).length - 3 && !sinRot.length, `sin rótulo: ${sinRot.join(', ')}; ${quedan.length} de ${Object.keys(LA).length - 3}`); }
        else ok('5 las demás preguntas de antes siguen en el mensaje, con su rótulo de antes', false, 'no pude leer LABELS de la versión de antes');
        const env = await pg.$('#send') || await pg.$('button:has-text("WhatsApp")'); if (env) await env.click().catch(() => {}); await pg.waitForTimeout(600);
        const wa = pg.__wa && decodeURIComponent((pg.__wa.split('text=')[1] || '').replace(/\+/g, ' '));
        ok('5 lo que sale por WhatsApp es lo mismo, sin pago, rebajos ni bancos', !!wa && wa === msg && prohMsg.every(r => !r.test(wa)), String(pg.__wa).slice(0, 120));
      } catch (e) { ok('5 la encuesta se pudo recorrer', false, String(e.message).split('\n')[0]); }
      ok('7 sin errores de consola', !pg.__err.length, 'encuesta: ' + pg.__err.slice(0, 3).join(' | ')); await ctx.close(); } }

  // ================= 6. politica_vs_codigo.py =================
  { const dir = path.join(DIR, '..', 'pruebas'), py = path.join(dir, 'politica_vs_codigo.py');
    if (!fs.existsSync(py)) ok('6 pruebas/politica_vs_codigo.py existe', false, py);
    else { ok('6 pruebas/politica_vs_codigo.py existe', true); const r = spawnSync('python3', ['-I', 'politica_vs_codigo.py'], { cwd: dir, encoding: 'utf8' });
      ok('6 politica_vs_codigo.py pasa sin argumentos', r.status === 0 && /^OK/m.test(r.stdout), `salida ${r.status}: ${N(r.stdout + r.stderr).slice(0, 300)}`); } }

  await br.close();
  let bien = 0, de = 0; for (const [k, v] of Object.entries(res)) { bien += v.bien; de += v.de; console.log(`${v.bien === v.de ? 'OK' : 'FALLA'} ${k}: ${v.bien} de ${v.de}`); if (v.bien !== v.de) for (const d of det[k]) console.log('      ' + d.slice(0, 500)); }
  const malas = Object.values(res).filter(v => v.bien !== v.de).length;
  console.log(`${bien} de ${de} comprobaciones · ${Object.keys(res).length - malas} de ${Object.keys(res).length} reglas bien`);
  process.exit(malas ? 1 : 0); })().catch(e => { console.log('FALLA la prueba no terminó: ' + String(e.stack).slice(0, 400)); process.exit(1); });
