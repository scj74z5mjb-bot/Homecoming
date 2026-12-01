// «Anotar» (W8) · PRUEBA. Sale con 1 si algo falla. 9 anchos, día y noche, estados normal · largo · sin-gastos.
// Por cada caso abre «aprobado» y «anotar» con el mismo estado, ancho y tema:
//  1. «No se pierde nada» (textos-lib.js): Hoy «anotar» contra Hoy «aprobado»; la diferencia real tiene que ser EXACTAMENTE permitido.json (renglón por renglón, con cuentas).
//     En la hoja: cada texto de una fila tiene que existir ya en la app (un valor del diccionario I18N en español o el nombre de una deuda); el título es el único texto nuevo.
//  2. Nada fuera, cortado ni encimado (revisar5.js) en Hoy (las dos) y en la hoja abierta (anotar).
//  3. Zonas de toque de 44 × 44 en todo lo que se toca de Hoy y de la hoja.
//  4. Contraste (contraste8.py): peor píxel de cada texto, 4,5:1 (3:1 si es grande), Hoy alto completo y la hoja (la «›» cuenta como texto).
//     Lo que no es texto en lo nuevo: no hay (la hoja no trae iconos ni cajas; la línea fina es adorno). El círculo del acceso es el aprobado, sin cambios (PASE §6.7).
//  5. 0 errores de consola.
// Uso: HC_PUERTO=8124 bash ./con-servidor-p.sh node tanda2/anotar/medir.js     FALLA=1 … → con falla.css (sale en tmp-falla/ y datos/medir-falla.json)
//      SOLO=390 un ancho · TEMA=light|dark · EST=normal un estado
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'); const { execFileSync } = require('child_process');
const C = require('./comun'); const revisar = require(path.join(C.D, 'revisar5.js'));
const FALLA = !!process.env.FALLA, SOLO = process.env.SOLO, TEMA = process.env.TEMA, EST = process.env.EST;
const TMP = path.join(process.env.HC_SCRATCH || __dirname, 'anotar-' + (FALLA ? 'tmp-falla' : 'tmp-contraste')); // en el scratchpad: escribir cientos de PNG en la carpeta de red era lo lento fs.rmSync(TMP, { recursive: true, force: true }); fs.mkdirSync(TMP, { recursive: true });
const PERMITIDO = JSON.parse(fs.readFileSync(path.join(__dirname, 'permitido.json'), 'utf8')).renglones;
const NUEVOS = ['¿Qué querés anotar?', 'Anotar'];
const exacto = (a, b) => { const m = L => { const x = new Map(); for (const k of L) x.set(k, (x.get(k) || 0) + 1); return x; }; const A = m(a), B = m(b), dif = new Map();
  for (const k of new Set([...A.keys(), ...B.keys()])) { const d = (B.get(k) || 0) - (A.get(k) || 0); if (d) dif.set(k, d); }
  const mal = []; for (const p of PERMITIDO) { const d = dif.get(p.r) || 0; if (d !== p.d) mal.push(`«${p.r}» se esperaba ${p.d > 0 ? '+' : ''}${p.d} y dio ${d > 0 ? '+' : ''}${d}`); dif.delete(p.r); }
  for (const [k, d] of dif) mal.push(`«${k}» ${d > 0 ? 'sobra' : 'falta'} ${Math.abs(d)} (no está en la lista)`); return mal; };
const toques = sel => [...document.querySelectorAll(sel + ' button, ' + sel + ' a[href], ' + sel + ' [role=button], ' + sel + ' [data-action]')].filter(el => { const r = el.getBoundingClientRect(), s = getComputedStyle(el); return r.width > 0 && r.height > 0 && s.display !== 'none' && s.visibility !== 'hidden' && !el.parentElement.closest('button'); })
  .map(el => { const r = el.getBoundingClientRect(); return { t: (el.getAttribute('data-action') || el.tagName) + ' «' + (el.innerText || '').replace(/\s+/g, ' ').trim().slice(0, 30) + '»', w: Math.round(r.width * 10) / 10, h: Math.round(r.height * 10) / 10 }; }).filter(x => x.w < 44 || x.h < 44);
const items = sel => { const S = document.querySelector(sel); const out = []; const col = s => (s.match(/[\d.]+/g) || []).map(Number);
  const vis = el => { const r = el.getBoundingClientRect(), s = getComputedStyle(el); return r.width > 0 && r.height > 0 && s.display !== 'none' && s.visibility !== 'hidden' && s.opacity !== '0' && !el.closest('[aria-hidden=true]:not(.chev):not(.an-chev)'); };
  for (const el of S.querySelectorAll('*')) { if (!vis(el)) continue; const s = getComputedStyle(el);
    const tn = [...el.childNodes].filter(n => n.nodeType === 3 && n.textContent.trim()); if (!tn.length) continue; const m = col(s.color); if (m.length < 3) continue;
    tn.forEach(n => { const rg = document.createRange(); rg.selectNodeContents(n); [...rg.getClientRects()].filter(r => r.width > 2 && r.height > 2 && r.bottom > 0 && r.top < innerHeight).forEach(r => {
      out.push({ t: n.textContent.trim().slice(0, 40), c: m.slice(0, 3), a: m[3] === undefined ? 1 : m[3], fs: parseFloat(s.fontSize), fw: +s.fontWeight, x: r.left, y: r.top, w: r.width, h: r.height }); }); }); }
  return out; };
async function contraste(pg, sel, k, alto) {
  const [w, h0] = [pg.viewportSize().width, pg.viewportSize().height]; await pg.setViewportSize({ width: w, height: Math.max(h0, Math.min(6000, alto)) }); await pg.waitForTimeout(500);
  const it = await pg.evaluate(items, sel);
  const st = await pg.addStyleTag({ content: '*,*::first-line{color:transparent!important;-webkit-text-fill-color:transparent!important;text-shadow:none!important}' }); await pg.waitForTimeout(150);
  await pg.screenshot({ path: path.join(TMP, `c-${k}.png`) }); fs.writeFileSync(path.join(TMP, `c-${k}.png.json`), JSON.stringify({ w, items: it })); await st.evaluate(n => n.remove());
  await pg.setViewportSize({ width: w, height: h0 }); await pg.waitForTimeout(400);
}
(async () => {
  const br = await chromium.launch(); const fallas = [], res = {}; let casosN = 0, casosOk = 0;
  for (const th of ['light', 'dark']) for (const [w, h] of C.ANCHOS) for (const st of C.ESTADOS) {
    if (SOLO && String(w) !== SOLO) continue; if (TEMA && th !== TEMA) continue; if (EST && st !== EST) continue;
    const nom = `${w}-${th === 'light' ? 'dia' : 'noche'}-${st}`; const bolsa = {}; const r = {}; const f0 = fallas.length; casosN++;
    for (const v of C.VERSIONES) {
      const [ctx, pg] = await C.abrir(br, w, h, th, v, st); const k = `${v}-${nom}`; const x = {};
      bolsa[v] = await C.T.visibles(pg, '#view'); x.revision = await pg.evaluate(revisar); x.toques = await pg.evaluate(toques, '#view');
      const conC = st !== 'sin-gastos' && (v === 'anotar' || st === 'normal'); // contraste: «anotar» en normal y largo; «aprobado» solo en normal (referencia); sin-gastos solo quita una fila de la hoja
      if (conC) await contraste(pg, '#view', k + '-hoy', await pg.evaluate(() => Math.ceil(document.documentElement.scrollHeight)));
      if (v === 'anotar') {
        await C.abrirHoja(pg);
        x.hoja = await C.T.visibles(pg, '#sheet.open') || [];
        x.titulo = await pg.evaluate(() => { const e = document.querySelector('#sheet.open #sheetBody>h3'); return e ? e.textContent.trim() : null; });
        x.ajenos = await pg.evaluate(nuevos => { const ok = new Set(Object.values(I18N.es).filter(s => typeof s === 'string')); S.debts.forEach(d => ok.add(d.name)); nuevos.forEach(n => ok.add(n)); ok.add('›');
          return [...document.querySelectorAll('#sheet.open #sheetBody .an-t, #sheet.open #sheetBody .an-s, #sheet.open #sheetBody .an-chev, #sheet.open #sheetBody>h3')].map(e => e.textContent.trim()).filter(s => !ok.has(s)); }, NUEVOS);
        x.revision2 = await pg.evaluate(revisar); x.toques2 = await pg.evaluate(toques, '#sheet.open');
        if (conC) await contraste(pg, '#sheet.open', k + '-hoja', await pg.evaluate(() => document.querySelector('#sheet.open').scrollHeight + 40));
        if (x.titulo !== '¿Qué querés anotar?') fallas.push(`${k}: la hoja no abrió («${x.titulo}»)`);
        if (x.ajenos.length) fallas.push(`${k}: texto en la hoja que no existe en la app ${JSON.stringify(x.ajenos)}`);
      }
      x.errores = pg._err; r[v] = x; await ctx.close();
      for (const [i, q] of [[0, x.revision], [1, x.revision2]]) { if (!q) continue; const n = q.fuera.length + q.cortado.length + q.encima.length;
        if (n && v === 'anotar') fallas.push(`${k} ${i ? 'hoja' : 'hoy'}: fuera/cortado/encimado ${JSON.stringify({ fuera: q.fuera, cortado: q.cortado, encima: q.encima })}`); }
      const tq = x.toques.concat(x.toques2 || []); if (tq.length && v === 'anotar') fallas.push(`${k}: toque menor de 44 × 44 ${JSON.stringify(tq)}`);
      if (x.errores.length) fallas.push(`${k}: errores de consola ${JSON.stringify(x.errores)}`);
    }
    const mal = exacto(bolsa.aprobado, bolsa.anotar); r.bolsa = mal; if (mal.length) fallas.push(`anotar-${nom}: no se pierde nada FALLA ${JSON.stringify(mal)}`);
    r.diferenciasReales = C.T.comparar(bolsa.aprobado, bolsa.anotar, []);
    r.aprobadoRevision = r.aprobado.revision; res[nom] = r; if (fallas.length === f0) casosOk++;
    const q = r.anotar; console.log(nom, `bolsa ${mal.length} · rev hoy ${q.revision.fuera.length + q.revision.cortado.length + q.revision.encima.length} hoja ${q.revision2.fuera.length + q.revision2.cortado.length + q.revision2.encima.length} · toques ${q.toques.length + q.toques2.length} · ajenos ${q.ajenos.length} · err ${q.errores.length + r.aprobado.errores.length} · (aprobado rev ${r.aprobado.revision.fuera.length + r.aprobado.revision.cortado.length + r.aprobado.revision.encima.length}, toques ${r.aprobado.toques.length})`);
  }
  await br.close();
  const salida = execFileSync('python3', [path.join(C.D, 'contraste8.py'), TMP], { encoding: 'utf8' }); fs.writeFileSync(path.join(TMP, 'contraste8.txt'), salida);
  const cj = JSON.parse(fs.readFileSync(path.join(TMP, 'contraste8.json'), 'utf8')); const peor = {}; let conN = 0, conOk = 0;
  for (const [k, v] of Object.entries(cj.texto)) { const ver = k.split('-')[0] + '-' + k.split('-').pop(); if (!v.peor) continue; if (!peor[ver] || v.peor.ratio / v.peor.minimo < peor[ver].ratio / peor[ver].minimo) peor[ver] = { ...v.peor, caso: k };
    if (k.startsWith('anotar')) { conN++; if (v.noPasan.length) fallas.push(`${k}: contraste ${v.noPasan.map(m => `«${m.t}» ${m.ratio}:1 (mín ${m.minimo})`).join('; ')}`); else conOk++; } }
  const res2 = { fallas, casos: `${casosOk} de ${casosN}`, contraste: `${conOk} de ${conN}`, peorTexto: peor, res }; fs.mkdirSync(path.join(__dirname, 'datos'), { recursive: true });
  fs.writeFileSync(path.join(__dirname, 'datos', FALLA ? 'medir-falla.json' : 'medir.json'), JSON.stringify(res2, null, 1));
  console.log(`\nCasos sin falla (bolsa, revisión, toques, textos de la hoja, errores): ${casosOk} de ${casosN} · capturas de «anotar» con contraste que pasa: ${conOk} de ${conN}`);
  console.log('Peor texto por versión y pantalla:', JSON.stringify(peor));
  if (fallas.length) { console.log(`\nFALLA: ${fallas.length}\n` + fallas.slice(0, 40).join('\n')); process.exit(1); }
  console.log('\nPASA: Hoy cambia solo lo de permitido.json, 0 fuera/cortado/encimado, toques ≥ 44, textos de la hoja ya existentes, contraste ≥ mínimo, 0 errores');
})();
