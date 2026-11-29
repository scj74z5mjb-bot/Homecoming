// spec 6v8.90 (B032, K157; 6v8.1 fila 22 punto 3): en «Agregué a mi ahorro» y «Usé mi ahorro» el monto (#fAmt) va como el de
// «Anotar un pago extra» (#xAmt): misma letra, 700, 28 px, cifras tabulares, y su rótulo en mayúscula 600 12 px en la tinta suave.
// Por la pantalla: Progreso › «Agregué» / «Usé» con el toque de la persona; compara con #xAmt abierto en la misma app.
// También: el campo sigue de 52 px y dentro de la pantalla, el símbolo de la moneda (capa 66) con la letra del campo y antes del número
// escrito, el texto del rótulo es el de siempre (t('f_amount')); control: el campo de lo básico (eEss) sigue a 17 px.
// ES y EN, 440 de día y 320 de noche, colones y dólares. Datos de la galería, reloj 11 nov 2026. Sale con 1 si algo falla.
// MUTANTE=1 quita la regla del monto; MUTANTE=2 quita la del rótulo. Los dos fallan.
const { chromium } = require('playwright');
const fs = require('fs'), os = require('os'), path = require('path');
const G = path.join(__dirname, '../galeria-v8/'); const C = require(G + 'comun.cjs');
const dat = n => { const d = JSON.parse(fs.readFileSync(G + 'datos/' + n + '.json', 'utf8')); return d.S || d; };
const MUTSRC = { 1: ['#sheet #sheetBody #fAmt{font:700 28px/32px var(--cr-num);letter-spacing:-.02em;font-variant-numeric:tabular-nums}', ''],
  2: ['#sheet #sheetBody label[for=fAmt]{font:600 12px/16px var(--cr-ui);letter-spacing:.08em;text-transform:uppercase;color:var(--cr-muted)}', ''] };
let APP = C.APP; const M = process.env.MUTANTE;
if (M && MUTSRC[M]) {
  let src = fs.readFileSync(APP, 'utf8'); const [a, b] = MUTSRC[M];
  if (src.split(a).length !== 2) { console.error('el texto del mutante no aparece una sola vez'); process.exit(2); }
  src = src.replace(a, b);
  const dir = fs.mkdtempSync(path.join(process.env.HC_SCRATCH || os.tmpdir(), 'b032-')), orig = path.dirname(APP);
  for (const f of fs.readdirSync(orig)) if (f !== 'index.html') fs.symlinkSync(path.join(orig, f), path.join(dir, f));
  fs.writeFileSync(path.join(dir, 'index.html'), src); APP = path.join(dir, 'index.html');
}
if (M) console.log('MUTANTE ' + M);
let bien = 0, total = 0; const malos = [];
const ok = (c, n, d) => { total++; if (c) bien++; else malos.push({ n, d }); };

async function abrir(br, datos, lang, tema, ancho) {
  const S0 = JSON.parse(JSON.stringify(datos)); S0.lang = lang;
  const ctx = await br.newContext({ viewport: { width: ancho, height: 900 }, locale: 'es-CR', timezoneId: 'America/Costa_Rica', serviceWorkers: 'block', reducedMotion: 'reduce' });
  await ctx.addInitScript(({ key, val }) => { if (!sessionStorage.getItem('__b032')) { sessionStorage.setItem('__b032', '1'); try { localStorage.clear(); localStorage.setItem(key, val); } catch (e) {} } }, { key: C.KEY, val: JSON.stringify(S0) });
  const pg = await ctx.newPage(); pg._err = [];
  pg.on('pageerror', e => pg._err.push(String(e).slice(0, 200)));
  await pg.clock.setFixedTime(new Date(C.RELOJ));
  await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof render === 'function'); await pg.waitForTimeout(900);
  await pg.evaluate(th => { S.theme = th; applyTheme(); render(true); }, tema); await pg.waitForTimeout(300);
  return pg;
}
const medir = (pg, id) => pg.evaluate(id => {
  const i = document.getElementById(id); if (!i) return null; const cs = getComputedStyle(i), r = i.getBoundingClientRect();
  const l = document.querySelector(`#sheet label[for=${id}]`), lc = l && getComputedStyle(l);
  const s = i.closest('.mn-amt') && i.closest('.mn-amt').querySelector('.mn-sym'), sc = s && getComputedStyle(s);
  return { fam: cs.fontFamily, fw: cs.fontWeight, fs: cs.fontSize, tab: cs.fontVariantNumeric, h: Math.round(r.height), izq: r.left, der: r.right, vw: innerWidth,
    rot: l ? { txt: l.textContent.trim(), tt: lc.textTransform, fs: lc.fontSize, fw: lc.fontWeight, col: lc.color, vis: l.innerText.trim() } : null,
    sym: s ? { fs: sc.fontSize, fw: sc.fontWeight, fam: sc.fontFamily, der: s.getBoundingClientRect().right, txt: s.textContent } : null };
}, id);
const cerrar = pg => pg.evaluate(() => { if (typeof closeSheet === 'function') closeSheet(); }).then(() => pg.waitForTimeout(500));

(async () => {
  const br = await chromium.launch({ executablePath: process.env.CHROME });
  for (const [lang, tema, ancho] of [['es', 'light', 440], ['en', 'light', 440], ['es', 'dark', 320], ['en', 'dark', 320]]) for (const est of ['base', 'dolares']) {
    const nm = `${lang}/${tema}/${ancho} ${est}`;
    const pg = await abrir(br, dat(est), lang, tema, ancho);
    // la referencia: «Anotar un pago extra»
    await pg.evaluate(() => shExtra()); await pg.waitForTimeout(600);
    const X = await medir(pg, 'xAmt'); await cerrar(pg);
    ok(X && X.fs === '28px' && X.fw === '700', nm + ': referencia, #xAmt a 28/700', X);
    await pg.evaluate(() => { const n = document.querySelector('nav [data-action=tab][data-tab=progress]'); if (n) n.click(); }); await pg.waitForTimeout(600);
    for (const k of ['add', 'use']) {
      const b = pg.locator(`#view [data-action=fund][data-k=${k}]`).first();
      if (!await b.count()) { ok(false, nm + ` ${k}: el botón está en Progreso`, null); continue; }
      await b.scrollIntoViewIfNeeded(); await b.click(); await pg.waitForTimeout(700);
      const F = await medir(pg, 'fAmt'), f0 = await pg.evaluate(() => t('f_amount'));
      ok(F && F.fs === X.fs && F.fw === X.fw && F.fam === X.fam && F.tab === X.tab, nm + ` ${k}: el monto con la letra, el peso y el tamaño de #xAmt`, { F, X });
      ok(F && F.h === 52, nm + ` ${k}: el campo sigue de 52 px`, F && F.h);
      ok(F && F.izq >= 0 && F.der <= F.vw + .5, nm + ` ${k}: el campo dentro de la pantalla`, F);
      ok(F && F.rot && F.rot.txt === f0 && F.rot.tt === 'uppercase' && F.rot.vis === f0.toUpperCase(), nm + ` ${k}: el rótulo es «${f0}» en mayúscula por estilo`, F && F.rot);
      ok(F && F.rot && X && F.rot.fs === '12px' && F.rot.fw === '600', nm + ` ${k}: el rótulo a 600 12 px`, F && F.rot);
      ok(F && F.sym && F.sym.fs === F.fs && F.sym.fw === F.fw && F.sym.txt === (est === 'dolares' ? '$' : '₡'), nm + ` ${k}: el símbolo con la letra del campo`, F && F.sym);
      await pg.locator('#fAmt').fill('12345'); await pg.waitForTimeout(200);
      const pos = await pg.evaluate(() => { const i = document.getElementById('fAmt'), s = i.closest('.mn-amt') && i.closest('.mn-amt').querySelector('.mn-sym'); return s ? { sym: s.getBoundingClientRect().right, pad: i.getBoundingClientRect().left + parseFloat(getComputedStyle(i).paddingLeft) } : null; });
      ok(pos && pos.sym <= pos.pad + .5, nm + ` ${k}: el símbolo antes del número escrito`, pos);
      await cerrar(pg);
    }
    // control: lo básico sigue a 17
    await pg.evaluate(() => { if (typeof shEss === 'function') shEss(); }); await pg.waitForTimeout(600);
    const E = await medir(pg, 'eEss'); await cerrar(pg);
    ok(!!E && E.fs === '17px', nm + ': control, el campo de lo básico sigue a 17 px', E);
    ok(pg._err.length === 0, nm + ': sin errores', pg._err);
    await pg.context().close();
  }
  await br.close();
  malos.forEach(m => console.log('FALLA', m.n, JSON.stringify(m.d).slice(0, 400)));
  console.log(`${bien} de ${total}${malos.length ? ' · ' + malos.length + ' fallas' : ''}`);
  process.exitCode = bien === total ? 0 : 1;
})();
