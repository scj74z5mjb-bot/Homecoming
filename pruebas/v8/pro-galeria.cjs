// Voto de Wil, 25 nov 04:44:40Z, sobre borrar el código que quedó del PRO (parte B de la tanda 6 de Kimi): «Después de la beta, siempre y cuando
// no aparezca en el app». Esta prueba mide esa condición: en ningún estado de la galería (pruebas/galeria-v8, los 19 estados) y en ninguna de sus
// vistas (cada hoja, pantalla, pestaña, paso y confirmación del catálogo), ni en lo que abre cada toque de las cuatro pestañas (el barrido de la
// galería), se ve un resto del PRO. La escribió quien construye; solo lee la galería, no escribe en ella.
// Qué cuenta como resto (texto que se ve: con caja de más de 1 px y sin display:none, visibility:hidden u opacidad 0 en él ni en sus padres):
//   · la palabra «PRO», «US$» o «beta» (como v8/sinpro.cjs, que mide solo las pestañas y las hojas «Lo básico»);
//   · el título de la hoja del PRO pp_all_t («Homecoming PRO») y las cuatro viñetas de «Lo que viene» pp_v_* (6v8.45 punto 5: se quedan solo en la
//     hoja del PRO, que ya no se abre), en el idioma de la app;
//   · un texto que sea entero pp_now_t («Ya está») o pp_next_t («Lo que viene»), los dos rótulos de esa hoja;
//   · excepción (6v8.48): «Lo que viene» y sus viñetas al pie de Ajustes (.viene48), donde las puso Diseño; ahí solo pasan pp_next_t y las tres viñetas pp_v_resp, pp_v_tel y pp_v_par, enteras (6v8.48 punto 3; MUTANTE=4 y 5);
//   · una puerta a la hoja del PRO que se vea ([data-action="pf-pro"]): es la única entrada a shPro() (el switch de la app); la capa 69 la quita.
// La vista «pro» del catálogo abre shPro() con código, no con un toque: no se mide como pantalla (se ve el PRO, porque su código se queda hasta
// después de la beta), pero sí que ninguna puerta suya se vea en ningún estado, vista ni toque.
// Sale con 1 si encuentra uno, si una vista del catálogo falla al abrir o si hay errores de consola.
// Uso (desde pruebas/): NODE_PATH=$(npm root -g) CHROME=… node v8/pro-galeria.cjs · ESTADOS=base,ingles · TRABAJOS=4 · BARRIDO=0 · APP=otro index.html
//   MUTANTE=1 pone «PRO» en el título de «Anotar un pago extra», MUTANTE=2 la viñeta pp_v_tel en su subtítulo y MUTANTE=3 deja la puerta pf-pro de
//   Tu plata: las tres tienen que fallar. MUTANTE=4 y 5 meten pp_v_ysi y pp_all_t en «Lo que viene» de Ajustes.
const path = require('path'), fs = require('fs'), os = require('os');
const MUT = process.env.MUTANTE ? +process.env.MUTANTE : 0;
const MUTANTES = {
  1: ['«PRO» en un título', 'sh_extra_h:"Anotar un pago extra"', 'sh_extra_h:"Anotar un pago extra PRO"'],
  2: ['una viñeta de «Lo que viene» en un subtítulo', "${t('sh_extra_sub')}", "${t('pp_v_tel')}"],
  4: ['«Lo que viene» de Ajustes con la viñeta pp_v_ysi (6v8.48 punto 3 la deja fuera)', "const CLAVES = ['pp_v_resp', 'pp_v_tel', 'pp_v_par'];", "const CLAVES = ['pp_v_resp', 'pp_v_tel', 'pp_v_par', 'pp_v_ysi'];"],
  5: ['«PRO» dentro de «Lo que viene» de Ajustes', "const CLAVES = ['pp_v_resp', 'pp_v_tel', 'pp_v_par'];", "const CLAVES = ['pp_v_resp', 'pp_v_tel', 'pp_v_par', 'pp_all_t'];"],
  3: ['la capa 69 deja la fila de Tu plata que abre la hoja del PRO', 'function sinFila() {\n    if (apagada()) return;', 'function sinFila() {\n    return;'],
};
if (MUT) {
  const M = MUTANTES[MUT]; if (!M) { console.error('MUTANTE ' + MUT + ' no existe'); process.exit(2); }
  const src = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html'), txt = fs.readFileSync(src, 'utf8'), n = txt.split(M[1]).length - 1;
  if (n !== 1) { console.error('MUTANTE ' + MUT + ': el texto aparece ' + n + ' veces'); process.exit(2); }
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'promut')); for (const f of fs.readdirSync(path.dirname(src))) if (f !== 'index.html') try { fs.symlinkSync(path.join(path.dirname(src), f), path.join(dir, f)); } catch (e) {}
  fs.writeFileSync(path.join(dir, 'index.html'), txt.replace(M[1], M[2])); process.env.APP = path.join(dir, 'index.html'); console.log('MUTANTE ' + MUT + ': ' + M[0]);
}
const { chromium } = require('playwright');
const G = path.join(__dirname, '..', 'galeria-v8');
const C = require(path.join(G, 'comun.cjs')); const { ESTADOS, VISTAS, VISTAS_DE_DATOS, VISTAS_BIENVENIDA } = require(path.join(G, 'catalogo.cjs'));
const lista = k => (process.env[k] || '').split(',').map(s => s.trim()).filter(Boolean);
const EST = lista('ESTADOS'), TRABAJOS = +(process.env.TRABAJOS || 4), BARRIDO = process.env.BARRIDO !== '0';
const VID = Object.fromEntries(VISTAS.map(v => [v.id, v]));
const datosDe = id => JSON.parse(fs.readFileSync(path.join(G, 'datos', id + '.json'), 'utf8'));
const SALTAR = { pro: 'la hoja del PRO: shPro() con código; ningún toque llega (sin puerta pf-pro a la vista, lo mide RESTOS)' };
const vistasDe = e => (e.vistas === 'datos' ? VISTAS_DE_DATOS : e.vistas === 'bienvenida' ? VISTAS_BIENVENIDA : e.vistas).filter(id => !SALTAR[id]);
let total = 0, fallas = 0; const malos = [], cuenta = { vistas: 0, noAplica: 0, toques: 0 };
const ok = (c, m) => { total++; if (!c) { fallas++; if (malos.length < 60) malos.push(m); } };

// lo que se ve y es un resto del PRO
const RESTOS = () => {
  const L = (typeof I18N !== 'undefined' && I18N[S.lang]) || {}, sub = ['pp_all_t', 'pp_v_par', 'pp_v_resp', 'pp_v_tel', 'pp_v_ysi'].map(k => L[k]).filter(Boolean),
    ent = ['pp_now_t', 'pp_next_t'].map(k => L[k]).filter(Boolean), out = [];
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); let n;
  while ((n = w.nextNode())) {
    const v = n.nodeValue.replace(/\s+/g, ' ').trim(); if (!v) continue;
    const hit = /\bPRO\b|US\$|\bbeta\b/i.test(v) || sub.some(x => v.includes(x)) || ent.includes(v); if (!hit) continue;
    const e = n.parentElement; if (!e || e.closest('script,style,template')) continue;
    // 6v8.48 (Parte A de Kimi, unida el 25 nov): «Lo que viene» y sus viñetas viven al pie de Ajustes (.viene48), fuera del PRO; ahí solo cuentan «PRO», «US$», «beta», pp_all_t y pp_now_t
    if (e.closest('.viene48') && !/\bPRO\b|US\$|\bbeta\b/i.test(v) && (v === L.pp_next_t || ['pp_v_resp', 'pp_v_tel', 'pp_v_par'].some(k => L[k] && v === L[k]))) continue; // 6v8.48 punto 3: tres viñetas, sin pp_v_ysi
    const r = e.getBoundingClientRect(); if (r.width < 1 || r.height < 1) continue;
    let p = e, vis = true; while (p) { const s = getComputedStyle(p); if (s.display === 'none' || s.visibility === 'hidden' || +s.opacity === 0) { vis = false; break; } p = p.parentElement; }
    if (vis) out.push(v.slice(0, 90));
  }
  for (const b of document.querySelectorAll('[data-action="pf-pro"]')) if (b.checkVisibility({ opacityProperty: true, visibilityProperty: true }) && b.getBoundingClientRect().height > 0) out.push('puerta pf-pro: ' + (b.innerText || '').replace(/\s+/g, ' ').trim().slice(0, 60));
  return out;
};

async function abrirEstado(br, e, d) {
  const pg = await C.abrir(br, { datos: d.S || null, crudo: d.crudo, tema: 'light', avisos: !!e.avisos });
  if (d.S) await pg.evaluate(() => { window.__SNAP = JSON.stringify(S); });
  if (e.id === 'error-no-guarda') await pg.evaluate(() => { Storage.prototype.setItem = function () { throw new DOMException('La galería llenó el almacenamiento', 'QuotaExceededError'); }; });
  return pg;
}
// como abrirVista de galeria.cjs: 'ok', 'no-aplica' o 'falla'
async function abrirVista(pg, v) {
  if (v.en) await C.reiniciar(pg, v.en);
  if (v.aplica) { const a = await pg.evaluate(c => { try { return !!(0, eval)(c); } catch (e) { return 'error: ' + e.message; } }, v.aplica); if (a !== true) return { estado: 'no-aplica' }; }
  if (v.js) { const r = await pg.evaluate(c => { try { (0, eval)(c); return true; } catch (e) { return String(e.message || e); } }, v.js); if (r !== true) return { estado: 'falla', razon: 'al abrir: ' + r }; }
  if (v.pasos) { const r = await v.pasos(pg); if (r && r.no) return { estado: 'no-aplica' }; if (r !== true) return { estado: 'falla', razon: String(r) }; }
  await pg.waitForTimeout(C.ESPERA);
  return { estado: 'ok' };
}
async function trabajo(br, e) {
  const d = datosDe(e.id); let pg = null;
  for (const id of vistasDe(e)) {
    const v = VID[id]; if (!v) { ok(false, `${e.id}: vista desconocida ${id}`); continue; }
    try {
      if (v.recargar || !pg) { if (pg) await pg.context().close(); pg = await abrirEstado(br, e, d); }
      pg._err.length = 0;
      const r = await abrirVista(pg, v);
      if (r.estado === 'no-aplica') { cuenta.noAplica++; continue; }
      ok(r.estado === 'ok', `${e.id} · ${id}: no se abrió (${r.razon})`); if (r.estado !== 'ok') continue;
      cuenta.vistas++;
      const h = await pg.evaluate(RESTOS); ok(h.length === 0, `${e.id} · ${id}: se ve ${JSON.stringify(h.slice(0, 3))}`);
      ok(pg._err.length === 0, `${e.id} · ${id}: errores de consola (${pg._err.slice(0, 2).join(' | ')})`);
    } catch (err) { ok(false, `${e.id} · ${id}: excepción ${String(err.message || err).split('\n')[0].slice(0, 160)}`); try { await pg.context().close(); } catch (x) {} pg = null; }
    if (v.recargar && pg) { await pg.context().close(); pg = null; }
  }
  if (pg) await pg.context().close();
}
// cada toque visible de cada pestaña, como el barrido de galeria.cjs, y qué se ve después
async function barrido(br, e) {
  const d = datosDe(e.id), pg = await abrirEstado(br, e, d), errores = [];
  pg.on('pageerror', x => errores.push(String(x.message || x).split('\n')[0].slice(0, 160))); // Revisión, K141: el barrido mira la consola
  const SEL = () => [...document.querySelectorAll('#view [data-action], header [data-action], .top [data-action]')].filter(x => !x.closest('nav,.tabs,#toast,#sheet,#confirm') && x.checkVisibility({ opacityProperty: true, visibilityProperty: true }));
  for (const tab of ['today', 'debts', 'savings', 'progress']) {
    await C.reiniciar(pg, tab);
    const h0 = await pg.evaluate(RESTOS); ok(h0.length === 0, `${e.id} · pestaña ${tab}: se ve ${JSON.stringify(h0.slice(0, 3))}`);
    // cada toque se busca por su acción, su texto y su orden entre los iguales; si no está después de reiniciar es falla (antes se saltaba callado o se tocaba por posición; Revisión, K141)
    const toques = await pg.evaluate(`(${SEL})().map((x, i, L) => { const tx = y => (y.innerText || y.getAttribute('aria-label') || '').replace(/\\s+/g, ' ').trim().slice(0, 60), texto = tx(x); return { accion: x.dataset.action, texto, k: L.slice(0, i).filter(y => y.dataset.action === x.dataset.action && tx(y) === texto).length }; })`);
    for (const tq of toques) {
      if (['tab', 'csv', 'backup', 'restore', 'lang', 'theme', 'theme-set', 'reset', 'demo-load', 'inst-android'].includes(tq.accion)) continue;
      try {
        await C.reiniciar(pg, tab);
        const fue = await pg.evaluate(`((tq) => { const L = (${SEL})(); const x = L.filter(y => y.dataset.action === tq.accion && (y.innerText || y.getAttribute('aria-label') || '').replace(/\\s+/g, ' ').trim().slice(0, 60) === tq.texto)[tq.k]; if (!x) return false; x.click(); return true; })(${JSON.stringify(tq)})`);
        if (!fue) { ok(false, `${e.id} · ${tab} › «${tq.texto}» (${tq.accion}): no está después de reiniciar`); continue; }
        await pg.waitForTimeout(C.ESPERA); cuenta.toques++;
        const h = await pg.evaluate(RESTOS); ok(h.length === 0, `${e.id} · ${tab} › «${tq.texto}» (${tq.accion}): se ve ${JSON.stringify(h.slice(0, 3))}`);
      } catch (err) { ok(false, `${e.id} · ${tab} › «${tq.texto}»: excepción ${String(err.message || err).split('\n')[0].slice(0, 160)}`); }
    }
    ok(errores.length === 0, `${e.id} · ${tab}: sin errores de consola en el barrido ${JSON.stringify(errores.slice(0, 2))}`); errores.length = 0;
  }
  await pg.context().close();
}

(async () => {
  const br = await chromium.launch(process.env.CHROME ? { executablePath: process.env.CHROME } : {});
  const estados = ESTADOS.filter(e => !EST.length || EST.includes(e.id));
  ok(EST.length || estados.length === 19, `la galería tiene ${estados.length} estados (19)`);
  const cola = [];
  for (const e of estados) cola.push(() => trabajo(br, e));
  // el barrido va en los estados con pestañas («datos»); los de la bienvenida no tienen pestañas y sus vistas las mide trabajo()
  if (BARRIDO) for (const e of estados) if (e.vistas === 'datos') cola.push(() => barrido(br, e));
  await Promise.all(Array.from({ length: Math.min(TRABAJOS, cola.length) }, async () => { while (cola.length) await cola.shift()(); }));
  await br.close();
  ok(cuenta.vistas > 0, 'se abrió alguna vista');
  for (const m of malos) console.log('FALLA ' + m);
  console.log(`${estados.length} estados · ${cuenta.vistas} vistas abiertas · ${cuenta.noAplica} no aplican · ${cuenta.toques} toques del barrido`);
  console.log(`${total - fallas} de ${total}` + (fallas ? ` · ${fallas} fallas` : ''));
  process.exit(fallas ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
