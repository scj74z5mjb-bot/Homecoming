// medir.js — reacomodo de «Deudas» (tanda 5). Sale con 1 si algo falla.
// Casos: 9 anchos × día y noche × 9 estados × 3 (v8 de hoy, «Una lista, un plan», «El camino a casa»).
// Reglas (solo las propuestas cuentan; la v8 de hoy se mide como referencia):
//   fuera · cortado · encimado · espacio (8 px, espacio-lib) · toque (44 × 44) · perdido (textos-lib contra la v8 de hoy en el MISMO estado,
//   con la lista de permitidos EXACTA de permitidos.json: cada renglón con su cuenta; si sale uno de más o uno de menos, falla) · consola.
//   Contraste a 440, 390 y 320 (día y noche, cada estado, cada propuesta): capturas a datos/contraste/ y después contraste8.py y graficos.py.
// Uso: node medir.js [SOLO=base] [ANCHOS=440,320] [HILOS=4] [FALLA=1..6] [APRENDER=1 escribe permitidos.json en vez de comparar]
// FALLA=1 bloque más ancho que la pantalla (fuera) · 2 la cifra de «Tu plan» en una caja de 40 px (cortado) · 3 encabezado del plan encima
//   de lo que sigue (encimado, espacio) · 4 filas de acción de 30 px (toque) · 5 «al mes, a tus deudas» gris claro (contraste) · 6 «¿Y si…?» escondido (perdido)
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'), { execSync } = require('child_process');
const L = require('./lib'), E = require('./estados'), C = require('./chequeos');
const ANCHOS = (process.env.ANCHOS || '320,360,375,390,393,402,414,430,440').split(',').map(Number);
const TEMAS = ['light', 'dark'], ESTADOS = process.env.SOLO ? process.env.SOLO.split(',') : E.ESTADOS, PROP = ['orden', 'camino'];
const HILOS = +(process.env.HILOS || 4), FALLA = +(process.env.FALLA || 0), APRENDER = !!process.env.APRENDER;
const CONTRASTE = [440, 390, 320], DC = path.join(__dirname, 'datos', FALLA ? 'contraste-falla' + FALLA : 'contraste');
const SAB = { 1: '#view #planCard{margin-right:-60px!important}', 2: '#view #planCard #planHead>.big{width:40px!important;overflow:hidden!important;display:block}', 3: '#view #planCard #planHead>.big{margin-bottom:-22px!important}', 4: '#view #planCard .btnrow .btn,#view .rc-acciones .btn,#view .rc-acciones .add{min-height:30px!important;padding:3px 0!important}', 5: '#view #planCard #planHead>p.money{color:#C9C9C9!important}', 6: '#view [data-action=whatif]{display:none!important}' };
const PERM = path.join(__dirname, 'permitidos.json'); const permitidos = fs.existsSync(PERM) && !APRENDER ? JSON.parse(fs.readFileSync(PERM, 'utf8')) : {};
const bolsa = L => { const m = {}; for (const x of L) m[x] = (m[x] || 0) + 1; return m; };
// El «·» que separa datos en una línea chica no es contenido: la capa lo quita cuando la línea se parte en dos renglones (depende del ancho). Para «perdido»
// se comparan los textos sin ese separador, en la v8, en la propuesta y en permitidos.json (14 nov, después de la revisión). Todo lo demás sigue exacto.
const sinPt = s => s.replace(/\s*·\s*/g, ' ').replace(/\s+/g, ' ').trim();
const normBolsa = m => { const o = {}; for (const [k, n] of Object.entries(m)) { const k2 = sinPt(k); if (/^\w+:$/.test(k2)) continue; o[k2] = (o[k2] || 0) + n; } for (const k of Object.keys(o)) if (!o[k]) delete o[k]; return o; };
function diff(a, b) { const A = bolsa(a), B = bolsa(b), d = {}; for (const k of new Set([...Object.keys(A), ...Object.keys(B)])) { const n = (B[k] || 0) - (A[k] || 0); if (n) d[k] = n; } return d; }
(async () => {
  await L.servir(); fs.mkdirSync(DC, { recursive: true }); fs.mkdirSync(path.join(__dirname, 'datos'), { recursive: true });
  const cola = []; for (const w of ANCHOS) for (const th of TEMAS) for (const st of ESTADOS) cola.push([w, th, st]);
  const res = [], fallas = [], aprendido = {};
  const br = await chromium.launch();
  async function hilo() {
    while (cola.length) { const [w, th, st] = cola.shift();
      const [ctx, pg] = await L.nuevo(br, w, 900); await E.capa(pg); if (FALLA) await pg.addStyleTag({ content: (SAB[FALLA] || '').split(',').map(x => 'html[data-reac] ' + x.trim()).join(',') }); // el sabotaje solo en las propuestas: la v8 de hoy es la referencia
      if (st === 'vacio') await E.vacio(pg, th); else await E.poner(pg, st, th);
      const caso = {}; for (const r of [null, ...PROP]) { await E.deudas(pg, r); await pg.waitForTimeout(r === 'camino' ? 700 : 300); caso[r || 'v8'] = await C.medirCaso(pg);
        if (r && CONTRASTE.includes(w)) { const h = await pg.evaluate(() => document.documentElement.scrollHeight); await pg.setViewportSize({ width: w, height: h }); await pg.waitForTimeout(250);
          const nm = `${r}-${st}-${w}-${th}`; const itx = await pg.evaluate(C.itemsTexto); if (r === 'camino') await pg.screenshot({ path: path.join(DC, `g-${nm}.png`) });
          // el fondo de cada renglón se lee de una captura con la letra transparente (como medir10.js); el color de la letra, del estilo
          const tr = await pg.addStyleTag({ content: '#view *{color:transparent!important;-webkit-text-fill-color:transparent!important;text-shadow:none!important}' }); await pg.waitForTimeout(100);
          await pg.screenshot({ path: path.join(DC, `c-${nm}.png`) }); fs.writeFileSync(path.join(DC, `c-${nm}.png.json`), JSON.stringify(itx)); await tr.evaluate(n => n.remove());
          if (r === 'camino') { fs.writeFileSync(path.join(DC, `g-${nm}.png.json`), JSON.stringify(await pg.evaluate(C.itemsGraficos))); }
          await pg.setViewportSize({ width: w, height: 900 }); await pg.waitForTimeout(200); } }
      const err = pg._err.slice(); await ctx.close();
      for (const r of PROP) { const c = caso[r], id = `${r} · ${st} · ${w} · ${th}`, d = normBolsa(diff(caso.v8.visibles, c.visibles)), k = r + '|' + st;
        const f = []; if (c.fuera.length) f.push(['fuera', c.fuera]); if (c.cortado.length) f.push(['cortado', c.cortado]); if (c.encimado.length || c.textoEncima.length) f.push(['encimado', c.encimado.concat(c.textoEncima)]);
        if (c.espacio.length) f.push(['espacio', c.espacio]); if (c.toque.length) f.push(['toque', c.toque]); if (err.length) f.push(['consola', err]);
        if (APRENDER) { aprendido[k] = aprendido[k] || d; }
        else { const P = normBolsa(permitidos[k] || {}); const malos = []; for (const x of new Set([...Object.keys(P), ...Object.keys(d)])) if ((P[x] || 0) !== (d[x] || 0)) malos.push(`${x}: esperado ${P[x] || 0}, hay ${d[x] || 0}`); if (malos.length) f.push(['perdido', malos]); }
        res.push({ id, r, st, w, th, reglas: Object.fromEntries(['fuera', 'cortado', 'encimado', 'textoEncima', 'espacio', 'toque'].map(x => [x, c[x].length])), largo: c.largo, cifras: c.cifras, v8: { largo: caso.v8.largo, cifras: caso.v8.cifras, espacio: caso.v8.espacio.length, textoEncima: caso.v8.textoEncima.length, toque: caso.v8.toque.length, fuera: caso.v8.fuera.length }, fallas: f });
        if (f.length) fallas.push([id, f]); }
      process.stdout.write('.');
    }
  }
  await Promise.all(Array.from({ length: HILOS }, hilo)); await br.close(); L.cerrar(); console.log();
  if (APRENDER) { const viejo = fs.existsSync(PERM) ? JSON.parse(fs.readFileSync(PERM, 'utf8')) : {}; fs.writeFileSync(PERM, JSON.stringify({ ...viejo, ...aprendido }, null, 1)); console.log('permitidos.json escrito:', Object.keys(aprendido).length, 'claves'); }
  fs.writeFileSync(path.join(__dirname, 'datos', FALLA ? `medir-falla${FALLA}.json` : 'medir.json'), JSON.stringify(res, null, 1));
  // reglas, «X de Y» por regla
  const R = ['fuera', 'cortado', 'encimado', 'espacio', 'toque', 'perdido', 'consola'];
  for (const x of R) { const mal = res.filter(c => c.fallas.some(f => f[0] === x)).length; console.log(`${x.padEnd(9)} ${res.length - mal} de ${res.length}`); }
  // contraste (texto 4,5:1 / grande 3:1; gráficos 3:1)
  let malC = 0, totC = 0, malG = 0, totG = 0;
  try { const o = execSync(`python3 ${path.join(__dirname, 'contraste8.py')} ${DC}`, { cwd: __dirname, maxBuffer: 1 << 26 }).toString(); const j = JSON.parse(fs.readFileSync(path.join(DC, 'contraste8.json'), 'utf8'));
    for (const [k, v] of Object.entries(j.texto)) { totC++; if (v.noPasan.length) { malC++; fallas.push(['contraste ' + k, [['contraste', v.noPasan.map(m => `«${m.t}» ${m.ratio} (mín ${m.minimo}) ${m.texto}/${m.fondo}`)]]]); } } } catch (e) { console.log('contraste8.py falló', String(e).slice(0, 300)); malC++; }
  try { execSync(`python3 ${path.join(__dirname, 'graficos.py')} ${DC}`, { cwd: __dirname }); const j = JSON.parse(fs.readFileSync(path.join(DC, 'graficos.json'), 'utf8'));
    for (const [k, v] of Object.entries(j)) { totG++; const no = v.filter(g => !g.pasa); if (no.length) { malG++; fallas.push(['gráficos ' + k, [['gráficos', no.map(g => `${g.que} ${g.ratio}`)]]]); } } } catch (e) { console.log('graficos.py falló', String(e).slice(0, 300)); malG++; }
  console.log(`contraste ${totC - malC} de ${totC}`); console.log(`gráficos ${totG - malG} de ${totG}`);
  if (fallas.length) { console.log('\nFALLAS (primeras 40):'); for (const [id, f] of fallas.slice(0, 40)) console.log(id, JSON.stringify(f).slice(0, 700)); process.exitCode = 1; } else console.log('\nTODO PASA');
})();
