// Cajas claras · paso 2: barre cada hoja de datos/rutas.json a 440 y 320, de día y de noche, y busca:
//  (1) cajas claras: elemento dentro de #sheet.open con fondo propio, fondo compuesto (transparencias resueltas contra lo de atrás, hasta el
//      color de la hoja) con luminancia relativa > 0,35 y más de 24 × 24 px. Los que pintan con degradado se miden con píxeles (pixeles.py).
//  (2) texto con contraste < 4,5:1 (3:1 si es grande), peor píxel, con contraste8.py (sin cambiarlo) sobre capturas de cada tramo de la hoja.
//  (3) rayas de día: borde (o raya de ≤ 2 px) cuyo color es igual al valor de día de un token que de
//      noche es otro y que la hoja oscura no redefine (el mismo caso de --accent-soft).
//  (4) el caso contrario: piezas oscuras (luminancia < 0,10, > 24 × 24) en las 4 pestañas de día, fuera de la hoja y del aviso. Solo se listan.
// Excepciones a propósito (van aparte): #confirm, el botón albaricoque, la ficha .cr-ficha, colores del anillo y barras de color, el aviso, fotos y stickers.
// Variantes: «error» (campos vacíos y tocar el botón de guardar: la app sacude y enfoca el campo) y «menu» (los <details> cerrados, abiertos).
// Sale con 1 si hay hallazgos que no son excepción. Variables: SIN_CAJAS=1, ARREGLO=1 (ver comun.js), SOLO=440-light (un ancho y tema), ETQ=nombre de la corrida.
// Uso: HC_PUERTO=8128 bash ./con-servidor-p.sh node tanda2/cajas-claras/barrer.js
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'); const { execFileSync } = require('child_process');
const C = require('./comun');
const ETQ = process.env.ETQ || (process.env.ARREGLO ? 'con-arreglo' : process.env.SIN_CAJAS ? 'sin-cajas' : 'base');
const TMP = path.join(process.env.HC_SCRATCH, 'cajas-tmp', ETQ); fs.rmSync(TMP, { recursive: true, force: true }); fs.mkdirSync(path.join(TMP, 'cap'), { recursive: true });
const CONFS = [[440, 956, 'light'], [440, 956, 'dark'], [320, 568, 'light'], [320, 568, 'dark']].filter(c => !process.env.SOLO || process.env.SOLO === c[0] + '-' + c[2]);
const ESTADOS = (process.env.ESTADOS || 'base,pro,vacio,ajustes').split(',');
const slug = s => (s || '').normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 40);

// ---------- en la página ----------
const MEDIR = (cfg) => {
  const R = cfg.raiz === 'view' ? document.querySelector('.app') : cfg.raiz === 'ajustes' ? document.querySelector('#view') : document.querySelector('#sheet.open'); if (!R) return null;
  const parse = s => { if (!s || s === 'transparent') return [0, 0, 0, 0]; let m = s.match(/^rgba?\(([^)]+)\)/); if (m) { const v = m[1].split(/[\s,\/]+/).filter(Boolean).map(parseFloat); return [v[0], v[1], v[2], v.length > 3 ? v[3] : 1]; }
    m = s.match(/^color\(srgb ([^)]+)\)/); if (m) { const v = m[1].split(/[\s\/]+/).filter(Boolean).map(parseFloat); return [v[0] * 255, v[1] * 255, v[2] * 255, v.length > 3 ? v[3] : 1]; } return null; };
  const lin = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
  const lum = c => 0.2126 * lin(c[0]) + 0.7152 * lin(c[1]) + 0.0722 * lin(c[2]);
  const over = (c, b) => [c[0] * c[3] + b[0] * (1 - c[3]), c[1] * c[3] + b[1] * (1 - c[3]), c[2] * c[3] + b[2] * (1 - c[3]), 1];
  const hx = c => '#' + c.slice(0, 3).map(v => Math.round(v).toString(16).padStart(2, '0')).join('').toUpperCase();
  const cerca = (a, b, t) => a && b && Math.abs(a[0] - b[0]) <= t && Math.abs(a[1] - b[1]) <= t && Math.abs(a[2] - b[2]) <= t;
  // fondo de partida: la hoja (opaca) o, en las pestañas, el del body
  let baseEl = R; while (baseEl.parentElement && !((parse(getComputedStyle(baseEl).backgroundColor) || [0, 0, 0, 0])[3] > 0.5)) baseEl = baseEl.parentElement;
  let base = parse(getComputedStyle(baseEl).backgroundColor); base = [base[0], base[1], base[2], 1];
  // tokens: valor dentro de la hoja (o raíz), valor de día y de noche en la raíz
  const probe = (val, dentro) => { const d = document.createElement('div'); d.style.cssText = 'position:absolute;width:1px;height:1px;background-color:' + val; (dentro || document.body).appendChild(d); const c = getComputedStyle(d).backgroundColor; d.remove(); return parse(c); };
  const html = document.documentElement, eraLight = html.classList.contains('light');
  const kc = cfg.raiz + '|' + html.className + '|' + document.styleSheets.length; window.__tokc = window.__tokc || {}; let tok, fuga;
  if (window.__tokc[kc]) { [tok, fuga] = window.__tokc[kc]; } else {
  const nombres = new Set(); for (const sh of document.styleSheets) { let rs; try { rs = sh.cssRules; } catch (e) { continue; } const t = [...rs].map(r => r.cssText).join('\n'); for (const m of t.matchAll(/(--[a-zA-Z0-9-]+)\s*:/g)) nombres.add(m[1]); }
  tok = {};
  for (const n of nombres) { const enHoja = probe(`var(${n}, rgba(1,2,3,0))`, R); if (!enHoja || (enHoja[3] === 0 && enHoja[0] === 1)) continue; tok[n] = { hoja: enHoja }; }
  for (const n in tok) tok[n].raizAhora = probe(`var(${n})`, document.body);
  html.classList.toggle('light'); for (const n in tok) tok[n].raizOtro = probe(`var(${n})`, document.body); html.classList.toggle('light'); getComputedStyle(html).color;
  for (const n in tok) { tok[n].dia = eraLight ? tok[n].raizAhora : tok[n].raizOtro; tok[n].noche = eraLight ? tok[n].raizOtro : tok[n].raizAhora; }
  // token de día que se filtra: de día y de noche vale distinto, y dentro de la hoja oscura sigue con el valor de día
  fuga = Object.keys(tok).filter(n => { const t = tok[n]; return eraLight && t.dia && t.noche && !cerca(t.dia, t.noche, 2) && cerca(t.hoja, t.dia, 1) && t.dia[3] > 0; }); window.__tokc[kc] = [tok, fuga]; }
  const tokensDe = c => Object.keys(tok).filter(n => cerca(tok[n].hoja, c, 1) && Math.abs((tok[n].hoja[3]) - c[3]) < 0.02).slice(0, 4);
  const apri = probe('var(--apricot)', R), apri2 = probe('var(--cr-apri)', R); const rings = []; for (let i = 1; i <= 12; i++) rings.push(probe(`var(--ring-${i})`, R));
  const vis = el => { const r = el.getBoundingClientRect(); if (r.width < 1 || r.height < 1) return false; if (el.closest('details:not([open]) > :not(summary)')) return false;
    for (let e = el; e && e !== document.body; e = e.parentElement) { const s = getComputedStyle(e); if (s.display === 'none' || s.visibility === 'hidden' || parseFloat(s.opacity) < 0.05) return false; } return true; };
  const opac = el => { let o = 1; for (let e = el; e && e !== document.body; e = e.parentElement) o *= parseFloat(getComputedStyle(e).opacity); return o; };
  const fondoDe = el => { const cad = []; for (let e = el; e && e !== R.parentElement; e = e.parentElement) cad.push(e); let c = base;
    for (let i = cad.length - 1; i >= 0; i--) { const e = cad[i]; if (e === baseEl) continue; const b = parse(getComputedStyle(e).backgroundColor); if (b && b[3] > 0) { let o = 1; for (let k = i; k >= 0 && false; k--); c = over([b[0], b[1], b[2], b[3] * opac(e) / (e.parentElement ? opac(e.parentElement) || 1 : 1)], c); } } return c; };
  const sel = el => { let s = el.tagName.toLowerCase(); if (el.id) s += '#' + el.id; const cl = [...el.classList].slice(0, 2); if (cl.length) s += '.' + cl.join('.'); const a = el.getAttribute('data-action'); if (a) s += `[data-action=${a}]`; return s; };
  const ruta = el => { const r = []; for (let e = el; e && e !== R; e = e.parentElement) r.unshift([...e.parentElement.children].indexOf(e)); return r; };
  const texto = el => (el.innerText || el.getAttribute('aria-label') || '').replace(/\s+/g, ' ').trim().slice(0, 80);
  const SKIP = el => el.closest('#confirm') || el.closest('.toast,#toast') || (cfg.raiz === 'view' && (el.closest('#sheet') || el.closest('.shade')));
  const cajas = [], excep = [], bordes = [], pix = [];
  const todos = [...R.querySelectorAll('*')].filter(e => !(e instanceof SVGElement) || e.tagName.toLowerCase() === 'svg');
  for (const el of todos) {
    if (SKIP(el) || !vis(el)) continue; const s = getComputedStyle(el), r = el.getBoundingClientRect();
    const own = parse(s.backgroundColor), img = s.backgroundImage !== 'none';
    const fondo = fondoDe(el);
    // (3) rayas: bordes, o una caja de ≤ 2 px con fondo
    const lados = ['Top', 'Right', 'Bottom', 'Left'].filter(k => parseFloat(s['border' + k + 'Width']) >= 0.5 && s['border' + k + 'Style'] !== 'none' && (parse(s['border' + k + 'Color']) || [0, 0, 0, 0])[3] > 0.05);
    const rayaFina = own && own[3] > 0.05 && (r.height <= 2.5 || r.width <= 2.5) && Math.max(r.width, r.height) > 12;
    if (cfg.raiz !== 'view' && (lados.length || rayaFina)) {
      const bc = rayaFina ? own : parse(s['border' + lados[0] + 'Color']); const detras = rayaFina ? fondoDe(el.parentElement) : fondo; const comp = over([bc[0], bc[1], bc[2], bc[3] * opac(el)], detras);
      const fu = fuga.filter(n => cerca(tok[n].dia, bc, 1) && Math.abs(tok[n].dia[3] - bc[3]) < 0.02);
      if (fu.length) bordes.push({ selector: sel(el), ruta: ruta(el), texto: texto(el).slice(0, 40), color: hx(comp), alfa: +bc[3].toFixed(2), luminancia: +lum(comp).toFixed(3), lados: rayaFina ? ['raya'] : lados, tokens: fu.length ? fu : tokensDe(bc), porque: fu.length ? 'token de día' : 'raya clara', w: Math.round(r.width), h: Math.round(r.height), x: r.left, y: r.top });
    }
    if (r.width <= 24 || r.height <= 24) continue;
    if (!(own && own[3] > 0.02) && !img) continue;
    if (el === R) continue;
    const L = lum(fondo);
    const fila = { selector: sel(el), ruta: ruta(el), texto: texto(el), fondo: hx(fondo), propio: own ? hx(own) + (own[3] < 1 ? '/' + own[3].toFixed(2) : '') : null, luminancia: +L.toFixed(3), w: Math.round(r.width), h: Math.round(r.height), x: r.left, y: r.top, tokens: own && own[3] > 0.02 ? tokensDe(own) : [], degradado: img };
    if (cfg.raiz === 'view') { if (L < 0.10 && own && own[3] > 0.02) cajas.push(fila); if (img) pix.push(fila); continue; }
    if (img && !(own && own[3] > 0.02 && L > 0.35)) { pix.push(fila); continue; }
    if (L <= 0.35) continue;
    let ex = null; const cl = (el.className && el.className.baseVal !== undefined ? el.className.baseVal : el.className) + '';
    if (cerca(fondo, apri, 3) || cerca(fondo, apri2, 3)) ex = 'botón albaricoque';
    else if (el.matches('.cr-ficha')) ex = 'ficha de color de la deuda';
    else if (rings.some(c => cerca(fondo, c, 3)) || /ring|bar|prog|fill|meter|track|swatch|sw-|dcol|bg-ci/i.test(cl)) ex = 'color de deuda, anillo o barra';
    else if (el.tagName === 'IMG' || el.tagName.toLowerCase() === 'svg' || /stk|sticker|photo|foto|album|art/i.test(cl) || [...el.querySelectorAll('img,svg')].some(i => { const q = i.getBoundingClientRect(); return q.width * q.height > 0.6 * r.width * r.height; })) ex = 'foto o sticker';
    if (ex) excep.push(Object.assign({ excepcion: ex }, fila)); else cajas.push(fila);
  }
  return { cajas, excep, bordes, pix, fuga, base: hx(base) };
};
// textos visibles en la ventana (para contraste8.py) y cajas con degradado a medir con píxeles
const TEXTOS = (raiz) => {
  const R = document.querySelector(raiz); const W = innerWidth, H = innerHeight;
  const fb = raiz === '#view' ? null : R.querySelector('.full-bar'); const top = Math.max(0, R.getBoundingClientRect().top, fb && fb.getBoundingClientRect().height ? fb.getBoundingClientRect().bottom : 0);
  const parse = s => { const m = s.match(/^rgba?\(([^)]+)\)/); if (!m) return null; const v = m[1].split(/[\s,\/]+/).filter(Boolean).map(parseFloat); return [v[0], v[1], v[2], v.length > 3 ? v[3] : 1]; };
  const items = []; const tw = document.createTreeWalker(R, NodeFilter.SHOW_TEXT); let n;
  while ((n = tw.nextNode())) { const t = n.textContent.replace(/\s+/g, ' ').trim(); if (!t) continue; const p = n.parentElement; if (!p || p.closest('script,style,svg,#confirm')) continue;
    let o = 1, ok = true; for (let e = p; e && e !== document.body; e = e.parentElement) { const s = getComputedStyle(e); if (s.display === 'none' || s.visibility === 'hidden') { ok = false; break; } o *= parseFloat(s.opacity); } if (!ok || o < 0.05) continue;
    if (p.closest('details:not([open]) > :not(summary)')) continue;
    if (p.closest('[disabled],[aria-disabled=true]')) continue; // desactivado: WCAG no lo exige
    const s = getComputedStyle(p); const c = parse(s.color); if (!c || c[3] === 0) continue;
    const rg = document.createRange(); rg.selectNodeContents(n); const rr = rg.getBoundingClientRect(); if (rr.width < 2 || rr.height < 2) continue;
    if (rr.top < top - 0.5 || rr.bottom > H + 0.5 || rr.left < -0.5 || rr.right > W + 0.5) continue;
    items.push({ t: t.slice(0, 60), c: c.slice(0, 3), a: c[3] * o, x: rr.left, y: rr.top, w: rr.width, h: rr.height, fs: parseFloat(s.fontSize), fw: parseInt(s.fontWeight) }); }
  return items;
};

(async () => {
  const t0 = new Date().toISOString();
  const R = JSON.parse(fs.readFileSync(path.join(C.O, 'datos', 'rutas.json'), 'utf8')).rutas.filter(r => ESTADOS.includes(r.estado) && r.tab !== 'settings')
    .concat(ESTADOS.includes('ajustes') ? JSON.parse(fs.readFileSync(path.join(C.O, 'datos', 'rutas-ajustes.json'), 'utf8')).rutas.filter(r => !r.pasos.some(s => JSON.parse(s.ds).action === 'home')).map(r => Object.assign(r, { estado: 'ajustes' })) : []);
  const SNAPS = { base: null, ajustes: null, pro: fs.readFileSync(path.join(C.HS, 'datos', 'estado-pro.json'), 'utf8'), vacio: fs.readFileSync(path.join(C.O, 'datos', 'estado-vacio.json'), 'utf8') };
  const br = await chromium.launch(); const filas = [], excepciones = [], noAbiertas = [], abiertas = new Set(), oscuras = [], fugas = new Set(); const pixItems = {}; let tomas = 0; const errores = [];
  const capNombres = new Set();
  const tareas = []; for (const est of ESTADOS) for (const c of CONFS) tareas.push([est, ...c]);
  // dos páginas a la vez dentro del MISMO proceso de Playwright (un solo navegador): la mitad del tiempo
  const una = async ([est, w, h, th]) => {
    const [ctx, pg] = await C.abrir(br, w, h, th, SNAPS[est], { ajustes: est === 'ajustes' }); const snap = await pg.evaluate(() => JSON.stringify(S));
    const dn = th === 'light' ? 'dia' : 'noche';
    // (4) el caso contrario: las 4 pestañas de día, sin hoja
    if (est === 'base' && th === 'light') for (const tab of ['today', 'debts', 'savings', 'progress']) {
      await C.volver(pg, snap, tab, []); await C.quieto(pg); const m = await pg.evaluate(MEDIR, { raiz: 'view' });
      for (const f of m.cajas) oscuras.push(Object.assign({ pestana: tab, ancho: w, tema: th }, f));
    }
    const rs = R.filter(r => r.estado === est && (!process.env.HOJA || r.cadena.join(' › ').includes(process.env.HOJA)));
    for (const r of rs) {
      const variantes = ['normal']; if ((est === 'base' || est === 'ajustes') && w === 440) variantes.push('error', 'menu'); // estados de error y menú: solo a 440 (tiempo)
      const RAIZ = r.vista ? '#view' : '#sheet.open', SCR = r.vista ? 'document.scrollingElement' : "$('sheet')";
      for (const v of variantes) {
        const hoja = r.cadena.join(' › '); const id = `${est}-${slug(r.familia)}-${slug(r.tit)}`;
        const ok = await C.volver(pg, snap, r.tab, r.pasos); await C.quieto(pg);
        if (!ok || !(r.vista || await pg.evaluate(() => sheetOpen()))) { if (v === 'normal') noAbiertas.push({ estado: est, hoja, ancho: w, tema: th, porque: ok ? 'el último toque no abrió una hoja' : 'no se pudo repetir el camino' }); break; }
        if (r.vista && v !== 'normal') continue;
        const tit0 = await pg.evaluate(() => (($('sheetBody').querySelector('h3') || {}).textContent || '').replace(/\s+/g, ' ').trim());
        if (v === 'error') { const hecho = await pg.evaluate(() => { const ins = [...document.querySelectorAll('#sheet.open input')].filter(i => i.getBoundingClientRect().width > 0 && /text|number|tel|decimal|search|^$/.test(i.type)); if (!ins.length) return false;
            ins.forEach(i => { i.value = ''; i.dispatchEvent(new Event('input', { bubbles: true })); });
            const ap = getComputedStyle(document.documentElement).getPropertyValue('--apricot'); const bs = [...document.querySelectorAll('#sheet.open button, #sheet.open [data-action]')].filter(b => b.getBoundingClientRect().width > 0 && (b.matches('.btn.primary, .primary') || /241, 179, 140/.test(getComputedStyle(b).backgroundColor)));
            if (!bs.length) return false; bs[0].click(); return true; });
          if (!hecho) continue; await pg.waitForTimeout(700);
          const sigue = await pg.evaluate(t => sheetOpen() && !askOpen() && (($('sheetBody').querySelector('h3') || {}).textContent || '').replace(/\s+/g, ' ').trim() === t, tit0); if (!sigue) continue; }
        if (v === 'menu') { const n = await pg.evaluate(() => { const d = [...document.querySelectorAll('#sheet.open details:not([open])')].filter(x => x.getBoundingClientRect().width > 0); d.forEach(x => x.open = true); return d.length; }); if (!n) continue; await pg.waitForTimeout(400); }
        abiertas.add(est + '|' + hoja);
        await pg.evaluate(c => { eval(c).scrollTop = 0; }, SCR); await pg.waitForTimeout(150);
        const m = await pg.evaluate(MEDIR, { raiz: r.vista ? 'ajustes' : 'sheet' }); m.fuga.forEach(x => fugas.add(x));
        const como = r.tab + ': ' + r.pasos.map(s => s.txt || JSON.parse(s.ds).action).join(' › ') + (v !== 'normal' ? ` (+${v})` : '');
        const base = { hoja, estado: est, variante: v, como, tema: th, ancho: w };
        for (const f of m.cajas) filas.push(Object.assign({ tipo: 'caja clara' }, base, f));
        for (const f of m.bordes) filas.push(Object.assign({ tipo: 'raya de día' }, base, f));
        for (const f of m.excep) excepciones.push(Object.assign({ tipo: 'caja clara (excepción)' }, base, f));
        // capturas recortadas de cada caja y raya halladas
        for (const f of m.cajas.concat(m.bordes)) {
          const nom = `${slug(r.tit) || slug(r.familia)}-${slug(f.selector.replace(/\[.*$/, '')).slice(0, 24)}-${w}-${dn}${est !== 'base' ? '-' + est : ''}${v !== 'normal' ? '-' + v : ''}.png`; f.captura = nom;
          if (capNombres.has(nom)) continue; capNombres.add(nom);
          const caja = await pg.evaluate(rt => { let e = document.querySelector(rt[1]); for (const i of rt[0]) e = e.children[i]; e.scrollIntoView({ block: 'center' }); const q = e.getBoundingClientRect(); return [q.left, q.top, q.width, q.height]; }, [f.ruta, RAIZ]); await pg.waitForTimeout(250);
          const q = await pg.evaluate(rt => { let e = document.querySelector(rt[1]); for (const i of rt[0]) e = e.children[i]; const q = e.getBoundingClientRect(); return [q.left, q.top, q.width, q.height]; }, [f.ruta, RAIZ]);
          const x = Math.max(0, q[0] - 16), y = Math.max(0, q[1] - 16), x2 = Math.min(w, q[0] + q[2] + 16), y2 = Math.min(h, q[1] + q[3] + 16);
          if (x2 - x > 4 && y2 - y > 4) await pg.screenshot({ path: path.join(TMP, 'cap', nom), clip: { x, y, width: x2 - x, height: y2 - y } });
        }
        // contraste y degradados: tramo por tramo
        const alto = await pg.evaluate(c => { const s = eval(c); return [s.scrollHeight, s.clientHeight]; }, SCR); const paso = Math.max(200, alto[1] - 120);
        for (let k = 0, y = 0; k < 6; k++, y += paso) {
          await pg.evaluate(([y, c]) => { eval(c).scrollTop = y; }, [y, SCR]); await pg.waitForTimeout(200);
          const items = await pg.evaluate(TEXTOS, RAIZ); const pxs = (await pg.evaluate(MEDIR, { raiz: r.vista ? 'ajustes' : 'sheet' })).pix.filter(c => c.y >= 0 && c.y + c.h <= h && c.selector !== 'div.full-bar');
          // la captura va SIN letra (color transparente): así los píxeles son solo el fondo, y contraste8.py elige el peor fondo de la caja del texto
          const st = await pg.addStyleTag({ content: '*,*::placeholder{color:transparent!important;-webkit-text-fill-color:transparent!important;caret-color:transparent!important;text-shadow:none!important}' }); await pg.waitForTimeout(60);
          const nm = `${id}-${v}-${w}-${th}-s${k}`; await pg.screenshot({ path: path.join(TMP, `c-${nm}.png`) }); tomas++;
          await st.evaluate(e => e.remove());
          fs.writeFileSync(path.join(TMP, `c-${nm}.png.json`), JSON.stringify({ w, items, cajas: pxs }));
          pixItems[nm] = base;
          if (y + alto[1] >= alto[0]) break;
        }
      }
    }
    errores.push(...pg._err.slice(0, 3)); await ctx.close(); process.stdout.write(`[${est} ${w} ${th}]`);
  };
  const PAR = +(process.env.PAR || 2); await Promise.all([...Array(PAR)].map(async () => { while (tareas.length) await una(tareas.shift()); }));
  await br.close();
  // contraste8.py (sin cambiarlo) sobre las capturas; pixeles.py para cajas con degradado
  const sal = execFileSync('python3', [path.join(C.D, 'contraste8.py'), TMP], { maxBuffer: 1 << 26 }).toString();
  fs.writeFileSync(path.join(TMP, 'contraste8-salida.txt'), sal);
  const con = JSON.parse(fs.readFileSync(path.join(TMP, 'contraste8.json'), 'utf8')).texto;
  const px = JSON.parse(execFileSync('python3', [path.join(C.O, 'pixeles.py'), TMP], { maxBuffer: 1 << 26 }).toString());
  for (const [k, v] of Object.entries(con)) { const b = pixItems[k]; if (!b) continue; for (const m of v.noPasan) filas.push(Object.assign({ tipo: 'contraste' }, b, { selector: '(texto)', texto: m.t, fondo: m.fondo, letra: m.texto, ratio: m.ratio, minimo: m.minimo, fs: m.fs, toma: k })); }
  for (const p of px) { const b = pixItems[p.toma]; if (!b) continue; if (p.luminancia > 0.35) filas.push(Object.assign({ tipo: 'caja clara (píxeles)' }, b, p)); }
  // agrupar por hoja para las cuentas
  const hojasCon = new Set(filas.map(f => f.estado + '|' + f.hoja));
  const res = { corrida: ETQ, inicio: t0, fin: new Date().toISOString(), css: C.cssLista().map(x => path.basename(x)), confs: CONFS.map(c => c[0] + '-' + c[2]), estados: ESTADOS,
    rutas: R.length, abiertas: abiertas.size, noAbiertas, tomasContraste: tomas, tokensDeDiaQueSeFiltran: [...fugas],
    hallazgos: filas.length, hojasConHallazgos: hojasCon.size, porTipo: filas.reduce((a, f) => (a[f.tipo] = (a[f.tipo] || 0) + 1, a), {}),
    excepciones: excepciones.length, oscurasEnPestanas: oscuras.length, errores: [...new Set(errores)] };
  fs.writeFileSync(path.join(C.O, 'datos', `barrido${ETQ === 'base' ? '' : '-' + ETQ}.json`), JSON.stringify({ resumen: res, hallazgos: filas, excepciones, oscurasEnPestanas: oscuras }, null, 1));
  console.log('\n' + JSON.stringify(res, null, 1));
  const unicos = [...new Set(filas.map(f => `${f.tipo} | ${f.hoja} | ${f.selector} | ${(f.texto || '').slice(0, 40)} | ${f.fondo || f.color}`))]; console.log(unicos.length + ' hallazgos distintos (sin ancho ni tema):\n' + unicos.join('\n'));
  process.exitCode = filas.length ? 1 : 0;
})();
