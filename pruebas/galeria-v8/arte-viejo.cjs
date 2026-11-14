// Galería de estados de la v8 · dónde sale todavía arte viejo (el de const WEBP de la v7) en vez del juego nuevo de Weave (v8/arte/juego).
// Abre cada estado × vista del catálogo (de día), mira cada imagen visible de lo abierto y la reconoce por su contenido:
//   «viejo» = una imagen de WEBP (se nombra por su clave: mug, cards, stk_plan…), «nuevo» = una de window.__V8_FLOTA_ARTE.
// No toca la app. No imprime la línea const WEBP=: las claves se leen en la página.
// Uso (desde pruebas/galeria-v8/):  APP=/ruta/app/index.html NODE_PATH=$(npm root -g) node arte-viejo.cjs   (SALIDA=carpeta · TRABAJOS=4 · ESTADOS=base,pro)
// Escribe SALIDA/arte-viejo.json (cada lugar con estado, vista, clave, tamaño y foto) y SALIDA/arte-viejo/<n>.png (la pantalla con la imagen en el medio).
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const C = require('./comun.cjs'); const { ESTADOS, VISTAS, VISTAS_DE_DATOS, VISTAS_BIENVENIDA } = require('./catalogo.cjs');
const SALIDA = path.resolve(process.env.SALIDA || path.join(__dirname, 'salida'));
const TRABAJOS = +(process.env.TRABAJOS || 4); const EST = (process.env.ESTADOS || '').split(',').filter(Boolean);
const VID = Object.fromEntries(VISTAS.map(v => [v.id, v]));
const datosDe = id => JSON.parse(fs.readFileSync(path.join(__dirname, 'datos', id + '.json'), 'utf8'));
const vistasDe = e => e.vistas === 'datos' ? VISTAS_DE_DATOS : e.vistas === 'bienvenida' ? VISTAS_BIENVENIDA : e.vistas;

// las imágenes visibles de lo abierto: <img>, <image> de SVG y fondos con url(data:…)
const IMAGENES = () => {
  const mapa = new Map(); try { for (const [k, v] of Object.entries(WEBP)) { if (typeof v === 'string') mapa.set(v, k); else if (v) for (const t of ['day', 'night']) if (typeof v[t] === 'string') mapa.set(v[t], k); } } catch (e) {}
  const nuevos = Object.entries(window.__V8_FLOTA_ARTE || {});
  const sh = document.querySelector('#sheet.open'), conf = document.querySelector('#confirm.open');
  const raiz = conf || sh || document.body;
  const fuera = e => !conf && !sh && e.closest('#sheet,#confirm');
  const out = []; let i = 0;
  for (const e of raiz.querySelectorAll('*')) {
    if (fuera(e) || !e.checkVisibility({ opacityProperty: true, visibilityProperty: true })) continue;
    let src = '';
    if (e.tagName === 'IMG') src = e.currentSrc || e.src;
    else if (e.tagName.toLowerCase() === 'image') src = e.getAttribute('href') || e.getAttribute('xlink:href') || '';
    else { const b = getComputedStyle(e).backgroundImage; const m = b && b.match(/url\("?([^")]+)"?\)/); if (m) src = m[1]; }
    if (!src || src.startsWith('data:image/svg')) continue;
    const r = e.getBoundingClientRect(); if (r.width < 6 || r.height < 6) continue;
    let clave = mapa.get(src), tipo = 'viejo';
    if (!clave) { const n = nuevos.find(([k, b64]) => src.includes(b64.slice(0, 200))); if (n) { clave = n[0]; tipo = 'nuevo'; } }
    if (!clave && !src.startsWith('data:')) { const f = src.split('/').slice(-2).join('/'); clave = f; tipo = /(^|\/)stk\//.test(f) ? 'viejo' : /juego\//.test(src) ? 'nuevo' : 'otro'; }
    if (!clave) { clave = '(sin nombre: ' + src.slice(0, 30) + '…)'; tipo = 'otro'; }
    e.setAttribute('data-gal-arte', String(i));
    out.push({ i: i++, clave, tipo, w: Math.round(r.width), h: Math.round(r.height), dentro: e.closest('#sheet') ? 'hoja' : e.closest('#confirm') ? 'confirmacion' : e.closest('#toast') ? 'aviso' : 'pantalla' });
  }
  return out;
};

async function abrirVista(pg, v) { // como en galeria.cjs
  if (v.en) await C.reiniciar(pg, v.en);
  if (v.aplica) { const a = await pg.evaluate(c => { try { return !!(0, eval)(c); } catch (e) { return false; } }, v.aplica); if (a !== true) return false; }
  if (v.js) { const r = await pg.evaluate(c => { try { (0, eval)(c); return true; } catch (e) { return false; } }, v.js); if (r !== true) return false; }
  if (v.pasos) { const r = await v.pasos(pg); if (r !== true) return false; }
  await pg.waitForTimeout(C.ESPERA); return true;
}

(async () => {
  const br = await chromium.launch(process.env.CHROME ? { executablePath: process.env.CHROME } : {});
  const dirF = path.join(SALIDA, 'arte-viejo'); fs.rmSync(dirF, { recursive: true, force: true }); fs.mkdirSync(dirF, { recursive: true });
  const hallados = [], vistos = new Set(); let nFoto = 0, nVistas = 0;
  const cola = ESTADOS.filter(e => !EST.length || EST.includes(e.id)).map(e => async () => {
    const d = datosDe(e.id); let pg = null;
    for (const id of vistasDe(e)) {
      const v = VID[id]; if (!v || v.centinela) continue;
      try {
        if (v.recargar || !pg) { if (pg) await pg.context().close(); pg = await C.abrir(br, { datos: d.S || null, crudo: d.crudo, tema: 'light', avisos: !!e.avisos }); if (d.S) await pg.evaluate(() => { window.__SNAP = JSON.stringify(S); }); }
        if (!(await abrirVista(pg, v))) { if (v.recargar) { await pg.context().close(); pg = null; } continue; }
        nVistas++;
        const imgs = await pg.evaluate(IMAGENES);
        for (const im of imgs) {
          const k = `${v.id}|${im.clave}`; const fila = { estado: e.id, vista: v.id, nombre: v.nombre, grupo: v.grupo, ...im };
          if (!vistos.has(k) && im.tipo !== 'nuevo') { // una foto por vista × imagen (la primera vez que sale)
            vistos.add(k); const n = ++nFoto;
            const caja = await pg.evaluate(i => { const x = document.querySelector(`[data-gal-arte="${i}"]`); x.scrollIntoView({ block: 'center' }); const r = x.getBoundingClientRect(); return { x: r.x, y: r.y, w: r.width, h: r.height }; }, im.i);
            await pg.waitForTimeout(200); const f = path.join(dirF, String(n).padStart(3, '0') + '.png');
            await pg.screenshot({ path: f, animations: 'disabled', caret: 'hide' }); fila.foto = path.relative(SALIDA, f); fila.caja = caja;
          }
          hallados.push(fila);
        }
        if (v.recargar) { await pg.context().close(); pg = null; }
      } catch (err) { hallados.push({ estado: e.id, vista: v.id, error: String(err.message || err).split('\n')[0].slice(0, 160) }); try { await pg.context().close(); } catch (x) {} pg = null; }
    }
    if (pg) await pg.context().close(); process.stdout.write(e.id + ' ');
  });
  await Promise.all(Array.from({ length: Math.min(TRABAJOS, cola.length) }, async () => { while (cola.length) await cola.shift()(); }));
  await br.close();
  fs.writeFileSync(path.join(SALIDA, 'arte-viejo.json'), JSON.stringify({ app: C.APP, huella: C.huellaApp(), hecho: new Date().toISOString(), tema: 'light', vistas: nVistas, hallados }, null, 1));
  const viejos = hallados.filter(h => h.tipo === 'viejo');
  console.log(`\n${nVistas} vistas abiertas · ${viejos.length} imágenes viejas en ${new Set(viejos.map(h => h.vista)).size} vistas · ${new Set(viejos.map(h => h.clave)).size} claves · ${nFoto} fotos`);
  for (const h of hallados.filter(h => h.error)) console.log('ERROR', h.estado, h.vista, h.error);
})().catch(e => { console.error(e); process.exit(1); });
