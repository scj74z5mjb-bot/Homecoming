// «Anotar en la barra» · encargo 2: variantes del círculo. Sale con 1 si algo falla en una variante que se mide para pasar.
// Variantes: albaricoque (lo del encargo 1, referencia) · aro (data-lugar-aro=si) · tinta (data-lugar-circulo=tinta) · tinta-dia (tinta de día, albaricoque de noche).
//  1. Contraste (contraste8.py, peor píxel), en Hoy, estado normal, español, 9 anchos × día y noche: el círculo (o su aro) contra la barra y el dibujo contra el círculo, ≥ 3:1.
//  2. Variante tinta, a 320, 390 y 440, día y noche, en las 4 pestañas: espacio en la barra (espacio-lib, 8 px) y toques ≥ 44 en la barra.
//  3. Capturas: barra-tinta-<pestaña>-<ancho>-<dia|noche>.png (440 y 320), barra-tinta-hoy-fila-440-…, barra-aro-hoy|tu-plata-440-… (alto completo).
// NOCAP=1 → sin capturas (encargo 4: solo se vuelve a medir).
// Uso: HC_PUERTO=8130 bash ./con-servidor-p.sh node tanda3/anotar-lugar/circulo.js     FALLA=1 → el dibujo de «tinta» en --cr-muted (para verla fallar; sin capturas)
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'); const { execFileSync } = require('child_process');
const C = require('./comun'); const { pegados } = require(path.join(C.D, 'espacio-lib'));
const FALLA = !!process.env.FALLA; const TMP = path.join(process.env.HC_SCRATCH, 'anotar-lugar-tmp', FALLA ? 'circulo-falla' : 'circulo'); fs.rmSync(TMP, { recursive: true, force: true }); fs.mkdirSync(TMP, { recursive: true });
const O = path.join(__dirname, 'capturas'); const TN = th => th === 'light' ? 'dia' : 'noche';
const VARS = FALLA ? { tinta: { circulo: 'tinta', fallaJs: "document.head.insertAdjacentHTML('beforeend','<style>html[data-lugar] nav.tabs .lg-anotar .lg-circ{color:var(--cr-muted)!important}</style>')" } }
  : { albaricoque: {}, aro: { aro: true }, tinta: { circulo: 'tinta' }, 'tinta-dia': { circulo: 'tinta-dia' } };
const puntos = aro => { const c = document.querySelector('nav .lg-circ'); if (!c) return []; const r = c.getBoundingClientRect(), s = c.querySelector('svg').getBoundingClientRect(); const cx = r.left + r.width / 2, cy = r.top + r.height / 2, R = r.width / 2;
  const k = s.width / 24, P = (x, y) => [s.left + x * k, s.top + y * k]; const e = aro ? -0.75 : 2.5;
  return [{ que: 'circulo', pts: [{ trazo: [cx - R + e, cy], afuera: [cx - R - 4, cy], hueco: [cx + R + 4, cy] }, { trazo: [cx + R - e, cy], afuera: [cx + R + 4, cy], hueco: [cx - R - 4, cy] }, { trazo: [cx, cy - R + e], afuera: [cx, cy - R - 3], hueco: [cx, cy - R - 3] }] },
    { que: 'dibujo', pts: [[12, 3.5], [12, 20.5], [3.5, 12], [20.5, 12], [12, 12], [10, 12], [12, 10]].map(([x, y]) => ({ trazo: P(x, y), afuera: P(12, -4), hueco: P(-4, 12) })) }]; };
const toques44 = () => [...document.querySelectorAll('nav.tabs #nav>*')].map(el => { const r = el.getBoundingClientRect(); return { t: el.innerText.replace(/\s+/g, ' ').trim(), w: Math.round(r.width * 10) / 10, h: Math.round(r.height * 10) / 10 }; }).filter(x => x.w < 44 || x.h < 44);
async function entera(pg, archivo) { const vp = pg.viewportSize(); const H = await pg.evaluate(() => document.documentElement.scrollHeight);
  if (H > vp.height) { await pg.setViewportSize({ width: vp.width, height: Math.min(H, 8000) }); await pg.evaluate(() => dispatchEvent(new Event('resize'))); await pg.waitForTimeout(500); }
  await pg.screenshot({ path: path.join(O, archivo) }); await pg.setViewportSize(vp); await pg.waitForTimeout(300); }
(async () => { const br = await chromium.launch(); const fallas = [], esp = {}; let nCap = 0;
  for (const [vn, o] of Object.entries(VARS)) for (const th of ['light', 'dark']) {
    const [ctx, pg] = await C.abrir(br, 390, 844, th, 'barra', 'normal', o);
    for (const [w, h] of C.ANCHOS) { await pg.setViewportSize({ width: w, height: h }); await pg.evaluate(() => render()); await pg.waitForTimeout(500); await C.pestana(pg, 'today');
      const k = `${vn}-${TN(th)}-${w}`; const g = await pg.evaluate(puntos, vn === 'aro'); await pg.screenshot({ path: path.join(TMP, `g-${k}.png`) }); fs.writeFileSync(path.join(TMP, `g-${k}.png.json`), JSON.stringify({ w, graficos: g }));
      if (vn === 'tinta' && [320, 390, 440].includes(w)) for (const tb of C.PESTANAS) { await C.pestana(pg, tb); const e = (await pg.evaluate(pegados, { raiz: 'nav.tabs', min: 8 })).pares; const t = await pg.evaluate(toques44); const kk = `${k}-${C.PNOM[tb]}`; esp[kk] = { espacio: e.length, toques: t.length };
        if (e.length) fallas.push(`${kk}: espacio en la barra ${JSON.stringify(e.map(p => `${p.a} | ${p.b} ${p.px} px ${p.clase}`))}`); if (t.length) fallas.push(`${kk}: toque menor de 44 ${JSON.stringify(t)}`); } }
    if (!FALLA && !process.env.NOCAP) { await pg.setViewportSize({ width: 440, height: 956 }); await pg.evaluate(() => render()); await pg.waitForTimeout(500);
      const caps = vn === 'tinta' ? [[440, 956], [320, 568]] : vn === 'aro' ? [[440, 956]] : [];
      for (const [w, h] of caps) { await pg.setViewportSize({ width: w, height: h }); await pg.evaluate(() => render()); await pg.waitForTimeout(500);
        for (const tb of (vn === 'aro' ? ['today', 'savings'] : C.PESTANAS)) { await C.pestana(pg, tb); await entera(pg, `barra-${vn}-${C.PNOM[tb]}-${w}-${TN(th)}.png`); nCap++; } }
      if (vn === 'tinta') { await pg.setViewportSize({ width: 440, height: 956 }); await pg.evaluate(() => { document.documentElement.dataset.lugarHoy = 'fila'; render(); }); await pg.waitForTimeout(700); await C.pestana(pg, 'today'); await entera(pg, `barra-tinta-hoy-fila-440-${TN(th)}.png`); nCap++; } }
    if (pg._err.length) fallas.push(`${vn}-${TN(th)}: errores de consola ${JSON.stringify(pg._err)}`); await ctx.close(); }
  await br.close();
  execFileSync('python3', [path.join(C.D, 'contraste8.py'), TMP], { encoding: 'utf8' }); const cj = JSON.parse(fs.readFileSync(path.join(TMP, 'contraste8.json'), 'utf8'));
  const res = {}; for (const [k, g] of Object.entries(cj.graficos)) { const vn = k.replace(/-(dia|noche)-\d+$/, ''); const r = res[vn] || (res[vn] = { n: 0, ok: 0, peor: {} });
    for (const x of g) { if (x.ratio == null) continue; r.n++; if (x.pasa) r.ok++; const z = x.que + (k.includes('-dia-') ? ' de día' : ' de noche'); if (!r.peor[z] || x.ratio < r.peor[z].ratio) r.peor[z] = { ratio: x.ratio, color: x.color, fondo: x.fondo, caso: k };
      if (!x.pasa && vn !== 'albaricoque') fallas.push(`${k}: ${x.que} ${x.ratio}:1 (mín 3) ${x.color} sobre ${x.fondo}`); } }
  for (const [vn, r] of Object.entries(res)) console.log(`${vn.padEnd(12)} ${r.ok} de ${r.n} ≥ 3:1 · peor ${Object.entries(r.peor).map(([z, p]) => `${z} ${p.ratio}:1 (${p.color}/${p.fondo})`).join(' · ')}`);
  const ne = Object.keys(esp).length; console.log(`tinta · espacio y toques en la barra: ${Object.values(esp).filter(x => !x.espacio && !x.toques).length} de ${ne} sin falla · capturas ${nCap}`);
  fs.writeFileSync(path.join(__dirname, 'datos', FALLA ? 'circulo-falla.json' : 'circulo.json'), JSON.stringify({ fallas, contraste: res, espacio: esp }, null, 1));
  if (fallas.length) { console.log(`\nFALLA: ${fallas.length}\n` + fallas.slice(0, 30).join('\n')); process.exit(1); } console.log('\nPASA (albaricoque se mide solo como referencia)');
})();
