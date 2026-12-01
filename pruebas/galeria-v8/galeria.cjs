// Galería de estados de la v8 · saca las fotos (salvaguarda 4 de Wil: datos fijos por estado, fotos a 440 de día y de noche
// de todas las hojas y pantallas, antes de subir a beta-prueba; el revisor mira la galería entera).
// No toca la app: la abre como archivo con los datos de datos/<estado>.json y el reloj fijo (comun.cjs).
// Escribe en SALIDA (por defecto ./salida, no va a git):
//   fotos/<estado>/<tema>/<vista>-<parte>.png · resultado.json (cada estado × vista × tema: ok, no aplica con razón, o falla)
//   barrido.json: cada toque de cada pestaña, qué abre, y si eso tiene foto en la galería (comprobar.cjs falla si no)
// Después: python3 pagina.py arma la página para el teléfono, y node comprobar.cjs dice si la galería está completa.
// Uso (desde pruebas/galeria-v8/):  NODE_PATH=$(npm root -g) node galeria.cjs
//   ESTADOS=base,pro · VISTAS=month,total (o /regex/) · TEMAS=light · ESCALA=2 · TRABAJOS=4 · BARRIDO=0 (sin barrido) · SALIDA=carpeta · APP=otro index.html
//   JUNTAR=1: rehace solo lo pedido y lo junta con la corrida anterior de la misma app (si esa estaba completa, queda completa)
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const C = require('./comun.cjs'); const { ESTADOS, VISTAS, VISTAS_DE_DATOS, VISTAS_BIENVENIDA } = require('./catalogo.cjs');
const SALIDA = path.resolve(process.env.SALIDA || path.join(__dirname, 'salida'));
const lista = k => (process.env[k] || '').split(',').map(s => s.trim()).filter(Boolean);
const EST = lista('ESTADOS'), TEM = lista('TEMAS').length ? lista('TEMAS') : C.TEMAS, ESCALA = +(process.env.ESCALA || 1), TRABAJOS = +(process.env.TRABAJOS || 4);
const VF = process.env.VISTAS || '', BARRIDO = process.env.BARRIDO !== '0';
const filtroVista = id => !VF ? true : VF.startsWith('/') ? new RegExp(VF.slice(1, -1)).test(id) : VF.split(',').includes(id);
const VID = Object.fromEntries(VISTAS.map(v => [v.id, v]));
const datosDe = id => JSON.parse(fs.readFileSync(path.join(__dirname, 'datos', id + '.json'), 'utf8'));
const vistasDe = e => (e.vistas === 'datos' ? VISTAS_DE_DATOS : e.vistas === 'bienvenida' ? VISTAS_BIENVENIDA : e.vistas).filter(filtroVista);

async function abrirEstado(br, e, d, tema) {
  const pg = await C.abrir(br, { datos: d.S || null, crudo: d.crudo, tema, escala: ESCALA, avisos: !!e.avisos });
  if (d.S) await pg.evaluate(() => { window.__SNAP = JSON.stringify(S); });
  if (e.id === 'error-no-guarda') await pg.evaluate(() => { Storage.prototype.setItem = function () { throw new DOMException('La galería llenó el almacenamiento', 'QuotaExceededError'); }; });
  return pg;
}

// abre una vista; devuelve { estado: 'ok' | 'no-aplica' | 'falla', razon }
async function abrirVista(pg, v) {
  if (v.en) await C.reiniciar(pg, v.en);
  if (v.aplica) {
    const a = await pg.evaluate(c => { try { return !!(0, eval)(c); } catch (e) { return 'error: ' + e.message; } }, v.aplica);
    if (a !== true) return { estado: 'no-aplica', razon: a === false ? 'con estos datos no aplica (' + v.aplica + ')' : 'la condición falló: ' + a };
  }
  if (v.js) { const r = await pg.evaluate(c => { try { (0, eval)(c); return true; } catch (e) { return String(e.message || e); } }, v.js); if (r !== true) return { estado: 'falla', razon: 'al abrir: ' + r }; }
  if (v.pasos) { const r = await v.pasos(pg); if (r && r.no) return { estado: 'no-aplica', razon: r.no }; if (r !== true) return { estado: 'falla', razon: String(r) }; }
  await pg.waitForTimeout(C.ESPERA);
  const q = await pg.evaluate(C.QUE_SE_VE);
  if (v.espera === 'recorrido' ? !q.recorrido : v.espera && q.tipo !== v.espera) return { estado: 'falla', razon: `se esperaba ${v.espera} y quedó ${q.recorrido ? 'recorrido' : q.tipo}`, q };
  // idEs: lo que tiene que quedar abierto (paso de Armá tu plan, paso de un recorrido, pestaña); si es otra cosa, la foto no sería de esta vista
  if (v.idEs && !(v.idEs instanceof RegExp ? v.idEs.test(q.id) : q.id === v.idEs)) return { estado: 'falla', razon: `se esperaba ${v.idEs} y quedó ${q.id}`, q };
  return { estado: 'ok', q };
}

async function trabajo(br, e, tema, filas) {
  const d = datosDe(e.id), dir = path.join(SALIDA, 'fotos', e.id, tema), h = C.huellaEstado(e.id); fs.mkdirSync(dir, { recursive: true });
  let pg = null;
  for (const id of vistasDe(e)) {
    const v = VID[id]; if (!v) throw new Error('vista desconocida ' + id + ' en ' + e.id);
    const t0 = Date.now(); let r, fotos = [], consola = [], texto = '';
    for (const f of fs.readdirSync(dir)) if (f.startsWith(v.id + '-') && /^\d+\.png$/.test(f.slice(v.id.length + 1))) fs.unlinkSync(path.join(dir, f)); // las fotos viejas de esta vista
    try {
      if (v.recargar || !pg) { if (pg) await pg.context().close(); pg = await abrirEstado(br, e, d, tema); }
      pg._err.length = 0;
      r = await abrirVista(pg, v);
      if (r.estado === 'ok') {
        texto = await pg.evaluate(C.TEXTO);
        if (/\bPRO\b/.test(texto)) r = { estado: 'falla', razon: 'texto visible con la palabra PRO', q: r.q };
        if (r.estado === 'ok') fotos = (await C.fotografiar(pg, path.join(dir, v.id), v.mirar)).map(f => path.relative(SALIDA, f));
      }
      consola = pg._err.slice();
    } catch (err) { r = { estado: 'falla', razon: 'excepción: ' + String(err.message || err).split('\n')[0].slice(0, 200) }; try { await pg.context().close(); } catch (x) {} pg = null; }
    filas.push({ estado: e.id, tema, vista: v.id, resultado: r.estado, razon: r.razon || '', tipo: r.q ? r.q.tipo : '', titulo: r.q ? r.q.titulo : '', clave: r.q ? r.q.clave : '', id: r.q ? r.q.id : '',
      h, fotos, sha: fotos.map(f => C.sha(path.join(SALIDA, f))), texto, consola, ms: Date.now() - t0 });
    if (v.recargar && pg) { await pg.context().close(); pg = null; }
    process.stdout.write(r.estado === 'ok' ? '.' : r.estado === 'no-aplica' ? '·' : 'F');
  }
  if (pg) await pg.context().close();
}

// barrido: cada toque visible de cada pestaña (como v8/atras.cjs), y qué abre; sirve para saber si algo que se abre tocando no tiene foto
async function barrido(br, e, out) {
  const d = datosDe(e.id), h = C.huellaEstado(e.id); const pg = await abrirEstado(br, e, d, 'light');
  for (const tab of ['today', 'debts', 'savings', 'progress']) {
    await C.reiniciar(pg, tab);
    const toques = await pg.evaluate(() => [...document.querySelectorAll('#view [data-action], header [data-action], .top [data-action]')]
      .filter(x => !x.closest('nav,.tabs,#toast,#sheet,#confirm') && x.checkVisibility({ opacityProperty: true, visibilityProperty: true }))
      .map((x, i) => ({ i, accion: x.dataset.action, texto: (x.innerText || x.getAttribute('aria-label') || '').replace(/\s+/g, ' ').trim().slice(0, 60) })));
    for (const tq of toques) {
      if (['tab', 'csv', 'backup', 'restore', 'lang', 'theme', 'theme-set', 'reset', 'demo-load', 'inst-android'].includes(tq.accion)) continue;
      await C.reiniciar(pg, tab);
      const ok = await pg.evaluate(tq => { const L = [...document.querySelectorAll('#view [data-action], header [data-action], .top [data-action]')]
        .filter(x => !x.closest('nav,.tabs,#toast,#sheet,#confirm') && x.checkVisibility({ opacityProperty: true, visibilityProperty: true }));
        const x = L.find(y => y.dataset.action === tq.accion && (y.innerText || y.getAttribute('aria-label') || '').replace(/\s+/g, ' ').trim().slice(0, 60) === tq.texto) || L[tq.i];
        if (!x) return false; x.click(); return true; }, tq);
      if (!ok) continue;
      await pg.waitForTimeout(C.ESPERA);
      const q = await pg.evaluate(C.QUE_SE_VE);
      out.push({ estado: e.id, h, tab, accion: tq.accion, texto: tq.texto, tipo: q.tipo, titulo: q.titulo, clave: q.clave, id: q.id, recorrido: q.recorrido, tabDespues: q.tab });
    }
  }
  await pg.context().close();
}

(async () => {
  const br = await chromium.launch(process.env.CHROME ? { executablePath: process.env.CHROME } : {});
  const estados = ESTADOS.filter(e => !EST.length || EST.includes(e.id));
  if (!estados.length) throw new Error('ningún estado con ESTADOS=' + EST);
  fs.mkdirSync(SALIDA, { recursive: true });
  // sin JUNTAR, la corrida empieza de cero: no queda ninguna foto de antes
  if (process.env.JUNTAR !== '1') fs.rmSync(path.join(SALIDA, 'fotos'), { recursive: true, force: true });
  const filas = [], barr = [], cola = [];
  for (const e of estados) for (const t of TEM) cola.push(() => trabajo(br, e, t, filas));
  if (BARRIDO) for (const e of estados) if (e.vistas === 'datos') cola.push(() => barrido(br, e, barr));
  const t0 = Date.now();
  await Promise.all(Array.from({ length: Math.min(TRABAJOS, cola.length) }, async () => { while (cola.length) await cola.shift()(); }));
  await br.close();
  const orden = Object.fromEntries(VISTAS.map((v, i) => [v.id, i])), oe = Object.fromEntries(ESTADOS.map((e, i) => [e.id, i]));
  filas.sort((a, b) => oe[a.estado] - oe[b.estado] || orden[a.vista] - orden[b.vista] || C.TEMAS.indexOf(a.tema) - C.TEMAS.indexOf(b.tema));
  const pb = await chromium.launch(process.env.CHROME ? { executablePath: process.env.CHROME } : {}).then(async b2 => { const p = await C.abrir(b2, { datos: datosDe('base').S, tema: 'light' });
    const r = await p.evaluate(() => ({ pestanas: [...document.querySelectorAll('nav [data-tab]')].map(e => e.dataset.tab), anotar: !!document.querySelector('nav [data-lg-anotar]') })); await b2.close(); return r; });
  // JUNTAR=1: las filas nuevas reemplazan a las mismas de la corrida anterior; lo demás se queda. Sirve para mirar lo que cambió.
  // Cada fila lleva la huella de su app, scripts y datos (h): si la anterior es de otra versión, comprobar.cjs falla hasta la corrida entera.
  let previo = null, juntado = false;
  // un resultado.json que existe y no se lee no se pisa en silencio: se sale con error (Revisión 2, 1 dic; la escritura va por .tmp y renameSync)
  if (process.env.JUNTAR === '1') { const rj = path.join(SALIDA, 'resultado.json');
    if (fs.existsSync(rj)) { try { previo = JSON.parse(fs.readFileSync(rj, 'utf8')); } catch (e) { console.error('JUNTAR: ' + rj + ' existe y no se lee (' + e.message + '); no se junta ni se pisa'); process.exit(1); } }
    if (previo && previo.huella !== C.huellaApp()) console.log('JUNTAR: la corrida anterior es de otra app; se junta para mirar, pero comprobar.cjs va a fallar hasta la corrida entera'); }
  if (previo) {
    const nuevas = new Set(filas.map(f => f.estado + '|' + f.vista + '|' + f.tema));
    const vale = new Set(ESTADOS.flatMap(e => (e.vistas === 'datos' ? VISTAS_DE_DATOS : e.vistas === 'bienvenida' ? VISTAS_BIENVENIDA : e.vistas).map(v => e.id + '|' + v)));
    filas.push(...previo.filas.filter(f => !nuevas.has(f.estado + '|' + f.vista + '|' + f.tema) && vale.has(f.estado + '|' + f.vista)));
    juntado = true;
  }
  const res = { app: path.relative(C.RAIZ, C.APP), barra: pb, huella: C.huellaApp(), hecho: new Date().toISOString(), reloj: C.RELOJ, ancho: C.ANCHO, alto: C.ALTO, escala: ESCALA,
    completa: (!EST.length && !VF && TEM.length === C.TEMAS.length) || (juntado && !!previo.completa)
      // corrida de cierre por estado (correr.sh v4, 1 dic): completa cuando lo juntado tiene todos los estados, cada parte con los dos temas y sin VISTAS
      || (!VF && TEM.length === C.TEMAS.length && (!juntado || (!previo.parcialVistas && (previo.temas || []).length === C.TEMAS.length && (previo.completa || previo.porEstado)))
          && ESTADOS.every(e => (juntado ? previo.estados : []).concat(estados.map(x => x.id)).includes(e.id))),
    porEstado: (!VF && TEM.length === C.TEMAS.length && (!juntado || !!previo.completa || !!previo.porEstado)) || undefined, parcialVistas: !!VF || (juntado && !!previo.parcialVistas) || undefined, juntada: juntado || undefined,
    estados: juntado ? [...new Set(previo.estados.concat(estados.map(e => e.id)))] : estados.map(e => e.id), temas: TEM, minutos: +((Date.now() - t0) / 60000).toFixed(1), filas };
  const escribir = (f, t) => { fs.writeFileSync(f + '.tmp', t); fs.renameSync(f + '.tmp', f); };
  escribir(path.join(SALIDA, 'resultado.json'), JSON.stringify(res, null, 1));
  if (BARRIDO) { let toques = barr;
    if (juntado && fs.existsSync(path.join(SALIDA, 'barrido.json'))) { let vb; try { vb = JSON.parse(fs.readFileSync(path.join(SALIDA, 'barrido.json'), 'utf8')); } catch (e) { console.error('JUNTAR: barrido.json existe y no se lee (' + e.message + '); no se pisa'); process.exit(1); } try { const re = new Set(barr.map(t => t.estado)); toques = vb.toques.filter(t => !re.has(t.estado)).concat(barr); } catch (e) {} }
    escribir(path.join(SALIDA, 'barrido.json'), JSON.stringify({ huella: res.huella, toques }, null, 1)); }
  const n = k => filas.filter(f => f.resultado === k).length;
  console.log(`\n${filas.length} vistas: ${n('ok')} con foto, ${n('no-aplica')} no aplican, ${n('falla')} fallan · ${filas.reduce((a, f) => a + f.fotos.length, 0)} fotos · ${res.minutos} min`);
  for (const f of filas.filter(f => f.resultado === 'falla')) console.log('FALLA', f.estado, f.tema, f.vista, '·', f.razon);
  for (const f of filas.filter(f => f.consola.length)) console.log('CONSOLA', f.estado, f.tema, f.vista, '·', f.consola[0]);
})().catch(e => { console.error(e); process.exit(1); });
