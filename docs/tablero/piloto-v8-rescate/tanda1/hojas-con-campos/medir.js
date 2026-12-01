// Hojas con campos · PRUEBA. Sale con código 1 si algo falla. «Anotar un pago extra» y «Ya pagué», 9 anchos, día y noche, cada estado (recorrido.js),
// arriba y con la hoja deslizada hasta abajo. Cada estado se pone igual en la 7.114 y en la maqueta (mismos toques) y se comparan.
// Qué prueba (en la maqueta):
//   1. nada fuera de pantalla, cortado ni encimado (revisar5.js), arriba y abajo; 0 errores de consola; el paso del estado se pudo hacer;
//   2. zonas de toque de 44 × 44 o más (botones, filas que se tocan, campos);
//   3. campos del mismo alto (52; el dato de «Ya pagué» aparte), filas de dos campos alineadas abajo, todo de borde a borde con el mismo margen;
//   4. un solo botón albaricoque; el título en una línea; el monto que escribís más grande que el título;
//   5. el dibujo (si la versión lo trae): visible, dentro de la pantalla, sin tocar texto ni campos;
//   6. «no se pierde nada»: textos-lib.js, 7.114 contra maqueta en el mismo estado (lista de permitidos vacía);
//   7. contraste: cada texto, peor píxel (contraste8.py, ≥ 4,5:1, o 3:1 si es grande); bordes de campo, foco, error e iconos (bordes.py, ≥ 3:1);
//   8. el nombre elegido en un menú: si en la 7.114 cabía, en la maqueta también.
// Uso: HC_PUERTO=8123 bash ./con-servidor-p.sh node tanda1/hojas-con-campos/medir.js
//   VER=al-lado|arriba|sin-dibujo|campos-sin-dibujo (la versión que se prueba; por omisión la recomendada) · FALLA=1 carga falla.css · CAPTURAS=1 guarda capturas de antes y después
//   SOLO=<texto> solo los casos cuyo nombre lo contiene (p. ej. «extra-abre-390») · ANCHOS=320,390 · TEMAS=dia · N=2 páginas a la vez
const fs = require('fs'), path = require('path'); const { chromium } = require('playwright'); const { execFileSync } = require('child_process');
const R = require('./recorrido'); const C = R.C;
const VER = process.env.VER || 'al-lado', FALLA = !!process.env.FALLA, CAPTURAS = !!process.env.CAPTURAS, SOLO = process.env.SOLO || '';
const ANCHOS = C.ANCHOS.filter(([w]) => !process.env.ANCHOS || process.env.ANCHOS.split(',').includes(String(w)));
const TEMAS = ['light', 'dark'].filter(t => !process.env.TEMAS || process.env.TEMAS.split(',').includes(R.tn(t)));
const PERMITIDO = []; // empieza vacía; cada renglón que se agregue lleva su porqué en MEDIDAS-hojas-con-campos.md
const nombre = VER + (FALLA ? '-falla' : ''); const nombreDatos = nombre + (process.env.SUFIJO ? '-' + process.env.SUFIJO : ''); // SUFIJO: otra carpeta y otro .json (para repetir un pedazo sin borrar la corrida entera)
const TMP = path.join(C.B, 'tmp-' + nombreDatos); fs.rmSync(TMP, { recursive: true, force: true }); fs.mkdirSync(TMP, { recursive: true });
const CAP = path.join(C.B, 'capturas'); const DAT = path.join(C.B, 'datos'); fs.mkdirSync(DAT, { recursive: true });
const w0 = k => +k.split('-').slice(-2)[0];
const CON_DIBUJO = ['al-lado', 'arriba'].includes(VER);
async function principal() {
  const br = await chromium.launch(); const fallas = [], res = {}; const t0 = Date.now();
  const falla = (k, m) => fallas.push(`${k}: ${m}`);
  const trabajos = [];
  for (const [w] of ANCHOS) for (const th of TEMAS) for (const g of Object.keys(R.GRUPOS)) trabajos.push(async () => {
    const antes = {}, despues = {};
    // 7.114: textos y menús (y capturas «antes»)
    await R.correr(br, { solo: SOLO }, 'app', w, th, g, async (pg, c) => { antes[c.k] = { textos: await R.T.visibles(pg, '#sheet.open'), menus: (await pg.evaluate(R.geo)).menus, fallo: c.fallo };
      if (CAPTURAS) { const d = path.join(CAP, c.h); fs.mkdirSync(d, { recursive: true }); await pg.screenshot({ path: path.join(d, `antes-${c.k}.png`) }); if (await C.bajar(pg)) { await pg.waitForTimeout(400); await pg.screenshot({ path: path.join(d, `antes-${c.k}-bajada.png`) }); } } });
    // maqueta
    await R.correr(br, { solo: SOLO }, VER, w, th, g, async (pg, c) => { const m = await pg.evaluate(R.geo); m.revision = await pg.evaluate(R.revisar); m.textos = await R.T.visibles(pg, '#sheet.open'); m.fallo = c.fallo;
      await R.fotoContraste(pg, TMP, c.k); await R.fotoBordes(pg, TMP, c.k);
      if (CAPTURAS) { const d = path.join(CAP, c.h); fs.mkdirSync(d, { recursive: true }); await pg.screenshot({ path: path.join(d, `${nombre}-${c.k}.png`) }); }
      if (await C.bajar(pg)) { await pg.waitForTimeout(400); m.revisionBajada = await pg.evaluate(R.revisar); await R.fotoContraste(pg, TMP, c.k + '-bajada'); await R.fotoBordes(pg, TMP, c.k + '-bajada'); m.geoBajada = await pg.evaluate(R.geo);
        if (CAPTURAS) await pg.screenshot({ path: path.join(CAP, c.h, `${nombre}-${c.k}-bajada.png`) }); }
      m.errores = pg._err.splice(0); despues[c.k] = m; });
    for (const [k, m] of Object.entries(despues)) { const a = antes[k] || {};
      if (m.fallo) falla(k, 'el paso del estado no se pudo hacer: ' + m.fallo);
      [m.revision, m.revisionBajada].forEach((x, i) => { if (x && x.fuera.length + x.cortado.length + x.encima.length) falla(k + (i ? ' bajada' : ''), 'revisión ' + JSON.stringify({ fuera: x.fuera, cortado: x.cortado, encima: x.encima })); });
      if (m.errores.length) falla(k, 'errores de consola ' + m.errores.join(' | ').slice(0, 300));
      const chicos = m.toques.filter(t => t.w < 44 - .5 || t.h < 44 - .5); if (chicos.length) falla(k, 'zonas de toque chicas ' + JSON.stringify(chicos.map(t => `${t.id} ${t.w}×${t.h}`)));
      const altos = [...new Set(m.campos.map(c => Math.round(c.h)))]; if (altos.length > 1 || (altos.length && altos[0] !== 52)) falla(k, 'campos de distinto alto ' + JSON.stringify(m.campos.map(c => `${c.id} ${c.h}`)));
      m.filas2.forEach(f => { if (Math.max(...f) - Math.min(...f) > 1) falla(k, 'fila de dos campos sin alinear abajo ' + JSON.stringify(f)); });
      const izq = [...new Set(m.borde.map(b => Math.round(b.izq)))], der = [...new Set(m.borde.map(b => Math.round(b.der)))]; if (izq.length > 1 || der.length > 1 || (izq[0] || 0) !== 0 || (der[0] || 0) !== 0) falla(k, 'no va de borde a borde ' + JSON.stringify(m.borde));
      if (m.apri.length !== 1) falla(k, `botones albaricoque: ${m.apri.length} ${JSON.stringify(m.apri)}`);
      if (m.titulo && m.titulo.letra !== (w0(k) >= 390 ? '22px/600' : '17px/600')) falla(k, 'título en ' + m.titulo.letra);
      if (!m.titulo || m.titulo.lineas !== 1) falla(k, 'título en ' + (m.titulo && m.titulo.lineas) + ' líneas');
      if (m.montoManda === false) falla(k, `el monto (${m.monto.letra}) no es más grande que el título (${m.titulo.letra})`);
      if (CON_DIBUJO && k.startsWith('extra')) { if (!m.dibujo) falla(k, 'el dibujo no se ve'); else { if (m.dibujo.left < 0 || m.dibujo.right > m.pantalla[0]) falla(k, 'el dibujo sale de la pantalla ' + JSON.stringify(m.dibujo)); if (m.dibujoToca.length) falla(k, 'el dibujo toca ' + JSON.stringify(m.dibujoToca)); } }
      if (a.textos) { const d = R.T.comparar(a.textos, m.textos, PERMITIDO); m.comparacion = d; if (d.faltan.length || d.sobran.length) falla(k, 'NO IGUAL A LA 7.114: faltan ' + JSON.stringify(d.faltan) + ' sobran ' + JSON.stringify(d.sobran)); } else falla(k, 'sin la 7.114 para comparar');
      if (a.menus) m.menus.forEach(x => { const y = a.menus.find(z => z.id === x.id); if (y && y.cabe && !x.cabe) falla(k, `el nombre del menú ${x.id} cabía en la 7.114 y en la maqueta no (${x.ancho} > ${x.libre})`); });
      m.menusAntes = a.menus; delete m.textos; res[k] = m; }
    console.log(`${w} ${R.tn(th)} ${g}: ${Object.keys(despues).length} estados · ${fallas.length} fallas hasta ahora · ${Math.round((Date.now() - t0) / 1000)} s`);
  });
  await R.pool(trabajos, +(process.env.N || 2)); await br.close();
  // contraste del texto (peor píxel) y de lo que no es texto
  execFileSync('python3', [path.join(C.D, 'contraste8.py'), TMP], { stdio: ['ignore', 'ignore', 'inherit'] }); const c8 = JSON.parse(fs.readFileSync(path.join(TMP, 'contraste8.json'), 'utf8'));
  for (const [k, v] of Object.entries(c8.texto)) if (v.noPasan.length) falla('contraste ' + k, v.noPasan.map(x => `«${x.t}» ${x.ratio} (${x.texto}/${x.fondo})`).join('; '));
  execFileSync('python3', [path.join(C.B, 'bordes.py'), TMP], { stdio: ['ignore', 'ignore', 'inherit'] }); const bo = JSON.parse(fs.readFileSync(path.join(TMP, 'bordes.json'), 'utf8'));
  for (const [k, v] of Object.entries(bo)) v.filter(e => !e.pasa).forEach(e => falla('contraste ' + k, `borde o icono de ${e.id} (${e.estado}) ${e.borde_vs_hoja}:1 contra la hoja${e.icono_vs_relleno != null ? ', icono ' + e.icono_vs_relleno + ':1' : ''}`));
  // resumen de contraste por parte del formulario (peor de cada una), de día y de noche
  const partes = {}; const parte = (th, p, r, q) => { const key = th + ' · ' + p; if (!partes[key] || r < partes[key].ratio) partes[key] = { ratio: r, donde: q }; };
  for (const [k, v] of Object.entries(c8.texto)) { const th = k.includes('-noche') ? 'noche' : 'día'; const items = JSON.parse(fs.readFileSync(path.join(TMP, `c-${k}.png.json`), 'utf8')).items; void items; }
  const det = {}; for (const f of fs.readdirSync(TMP).filter(f => /^c-.*\.png$/.test(f))) { const k = f.slice(2, -4); const th = k.includes('-noche') ? 'noche' : 'día'; det[k] = th; }
  for (const [k, v] of Object.entries(bo)) for (const e of v) { const th = k.includes('-noche') ? 'noche' : 'día'; parte(th, `borde del campo (${e.estado})`, e.borde_vs_hoja, k + ' ' + e.id); if (e.icono_vs_relleno != null) parte(th, `icono del ${e.tipo}`, e.icono_vs_relleno, k + ' ' + e.id); }
  fs.writeFileSync(path.join(DAT, `medir-${nombreDatos}.json`), JSON.stringify({ fallas, partesNoTexto: partes, contrasteTexto: c8.texto, bordes: bo, res }, null, 1));
  console.log('\npartes que no son texto (peor):'); for (const [p, x] of Object.entries(partes).sort()) console.log('  ', p.padEnd(40), x.ratio, x.donde);
  if (fallas.length) { console.log(`\nFALLA (${nombre}): ${fallas.length}\n` + fallas.slice(0, 120).join('\n')); process.exitCode = 1; } else console.log(`\nPASA (${nombre}): ${Object.keys(res).length} casos`);
}
if (require.main === module) principal().catch(e => { console.error(e); process.exit(1); });
module.exports = { principal };
