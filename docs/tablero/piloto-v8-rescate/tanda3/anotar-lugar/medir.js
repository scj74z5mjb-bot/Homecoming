// «Dónde vive Anotar» · PRUEBA. Sale con 1 si algo falla.
// 9 anchos × día y noche × español e inglés × estados normal · largo · sin-gastos · vacio; en cada caso las cuatro pestañas y, en español, la hoja.
// Por versión (solo-hoy = referencia; barra; barra-sin-repetidos):
//  1. Nada fuera de pantalla, cortado ni encimado (revisar5.js en #view y en la hoja) y, en la barra: cada botón dentro de la pantalla, ningún rótulo cortado ni en dos renglones.
//  2. Toques ≥ 44 × 44 (#view, barra y hoja).
//  3. Contraste (contraste8.py, peor píxel): rótulos de la barra ≥ 4,5:1; el círculo contra la barra y el dibujo contra el círculo ≥ 3:1 (graficos);
//     filas de la hoja ≥ 4,5:1. Pestaña Hoy, los 9 anchos, día y noche, español e inglés, estado normal (la barra no cambia con el estado).
//  4. «No se pierde nada» (textos-lib.js) contra la versión 1 en el mismo caso y pestaña: la diferencia tiene que ser EXACTAMENTE permitido.json (con cuentas).
//     En la hoja: barra = solo-hoy (las mismas filas, los mismos textos) y cada texto de la hoja ya existe (diccionario, nombre de deuda, «›» o los nuevos).
//  5. «Todo con su espacio» (../../espacio-lib.js, 8 px): la barra (todas las versiones) y la hoja (arriba y deslizada hasta abajo) sin pares;
//     #view de Hoy, Tu plata y Progreso: ningún par NUEVO contra la versión 1 (los que ya trae la base se cuentan aparte, en datos/medir.json).
//  6. Filas de la hoja = botones que existen (estado de la app contra la pantalla), y 0 errores de consola.
// Uso: HC_PUERTO=8130 bash ./con-servidor-p.sh node tanda3/anotar-lugar/medir.js
//      FALLA=1 → falla.css + falla.js en «barra» (ver fallar; salida en datos/medir-falla.*) · SOLO=390 · TEMA=light · LANG=es · EST=normal · VER=barra
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'); const { execFileSync } = require('child_process');
const C = require('./comun'); const revisar = require(path.join(C.D, 'revisar5.js')); const { pegados } = require(path.join(C.D, 'espacio-lib'));
const FALLA = !!process.env.FALLA; const SOLO = process.env.SOLO, TEMA = process.env.TEMA, LANG = process.env.LANG_HC || process.env.LANG1, EST = process.env.EST, VER = process.env.VER;
const LANGS = (process.env.IDIOMAS || 'es,en').split(','); const TMP = path.join(process.env.HC_SCRATCH, 'anotar-lugar-tmp', FALLA ? 'falla' : 'contraste' + (process.env.TAG ? '-' + process.env.TAG : '')); fs.rmSync(TMP, { recursive: true, force: true }); fs.mkdirSync(TMP, { recursive: true });
const PERM = JSON.parse(fs.readFileSync(path.join(__dirname, 'permitido.json'), 'utf8')).zonas;
const NUEVOS = { es: { acceso: 'Anotar', titulo: '¿Qué querés anotar?' }, en: { acceso: 'Log', titulo: 'What do you want to log?' } };
const ESTS = EST ? EST.split(',') : C.ESTADOS, VERS = VER ? ['solo-hoy', VER] : C.VERSIONES;
const ANCHOS = C.ANCHOS.filter(([w]) => !SOLO || SOLO.split(',').includes(String(w))), TEMAS = TEMA ? [TEMA] : ['light', 'dark'];
const bolsa = L => { const m = new Map(); for (const x of L || []) m.set(x, (m.get(x) || 0) + 1); return m; };
// diferencia real B − A contra la lista exacta de la zona
function exacto(A, B, zona, v, dic) {
  const a = bolsa(A), b = bolsa(B), dif = new Map(); for (const k of new Set([...a.keys(), ...b.keys()])) { const d = (b.get(k) || 0) - (a.get(k) || 0); if (d) dif.set(k, d); }
  const mal = [];
  for (const p of (PERM[zona] || []).filter(p => p.en.includes(v))) {
    const txt = p.literal || (p.nuevo ? dic.nuevo[p.nuevo] : dic.t[p.clave]) + (p.sufijo || ''); const r = p.tipo === 'txt' ? 'txt: ' + txt : ('toca: ' + p.accion + ' | ' + txt).toLowerCase();
    const conSi = !p.si || [...a.keys()].some(x => x.startsWith('toca: ' + p.si + ' |')); const esp = !conSi ? 0 : p.d < 0 ? -Math.min(-p.d, a.get(r) || 0) : p.d; const d = dif.get(r) || 0;
    if (d !== esp) mal.push(`«${r}» se esperaba ${esp > 0 ? '+' : ''}${esp} y dio ${d > 0 ? '+' : ''}${d}`); dif.delete(r); }
  for (const [k, d] of dif) mal.push(`«${k}» ${d > 0 ? 'sobra' : 'falta'} ${Math.abs(d)} (no está en la lista)`);
  return mal; }
const toques44 = sel => [...document.querySelectorAll(sel)].flatMap(R => [...R.querySelectorAll('button, a[href], [role=button], [data-action]')]).filter(el => { const r = el.getBoundingClientRect(), s = getComputedStyle(el); return r.width > 0 && r.height > 0 && s.display !== 'none' && s.visibility !== 'hidden' && !el.parentElement.closest('button') && !el.closest('.lg-oculto'); })
  .map(el => { const r = el.getBoundingClientRect(); return { t: (el.getAttribute('data-action') || el.tagName) + ' «' + (el.innerText || '').replace(/\s+/g, ' ').trim().slice(0, 30) + '»', w: Math.round(r.width * 10) / 10, h: Math.round(r.height * 10) / 10 }; }).filter(x => x.w < 44 || x.h < 44);
// la barra: cada botón dentro de la pantalla; rótulo en un renglón y sin cortar
const barraRev = () => { const n = document.querySelector('nav.tabs'); if (!n || getComputedStyle(n).display === 'none' || getComputedStyle(n).visibility === 'hidden') return { visible: false, mal: [] };
  const mal = [], W = innerWidth, H = innerHeight; const out = { visible: true, alto: Math.round(n.getBoundingClientRect().height), botones: [] };
  for (const b of n.querySelectorAll('#nav>*')) { const r = b.getBoundingClientRect(); const tn = [...b.querySelectorAll('*')].concat([b]).flatMap(x => [...x.childNodes]).filter(x => x.nodeType === 3 && x.textContent.trim() && !x.parentElement.closest('svg'));
    const nom = b.innerText.replace(/\s+/g, ' ').trim(); out.botones.push({ t: nom, x: Math.round(r.left), w: Math.round(r.width * 10) / 10, h: Math.round(r.height) });
    if (r.left < -0.5 || r.right > W + 0.5 || r.bottom > H + 0.5 || r.top < 0) mal.push(`fuera: «${nom}» ${Math.round(r.left)}→${Math.round(r.right)} / ${Math.round(r.top)}→${Math.round(r.bottom)}`);
    for (const x of tn) { const rg = document.createRange(); rg.selectNodeContents(x); const rs = [...rg.getClientRects()].filter(q => q.width > 1); const lineas = new Set(rs.map(q => Math.round(q.top))).size;
      if (lineas > 1) mal.push(`en ${lineas} renglones: «${x.textContent.trim()}»`); const p = x.parentElement;
      if (p.scrollWidth > p.clientWidth + 1 && getComputedStyle(p).overflowX !== 'visible') mal.push(`cortado: «${x.textContent.trim()}» ${p.scrollWidth}>${p.clientWidth}`);
      const u = rg.getBoundingClientRect(); if (u.left < r.left - 0.5 || u.right > r.right + 0.5) mal.push(`el rótulo se sale de su botón: «${x.textContent.trim()}» ${Math.round(u.left)}→${Math.round(u.right)} en ${Math.round(r.left)}→${Math.round(r.right)}`); } }
  out.mal = mal; return out; };
const items = sel => { const S = document.querySelector(sel); const out = []; if (!S) return out; const col = s => (s.match(/[\d.]+/g) || []).map(Number);
  const vis = el => { const r = el.getBoundingClientRect(), s = getComputedStyle(el); return r.width > 0 && r.height > 0 && s.display !== 'none' && s.visibility !== 'hidden' && s.opacity !== '0' && !el.closest('[aria-hidden=true]:not(.chev):not(.an-chev)'); };
  for (const el of S.querySelectorAll('*')) { if (!vis(el)) continue; const s = getComputedStyle(el); const tn = [...el.childNodes].filter(n => n.nodeType === 3 && n.textContent.trim()); if (!tn.length) continue; const m = col(s.color); if (m.length < 3) continue;
    tn.forEach(n => { const rg = document.createRange(); rg.selectNodeContents(n); [...rg.getClientRects()].filter(r => r.width > 2 && r.height > 2 && r.bottom > 0 && r.top < innerHeight).forEach(r => out.push({ t: n.textContent.trim().slice(0, 40), c: m.slice(0, 3), a: m[3] === undefined ? 1 : m[3], fs: parseFloat(s.fontSize), fw: +s.fontWeight, x: r.left, y: r.top, w: r.width, h: r.height })); }); }
  return out; };
// puntos para contraste8.py (graficos): el círculo contra la barra (a los lados y arriba) y el dibujo contra el círculo
const puntos = aro => { const c = document.querySelector('nav .lg-circ'); if (!c) return []; const r = c.getBoundingClientRect(), s = c.querySelector('svg').getBoundingClientRect(); const cx = r.left + r.width / 2, cy = r.top + r.height / 2, R = r.width / 2;
  const k = s.width / 24, P = (x, y) => [s.left + x * k, s.top + y * k];
  const e = aro ? -0.75 : 2.5; // con aro se mide el aro (1,5 px por fuera del círculo)
  return [{ que: 'circulo', pts: [{ trazo: [cx - R + e, cy], afuera: [cx - R - 4, cy], hueco: [cx + R + 4, cy] }, { trazo: [cx + R - e, cy], afuera: [cx + R + 4, cy], hueco: [cx - R - 4, cy] }, { trazo: [cx, cy - R + e], afuera: [cx, cy - R - 3], hueco: [cx, cy - R - 3] }] },
    { que: 'dibujo', pts: [[12, 3.5], [12, 20.5], [3.5, 12], [20.5, 12], [12, 12], [10, 12], [12, 10]].map(([x, y]) => ({ trazo: P(x, y), afuera: P(12, -4), hueco: P(-4, 12) })) }]; };
async function contraste(pg, k, sel, grafico) {
  const it = await pg.evaluate(items, sel);
  if (grafico) { const g = await pg.evaluate(puntos, false); await pg.screenshot({ path: path.join(TMP, `g-${k}.png`) }); fs.writeFileSync(path.join(TMP, `g-${k}.png.json`), JSON.stringify({ w: pg.viewportSize().width, graficos: g }));
    if (grafico === 'aro') { await pg.evaluate(() => document.documentElement.dataset.lugarAro = 'si'); await pg.waitForTimeout(150); const ga = await pg.evaluate(puntos, true); await pg.screenshot({ path: path.join(TMP, `g-${k}-aro.png`) }); fs.writeFileSync(path.join(TMP, `g-${k}-aro.png.json`), JSON.stringify({ w: pg.viewportSize().width, graficos: ga })); await pg.evaluate(() => delete document.documentElement.dataset.lugarAro); } }
  const st = await pg.addStyleTag({ content: '*,*::first-line{color:transparent!important;-webkit-text-fill-color:transparent!important;text-shadow:none!important}' }); await pg.waitForTimeout(120);
  await pg.screenshot({ path: path.join(TMP, `c-${k}.png`) }); fs.writeFileSync(path.join(TMP, `c-${k}.png.json`), JSON.stringify({ w: pg.viewportSize().width, items: it })); await st.evaluate(n => n.remove()); }
const parKey = p => `${p.a} | ${p.b} | ${p.eje} | ${p.clase}`;
(async () => {
  const br = await chromium.launch(); const fallas = [], R = {}, base = {}; let casos = 0, casosOk = 0; const nuevosPares = {}, viejosPares = {}, viejosToques = {}; const dicSet = {};
  for (const st of ESTS) for (const v of VERS) {
    const o = FALLA && v !== 'solo-hoy' ? { falla: 'falla.css', fallaJs: fs.readFileSync(path.join(__dirname, 'falla.js'), 'utf8') } : {};
    const [ctx, pg] = await C.abrir(br, 390, 844, 'light', v, st, o);
    // 6. filas de la hoja = botones que existen (una vez por estado, en español)
    if (v !== 'solo-hoy') { const filas = await pg.evaluate(() => window.__anotarFilas()); const hay = {};
      for (const f of filas) { await C.pestana(pg, f.tab); hay[f.k] = await pg.evaluate(s => !!document.querySelector(s), f.sel); if (hay[f.k] !== f.aplica) fallas.push(`${v}-${st}: la fila «${f.rotulo}» ${f.aplica ? 'sale' : 'no sale'} y su botón ${hay[f.k] ? 'existe' : 'no existe'}`); }
      R[`${v}-${st}-filas`] = filas.map(f => `${f.k}:${f.aplica ? 'sale' : 'no'}/${hay[f.k] ? 'botón' : 'sin botón'}`); }
    for (const l of LANGS) { await C.idioma(pg, l);
      const dic = await pg.evaluate(([l, N]) => ({ t: Object.fromEntries(['pf_hand', 'sav_add', 'sav_use'].map(k => [k, t(k)])), nuevo: { acceso: N[l].acceso, 'acceso-v1': 'Anotar' }, todos: Object.values(I18N[l]).filter(s => typeof s === 'string'), deudas: S.debts.map(d => d.name) }), [l, NUEVOS]);
      for (const th of TEMAS) { await C.tema(pg, th);
        for (const [w, h] of ANCHOS) { await pg.setViewportSize({ width: w, height: h }); await pg.evaluate(() => render()); await pg.waitForTimeout(500);
          for (const tb of C.PESTANAS) { const k = `${st}-${l}-${th === 'light' ? 'dia' : 'noche'}-${w}-${C.PNOM[tb]}`; const x = {}; casos++; const f0 = fallas.length;
            await C.pestana(pg, tb);
            x.view = await C.T.visibles(pg, '#view'); x.nav = await C.T.visibles(pg, 'nav.tabs') || [];
            x.rev = await pg.evaluate(revisar); x.barra = await pg.evaluate(barraRev); x.t44 = await pg.evaluate(toques44, '#view, nav.tabs');
            x.espNav = (await pg.evaluate(pegados, { raiz: 'nav.tabs', min: 8 })).pares;
            if (tb !== 'debts') x.espView = (await pg.evaluate(pegados, { raiz: '#view', min: 8 })).pares;
            if (st === 'normal' && tb === 'today' && v !== 'barra-sin-repetidos') await contraste(pg, `${v}-${k}`, 'nav.tabs', v === 'barra' ? (th === 'light' ? 'aro' : true) : false);
            if (v !== 'solo-hoy') {
              const q = x.rev, n = q.fuera.length + q.cortado.length + q.encima.length; if (n) fallas.push(`${v}-${k}: fuera/cortado/encimado ${JSON.stringify({ fuera: q.fuera, cortado: q.cortado, encima: q.encima })}`);
              if (!x.barra.visible) fallas.push(`${v}-${k}: la barra no se ve`); if (x.barra.mal.length) fallas.push(`${v}-${k}: barra ${JSON.stringify(x.barra.mal)}`);
              const t44v = new Set(((base[k] || {}).t44 || []).map(z => z.t)); const t44n = x.t44.filter(z => !t44v.has(z.t)); x.t44.filter(z => t44v.has(z.t)).forEach(z => { viejosToques[z.t] = (viejosToques[z.t] || 0) + 1; }); if (t44n.length) fallas.push(`${v}-${k}: toque menor de 44 × 44 ${JSON.stringify(t44n)}`);
              if (x.espNav.length) fallas.push(`${v}-${k}: espacio en la barra ${JSON.stringify(x.espNav.map(p => `${p.a} | ${p.b} ${p.px} px ${p.clase}`))}`);
              const b = base[k]; if (!b) fallas.push(`${v}-${k}: no hay referencia de la versión 1`); else {
                for (const [zona, A, B] of [['nav', b.nav, x.nav], [tb, b.view, x.view]]) { const mal = exacto(A, B, zona, v, dic); if (mal.length) fallas.push(`${v}-${k}: no se pierde nada (${zona}) ${JSON.stringify(mal)}`); }
                if (x.espView) { const viejos = new Set(b.espView.map(parKey)); for (const p of x.espView) { const kk = parKey(p); if (viejos.has(kk)) { viejosPares[kk] = (viejosPares[kk] || 0) + 1; continue; } nuevosPares[`${v} · ${C.PNOM[tb]} · ${kk}`] = (nuevosPares[`${v} · ${C.PNOM[tb]} · ${kk}`] || []).concat(k).slice(0, 4); fallas.push(`${v}-${k}: espacio NUEVO en la pantalla «${p.a}» | «${p.b}» ${p.px} px ${p.clase}`); } } }
            } else base[k] = { nav: x.nav, view: x.view, espView: x.espView || [], t44: x.t44 };
            // la hoja (español, desde Hoy)
            if (l === 'es' && tb === 'today') {
              const hayAcc = await pg.locator(C.ACCESO(v)).count();
              if (hayAcc) { await C.abrirHoja(pg, v);
                x.hoja = await C.T.visibles(pg, '#sheet.open') || []; x.hrev = await pg.evaluate(revisar); x.ht44 = await pg.evaluate(toques44, '#sheet.open');
                x.titulo = await pg.evaluate(() => { const e = document.querySelector('#sheet.open #sheetBody>h3'); return e ? e.textContent.trim() : null; });
                x.ajenos = await pg.evaluate(([todos, deudas, n]) => { const ok = new Set(todos); deudas.forEach(d => ok.add(d)); ok.add(n.titulo); ok.add('›');
                  return [...document.querySelectorAll('#sheet.open #sheetBody .an-t, #sheet.open #sheetBody .an-s, #sheet.open #sheetBody .an-chev, #sheet.open #sheetBody>h3')].map(e => e.textContent.trim()).filter(s => !ok.has(s)); }, [dic.todos, dic.deudas, NUEVOS.es]);
                x.espHoja = (await pg.evaluate(pegados, { raiz: '#sheet.open', min: 8 })).pares;
                await pg.evaluate(() => { const s = document.querySelector('#sheet.open .sheet-in') || document.querySelector('#sheet.open'); [s, ...s.querySelectorAll('*')].forEach(e => { if (e.scrollHeight > e.clientHeight + 2) e.scrollTop = e.scrollHeight; }); }); await pg.waitForTimeout(300);
                x.espHoja = x.espHoja.concat((await pg.evaluate(pegados, { raiz: '#sheet.open', min: 8 })).pares);
                if (st === 'normal' && v === 'barra') { await pg.evaluate(() => { const s = document.querySelector('#sheet.open'); [s, ...s.querySelectorAll('*')].forEach(e => { e.scrollTop = 0; }); }); await pg.waitForTimeout(200); await contraste(pg, `hoja-${k}`, '#sheet.open', false); }
                await pg.evaluate(() => { let n = 0; while (sheetOpen() && n++ < 4) closeSheet(true); }); await pg.waitForTimeout(500);
                if (v === 'solo-hoy') base[k].hoja = x.hoja; else {
                  if (x.titulo !== NUEVOS.es.titulo) fallas.push(`${v}-${k}: la hoja no abrió («${x.titulo}»)`);
                  if (x.ajenos.length) fallas.push(`${v}-${k}: texto en la hoja que no existe en la app ${JSON.stringify(x.ajenos)}`);
                  const q = x.hrev, n = q.fuera.length + q.cortado.length + q.encima.length; if (n) fallas.push(`${v}-${k} hoja: fuera/cortado/encimado ${JSON.stringify({ fuera: q.fuera, cortado: q.cortado, encima: q.encima })}`);
                  if (x.ht44.length) fallas.push(`${v}-${k} hoja: toque menor de 44 × 44 ${JSON.stringify(x.ht44)}`);
                  if (x.espHoja.length) fallas.push(`${v}-${k} hoja: espacio ${JSON.stringify([...new Set(x.espHoja.map(p => `${p.a} | ${p.b} ${p.px} px ${p.clase}`))])}`);
                  if (base[k] && base[k].hoja) { const mal = exacto(base[k].hoja, x.hoja, 'hoja', v, dic); if (mal.length) fallas.push(`${v}-${k} hoja: no es la misma que en la versión 1 ${JSON.stringify(mal)}`); }
                } } else if (v !== 'solo-hoy') fallas.push(`${v}-${k}: no está el botón «Anotar»`); }
            if (v !== 'solo-hoy' && fallas.length === f0) casosOk++; if (v === 'solo-hoy') casos--;
            R[`${v}-${k}`] = { barra: x.barra, rev: x.rev, t44: x.t44, espNav: x.espNav, espHoja: x.espHoja, ajenos: x.ajenos };
          } } } }
    if (pg._err.length) fallas.push(`${v}-${st}: errores de consola ${JSON.stringify(pg._err)}`);
    console.log(`${v} · ${st}: listo · fallas hasta ahora ${fallas.length}`); await ctx.close(); }
  await br.close();
  const salida = execFileSync('python3', [path.join(C.D, 'contraste8.py'), TMP], { encoding: 'utf8' }); fs.writeFileSync(path.join(TMP, 'contraste8.txt'), salida);
  const cj = JSON.parse(fs.readFileSync(path.join(TMP, 'contraste8.json'), 'utf8')); let cN = 0, cOk = 0, gN = 0, gOk = 0; const peor = {}, aro = { n: 0, ok: 0, peor: null };
  for (const [k, v] of Object.entries(cj.texto)) { if (!v.peor) continue; const z = k.startsWith('hoja') ? 'hoja' : k.split('-normal')[0]; if (!peor[z] || v.peor.ratio / v.peor.minimo < peor[z].ratio / peor[z].minimo) peor[z] = { ...v.peor, caso: k };
    if (!k.startsWith('solo-hoy')) { cN++; if (v.noPasan.length) fallas.push(`${k}: contraste ${v.noPasan.map(m => `«${m.t}» ${m.ratio}:1 (mín ${m.minimo})`).join('; ')}`); else cOk++; } }
  const peorG = {};
  for (const [k, g] of Object.entries(cj.graficos)) for (const x of g) { if (x.ratio == null) continue; const esAro = k.endsWith('-aro'); const z = x.que + (esAro ? ' con aro' : '') + (k.includes('-dia-') ? ' de día' : ' de noche');
    if (!peorG[z] || x.ratio < peorG[z].ratio) peorG[z] = { ...x, caso: k };
    if (esAro) { aro.n++; if (x.pasa) aro.ok++; continue; } gN++; if (x.pasa) gOk++; else fallas.push(`${k}: ${x.que} ${x.ratio}:1 (mín 3) ${x.color} sobre ${x.fondo}`); }
  const res = { fallas, casos: `${casosOk} de ${casos}`, contrasteTexto: `${cOk} de ${cN}`, contrasteGraficos: `${gOk} de ${gN}`, conAro: `${aro.ok} de ${aro.n}`, peorTexto: peor, peorGrafico: peorG, paresQueYaTraeLaBase: viejosPares, toquesChicosQueYaTraeLaBase: viejosToques, paresNuevos: nuevosPares, res: R };
  fs.writeFileSync(path.join(__dirname, 'datos', FALLA ? 'medir-falla.json' : `medir${process.env.TAG ? '-' + process.env.TAG : ''}.json`), JSON.stringify(res, null, 1));
  console.log(`\nCasos (versión × estado × idioma × tema × ancho × pestaña) sin falla: ${casosOk} de ${casos}`);
  console.log(`Contraste de texto (barra y hoja): ${cOk} de ${cN} · círculo y dibujo ≥ 3:1: ${gOk} de ${gN} · (propuesta «con aro», solo de día: ${aro.ok} de ${aro.n})`);
  console.log('Peor texto:', JSON.stringify(peor)); console.log('Peor gráfico:', JSON.stringify(peorG));
  console.log(`Pares a menos de 8 px que ya trae la base (iguales en la versión 1): ${Object.keys(viejosPares).length} distintos · toques chicos que ya trae la base: ${JSON.stringify(viejosToques)}`);
  if (fallas.length) { const tipos = {}; for (const f of fallas) { const t = (f.match(/: (fuera\/cortado\/encimado|barra|toque menor|espacio NUEVO|espacio en la barra|espacio|no se pierde nada|contraste|circulo|dibujo|texto en la hoja|la hoja no|errores|la fila|no está)/) || [, 'otro'])[1]; tipos[t] = (tipos[t] || 0) + 1; }
    console.log(`\nFALLA: ${fallas.length} · por tipo ${JSON.stringify(tipos)}\n` + fallas.slice(0, 60).join('\n')); process.exit(1); }
  console.log('\nPASA');
})();
