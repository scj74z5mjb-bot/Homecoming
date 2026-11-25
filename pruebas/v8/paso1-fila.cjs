// spec 6v8.81 (punto 6 de la revisión de la v8; Wil 25 nov 01:18:51Z «el 390 me parece bien» y toque «Dos hojas» 02:36:51Z): paso 1 de Armá tu plan.
// Capa v8/js/99e-paso1-fila.js. La escribió quien construye, desde las maquetas de Diseño (puntos-456/ancho/maqueta/m6w.cjs y tasa-hoja/maqueta/hoja.cjs).
// Cómo mide: por los toques (Deudas › el botón de Armá tu plan; «Siguiente» hasta el paso 1; el tipo; la casilla; «¿Dónde la encuentro?»; «Entendido»;
// el botón del tema). Cada pantalla se lee con la capa prendida y apagada (window.__v8Paso1 = false) en la misma página.
// Reglas: desde 390 px el saldo y la tasa en una fila (misma altura abajo ±1, 12 px entre ellos ±1, mismo ancho ±1), la página más corta, los mismos
// textos; con menos de 390 y con compra a cuotas, todo en el mismo lugar que apagada; nada fuera de la pantalla ni encimado; el aviso de un dato que falta a
// 8 px (±1) debajo de su campo, en su columna y encima de sus ayudas; sin la pista de «No la sé» en la pantalla; marcar la casilla con un toque abre la hoja
// «No la sé» con la frase y la tasa de wizUnkRate() y «Entendido», que cierra y deja lo escrito y la marca; quitar la marca no abre nada; cambiar el tema
// con la casilla marcada no abre la hoja; «¿Dónde la encuentro?» abre su hoja y el texto no se abre en la pantalla; la deuda guardada con «No la sé» es igual
// a la de la capa apagada; el botón de cada hoja se ve entero; sin errores de consola.
// Uso (desde pruebas/): NODE_PATH=$(npm root -g) CHROME=… node v8/paso1-fila.cjs   (ANCHOS=390,320 · MUTANTE=1…8 tiene que fallar). Sale con 1 si algo falla.
const path = require('path'), fs = require('fs'), os = require('os');
const MUT = process.env.MUTANTE ? +process.env.MUTANTE : 0;
const MUTANTES = {
  1: ['la capa apagada', 'window.__v8Paso1 = window.__v8Paso1 !== false;', 'window.__v8Paso1 = false;'],
  2: ['la fila desde 412', '@media (min-width:390px){\n  :root:not([data-paso1-no]) #v8Par{', '@media (min-width:412px){\n  :root:not([data-paso1-no]) #v8Par{'],
  3: ['la hoja también con el change de la app', "u.id !== 'wUnk' || !u.checked || !e.isTrusted) return;", "u.id !== 'wUnk' || !u.checked) return;"],
  4: ['la hoja también al quitar la marca', "u.id !== 'wUnk' || !u.checked || !e.isTrusted) return;", "u.id !== 'wUnk' || !e.isTrusted) return;"],
  5: ['la pista en la pantalla', ':root:not([data-paso1-no]) #wUnkH{display:none!important}', ''],
  6: ['el aviso debajo de las ayudas', '#v8Par>div>.p199-bajo{grid-row:3;', '#v8Par>div>.p199-bajo{grid-row:5;'],
  8: ['el aviso de una columna mueve la otra', "if (w.classList.contains('v8-pie-arriba') !== arriba) w.classList.toggle('v8-pie-arriba', arriba);", ''],
  7: ["20 px entre los campos", "column-gap:12px;row-gap:0;align-items:end", "column-gap:20px;row-gap:0;align-items:end"],
};
if (MUT) {
  const M = MUTANTES[MUT]; if (!M) { console.error('MUTANTE ' + MUT + ' no existe'); process.exit(2); }
  const src = path.join(__dirname, '..', '..', 'app', 'index.html'), txt = fs.readFileSync(src, 'utf8'), n = txt.split(M[1]).length - 1;
  if (n !== 1) { console.error('MUTANTE ' + MUT + ': el texto aparece ' + n + ' veces'); process.exit(2); }
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'p6mut')); for (const f of fs.readdirSync(path.dirname(src))) if (f !== 'index.html') try { fs.symlinkSync(path.join(path.dirname(src), f), path.join(dir, f)); } catch (e) {}
  fs.writeFileSync(path.join(dir, 'index.html'), txt.replace(M[1], M[2])); process.env.APP = path.join(dir, 'index.html'); console.log('MUTANTE ' + MUT + ': ' + M[0]);
}
const { chromium } = require('playwright');
const C = require(path.join(__dirname, '..', 'galeria-v8', 'comun.cjs'));
const datos = n => JSON.parse(fs.readFileSync(path.join(__dirname, '..', 'galeria-v8', 'datos', n + '.json'), 'utf8')).S;
const ALTO = { 320: 568, 360: 780, 389: 844, 390: 844, 402: 874, 414: 896, 440: 956 };
const ANCHOS = process.env.ANCHOS ? process.env.ANCHOS.split(',').map(Number) : [320, 360, 389, 390, 402, 414, 440];
const GRUPOS = []; for (const w of ANCHOS) { GRUPOS.push(['sin-datos', 'dark', w]); if (w === 390 || w === 440) GRUPOS.push(['sin-datos', 'light', w], ['ingles', 'dark', w]); if (w === 320) GRUPOS.push(['ingles', 'light', w]); }
let fallas = 0, total = 0; const ok = (c, m) => { total++; if (!c) { fallas++; if (fallas <= 80) console.log('FALLA ' + m); } };
const MEDIR = () => {
  const R = x => { if (!x || !x.checkVisibility()) return null; const q = x.getBoundingClientRect(); return { l: q.left, t: q.top + scrollY, r: q.right, b: q.bottom + scrollY, w: q.width, h: q.height }; };
  const v = document.querySelector('#view section.wiz') || document.getElementById('view');
  const els = [...v.querySelectorAll('label, input:not([type=checkbox]), select, p.hint, .onb-err, button, details > summary, .seg, h1, p.lead')].filter(x => x.checkVisibility() && x.getBoundingClientRect().height > 0);
  const it = els.map(x => ({ e: x, r: R(x), t: (x.id ? '#' + x.id + ' ' : '') + x.tagName + ' ' + (x.innerText || '').trim().slice(0, 30) })), enc = [];
  for (let i = 0; i < it.length; i++) for (let j = i + 1; j < it.length; j++) { const a = it[i], b = it[j]; if (a.e.contains(b.e) || b.e.contains(a.e)) continue;
    const ox = Math.min(a.r.r, b.r.r) - Math.max(a.r.l, b.r.l), oy = Math.min(a.r.b, b.r.b) - Math.max(a.r.t, b.r.t); if (ox > 1 && oy > 1) enc.push(a.t + ' × ' + b.t); }
  const amt = document.getElementById('wBal') ? (document.getElementById('wBal').closest('.mn-amt') || document.getElementById('wBal')) : null;
  const err = document.getElementById('wErr');
  return { paso: typeof wiz !== 'undefined' && wiz ? wiz.step : null, vw: innerWidth, sw: document.documentElement.scrollWidth, alto: document.documentElement.scrollHeight,
    bal: R(amt), apr: R(document.getElementById('wApr')), min: R(document.getElementById('wMin')), due: R(document.getElementById('wDue')), left: R(document.getElementById('wLeft')),
    balL: R(document.querySelector('label[for=wBal]')), aprL: R(document.querySelector('label[for=wApr]')),
    ayudasBal: [...(document.getElementById('wBalWrap') || document.body).querySelectorAll('p.hint')].map(R).filter(Boolean),
    casilla: R(document.querySelector('#wAprWrap label.wz-check')), pista: R(document.getElementById('wUnkH')), ayudaAbierta: !!(document.querySelector('#view details.wz-help') || {}).open,
    err: err && err.checkVisibility() ? { txt: err.innerText.trim(), r: R(err) } : null, fuera: it.filter(x => x.r.l < -.5 || x.r.r > innerWidth + .5).map(x => x.t), enc,
    textos: els.map(x => (x.innerText || '').trim()).filter(Boolean).sort().join('|'), hoja: !!document.querySelector('#sheet.open') };
};
const HOJA = () => { const s = document.querySelector('#sheet.open'); if (!s) return null; const b = s.querySelector('[data-action=close]'), q = b ? b.getBoundingClientRect() : null;
  return { h3: (s.querySelector('h3') || {}).innerText || '', ps: [...s.querySelectorAll('#sheetBody p')].map(p => p.innerText.trim()), btn: b ? b.innerText.trim() : null, entero: !!q && q.top >= 0 && q.bottom <= innerHeight + .5 }; };
const prender = async (pg, si) => { await pg.evaluate(s => { window.__v8Paso1 = s; window.__v8Paso1Aplicar(); }, si); await pg.waitForTimeout(250); };
const cerca = (a, b, t = 1) => a != null && b != null && Math.abs(a - b) <= t;
const igualR = (a, b) => (!a && !b) || (a && b && ['l', 't', 'w', 'h'].every(k => cerca(a[k], b[k], .5)));

(async () => {
  const br = await chromium.launch({ executablePath: process.env.CHROME || undefined });
  for (const [dn, tema, w] of GRUPOS) {
    const S = datos(dn), et = `${dn} ${tema} ${w}`;
    const pg = await C.abrir(br, { datos: S, tema });
    try { await pg.setViewportSize({ width: w, height: ALTO[w] });
    const L = await pg.evaluate(() => I18N[S.lang]);
    // al paso 1 por los toques
    await C.reiniciar(pg, 'debts'); await pg.waitForTimeout(400);
    const porToque = await pg.evaluate(() => { const b = [...document.querySelectorAll('#view [data-action=wiz-open]')].find(x => x.checkVisibility()); if (b) { b.click(); return true; } wizOpen(); return false; });
    await pg.waitForTimeout(900); if (await pg.evaluate(() => wiz && wiz.step === 0)) { await pg.click('#view [data-action=wiz-next]'); await pg.waitForTimeout(1500); }
    ok(await pg.evaluate(() => wiz && wiz.step === 1), `${et}: llega al paso 1 ${porToque ? 'por los toques' : '(sin botón visible: wizOpen())'}`);
    const fila = w >= 390; let base = null; // sin aviso, con tarjeta: dónde queda lo de debajo de cada campo
    // A · la pantalla vacía, tarjeta
    const tipos = [['card', 'tarjeta'], ['loan', 'préstamo'], ['cuotas', 'compra a cuotas']];
    for (const [ty, nom] of tipos) {
      await pg.click(`#view [data-action=wiz-type][data-v=${ty}]`); await pg.waitForTimeout(350);
      const on = await pg.evaluate(MEDIR); await prender(pg, false); const off = await pg.evaluate(MEDIR); await prender(pg, true);
      const e2 = `${et} ${nom}`;
      ok(on.fuera.length === 0 && on.sw <= on.vw, `${e2}: nada fuera de la pantalla (${on.fuera.join(', ')})`);
      ok(on.enc.length === 0, `${e2}: nada encimado (${on.enc.slice(0, 3).join(' · ')})`);
      ok(on.textos === off.textos, `${e2}: los mismos textos que con la capa apagada`);
      ok(!on.pista, `${e2}: sin la pista de «No la sé» en la pantalla`);
      if (ty === 'cuotas' || !fila) {
        for (const k of ['bal', 'apr', 'min', 'due', 'left']) ok(igualR(on[k], off[k]), `${e2}: ${k} en el mismo lugar que apagada (${JSON.stringify(on[k])} vs ${JSON.stringify(off[k])})`);
        ok(cerca(on.alto, off.alto, .5), `${e2}: la página mide lo mismo (${on.alto} vs ${off.alto})`);
      } else {
        ok(on.bal && on.apr && cerca(on.bal.b, on.apr.b), `${e2}: el saldo y la tasa alineados abajo (${on.bal && on.bal.b} y ${on.apr && on.apr.b})`);
        ok(on.bal && on.apr && cerca(on.apr.l - on.bal.r, 12), `${e2}: 12 px entre los campos (${on.bal && on.apr && on.apr.l - on.bal.r})`);
        ok(on.bal && on.apr && cerca(on.bal.w, on.apr.w), `${e2}: los dos campos del mismo ancho (${on.bal && on.bal.w}, ${on.apr && on.apr.w})`);
        ok(on.balL && on.aprL && on.balL.b <= on.bal.t + .5 && on.aprL.b <= on.apr.t + .5, `${e2}: cada rótulo encima de su campo`);
        ok(on.ayudasBal.every(a => a.t >= on.bal.b && a.r <= on.bal.r + .5), `${e2}: las ayudas del saldo debajo del campo, en su columna`);
        ok(on.casilla && on.casilla.t >= on.apr.b && on.casilla.l >= on.apr.l - .5, `${e2}: «No la sé» debajo de la tasa, en su columna`);
        ok(on.alto < off.alto - 50, `${e2}: la página más corta (${on.alto} contra ${off.alto})`);
        if (ty === 'card' && on.ayudasBal[0] && on.casilla) base = { bal: on.ayudasBal[0].t - on.bal.b, apr: on.casilla.t - on.apr.b };
      }
    }
    await pg.click('#view [data-action=wiz-type][data-v=card]'); await pg.waitForTimeout(350);
    // B · el aviso de un dato que falta (6v8.66): «Falta cuánto debés.» y el de la tasa
    const avisos = [['wz_err_bal', 'bal', async () => {}], ['wz_err_rate', 'apr', async () => { await pg.fill('#wName', 'Tarjeta prueba'); await pg.fill('#wBal', '350000'); }]];
    for (const [k, campo, antes] of avisos) {
      await antes(); await pg.waitForTimeout(750); await pg.click('#view [data-action=wiz-add]'); await pg.waitForTimeout(500);
      const m = await pg.evaluate(MEDIR), e2 = `${et} aviso ${k}`;
      ok(m.err && m.err.txt === L[k], `${e2}: sale «${m.err && m.err.txt}»`);
      if (m.err && m[campo]) {
        ok(cerca(m.err.r.t - m[campo].b, 8), `${e2}: a ${Math.round(m.err.r.t - m[campo].b)} px debajo de su campo (8)`);
        if (fila) { ok(m.err.r.l >= m[campo].l - .5 && m.err.r.l <= m[campo].l + 1, `${e2}: en la columna de su campo`);
          if (campo === 'bal') ok(m.ayudasBal.every(a => a.t >= m.err.r.b - .5), `${e2}: encima de las ayudas del saldo`);
          if (campo === 'apr') ok(m.casilla && m.casilla.t >= m.err.r.b - .5, `${e2}: encima de «No la sé»`);
          // la otra columna no se mueve con el aviso
          const otra = campo === 'bal' ? (m.casilla && m.apr ? m.casilla.t - m.apr.b : null) : (m.ayudasBal[0] && m.bal ? m.ayudasBal[0].t - m.bal.b : null), ref = base && (campo === 'bal' ? base.apr : base.bal);
          ok(cerca(otra, ref), `${e2}: lo de debajo del otro campo queda donde estaba sin aviso (${otra} contra ${ref})`); }
      }
      ok(m.enc.length === 0 && m.fuera.length === 0, `${e2}: nada encimado ni fuera (${m.enc.slice(0, 2).join(' · ')} ${m.fuera.join(', ')})`);
    }
    // C · «No la sé»: con el toque abre la hoja
    const tasa = await pg.evaluate(() => String(wizUnkRate()));
    await pg.click('#wAprWrap label.wz-check'); await pg.waitForTimeout(800);
    const h = await pg.evaluate(HOJA);
    ok(h && h.h3 === L.wz_rate_unknown, `${et}: marcar «No la sé» abre la hoja «${h && h.h3}»`);
    ok(h && h.ps.length === 1 && h.ps[0] === L.wz_rate_unknown_h.replace('{rate}', tasa), `${et}: la hoja dice la frase con ${tasa}% (${h && JSON.stringify(h.ps)})`);
    ok(h && h.btn === L.sheet_ok && h.entero, `${et}: «${h && h.btn}» se ve entero`);
    await pg.click('#sheet.open [data-action=close]'); await pg.waitForTimeout(800);
    let m = await pg.evaluate(MEDIR);
    ok(!m.hoja && m.paso === 1, `${et}: «Entendido» cierra y queda el paso 1`);
    ok(await pg.evaluate(() => document.getElementById('wUnk').checked && document.getElementById('wApr').disabled && document.getElementById('wName').value === 'Tarjeta prueba' && num('wBal') === 350000), `${et}: lo escrito y la marca siguen`);
    ok(!m.pista && m.enc.length === 0, `${et}: con la marca, sin la pista y nada encimado`);
    await pg.click('#wAprWrap label.wz-check'); await pg.waitForTimeout(700);
    ok(!(await pg.evaluate(HOJA)), `${et}: quitar la marca no abre nada`);
    await pg.click('#wAprWrap label.wz-check'); await pg.waitForTimeout(700); ok(!!(await pg.evaluate(HOJA)), `${et}: marcar otra vez abre la hoja otra vez`);
    await pg.click('#sheet.open [data-action=close]'); await pg.waitForTimeout(800);
    // el tema con la casilla marcada: la app dibuja el paso otra vez y manda su propio change
    const temaBtn = await pg.$('[data-action=theme]');
    if (temaBtn && await temaBtn.isVisible()) { await temaBtn.click(); await pg.waitForTimeout(900); ok(!(await pg.evaluate(HOJA)) && await pg.evaluate(() => document.getElementById('wUnk').checked), `${et}: cambiar el tema con la marca no abre la hoja`); await temaBtn.click(); await pg.waitForTimeout(900); }
    else { await pg.evaluate(() => { S.theme = S.theme === 'dark' ? 'light' : 'dark'; applyTheme(); render(); }); await pg.waitForTimeout(900); ok(!(await pg.evaluate(HOJA)), `${et}: dibujar el paso otra vez con la marca no abre la hoja (sin botón de tema: render())`); await pg.evaluate(t0 => { S.theme = t0; applyTheme(); render(); }, tema); await pg.waitForTimeout(700); }
    // D · «¿Dónde la encuentro?»
    await pg.click('#view details.wz-help > summary'); await pg.waitForTimeout(800);
    const h2 = await pg.evaluate(HOJA);
    ok(h2 && h2.h3 === L.wz_rate_where && h2.ps.length === 1 && h2.ps[0] === L.wz_rate_help, `${et}: «¿Dónde la encuentro?» abre su hoja (${h2 && h2.h3})`);
    ok(h2 && h2.btn === L.sheet_ok && h2.entero, `${et}: su «Entendido» se ve entero`);
    await pg.click('#sheet.open [data-action=close]'); await pg.waitForTimeout(800);
    m = await pg.evaluate(MEDIR); ok(!m.ayudaAbierta && !m.hoja, `${et}: el texto de la ayuda no se abrió en la pantalla`);
    // E · guardar con «No la sé»: igual que con la capa apagada
    const guardar = async () => { await pg.fill('#wMin', '21000'); await pg.selectOption('#wDue', '12'); await pg.waitForTimeout(750); await pg.click('#view [data-action=wiz-add]'); await pg.waitForTimeout(700);
      return pg.evaluate(() => { const d = wiz.debts[wiz.debts.length - 1]; return d ? { name: d.name, balance: d.balance, apr: d.apr, aprUnknown: !!d.aprUnknown, min: d.min, due: d.due, type: d.type } : null; }); };
    const conCapa = await guardar();
    ok(conCapa && conCapa.aprUnknown && String(conCapa.apr) === tasa, `${et}: guarda «No la sé» con ${tasa} (${JSON.stringify(conCapa)})`);
    // otra igual con la capa apagada
    await prender(pg, false); await pg.fill('#wName', 'Tarjeta prueba'); await pg.fill('#wBal', '350000'); await pg.check('#wUnk'); await pg.waitForTimeout(400);
    const sinCapa = await guardar(); await prender(pg, true);
    ok(JSON.stringify(conCapa) === JSON.stringify(sinCapa), `${et}: la deuda guardada es igual a la de la capa apagada (${JSON.stringify(sinCapa)})`);
    m = await pg.evaluate(MEDIR); ok(m.enc.length === 0 && m.fuera.length === 0, `${et}: con dos deudas anotadas, nada encimado ni fuera`);
    ok(pg._err.length === 0, `${et}: sin errores de consola (${pg._err.slice(0, 2).join(' | ')})`);
    } catch (e) { ok(false, `${et}: el grupo se cayó a medio camino (${String(e && e.message).split('\n')[0]})`); }
    await pg.context().close();
  }
  await br.close();
  console.log(`${total - fallas} de ${total}` + (fallas ? ` · ${fallas} fallas` : ''));
  process.exit(fallas ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
