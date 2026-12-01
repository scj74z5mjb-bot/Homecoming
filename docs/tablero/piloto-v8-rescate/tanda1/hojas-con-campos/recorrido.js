// Hojas con campos · el recorrido común de armar.js y medir.js: cada hoja, cada estado, 9 anchos, día y noche, en la 7.114 («antes») y en la
// maqueta («después»), con la misma secuencia de toques en las dos. Devuelve las medidas; armar.js guarda capturas y medir.js decide si pasa.
const fs = require('fs'), path = require('path'); const { chromium } = require('playwright'); const C = require('./comun'); const T = require('../../textos-lib'); const revisar = require('../../revisar5.js');
// estados por grupo de datos (cada grupo es una página con esos datos; los estados se ponen tecleando y tocando)
const GRUPOS = {
  base: { extra: ['abre', 'enfocado', 'vacio', 'mayor', 'largo'], pago: ['abre', 'enfocado', 'vacio', 'error', 'mayor', 'largo', 'prestamo'] },
  largo: { extra: ['nombre'], pago: ['nombre'] },
  uno: { extra: ['uno', 'uno-mayor'], pago: ['uno'] },
  seis: { extra: ['seis'], pago: ['seis'] },
};
const ESPERA = ms => new Promise(r => setTimeout(r, ms));
const blur = pg => pg.evaluate(() => document.activeElement && document.activeElement.blur && document.activeElement.blur());
// cada estado: qué se teclea o toca después de abrir la hoja. Nada se escribe en el DOM a mano.
const PASOS = {
  abre: async () => {},
  // otro campo enfocado (el monto ya se enfoca solo al abrir): la fecha en «Anotar un pago extra»; en «Ya pagué», «Cambiar intereses o fecha» y el campo de intereses
  enfocado: async (pg, h) => { if (h === 'extra') await pg.focus('#sheet.open #xDate'); else { await pg.click('#sheet.open .yp-more>summary'); await pg.waitForTimeout(400); await pg.focus('#sheet.open #pInt'); } await pg.waitForTimeout(300); },
  vacio: async (pg, h) => { await pg.fill('#sheet.open ' + C.AMT[h], ''); await pg.click('#sheet.open ' + (h === 'extra' ? '#xBtn' : '[data-action=pay-confirm]')); await pg.waitForTimeout(600); },
  // más que el saldo de la deuda elegida (en «Anotar un pago extra» la app sugiere a dónde pasar lo que sobra; en «Ya pagué» no avisa)
  mayor: async (pg, h) => { const s = await pg.evaluate(h => { const id = h === 'extra' ? document.getElementById('xDebt').value : document.querySelector('#sheet.open [data-action=pay-confirm]').dataset.id; return S.debts.find(x => x.id === id).balance; }, h); await pg.fill('#sheet.open ' + C.AMT[h], String(Math.round(s + 2000000))); await pg.waitForTimeout(500); await blur(pg); await pg.waitForTimeout(300); },
  'uno-mayor': async (pg, h) => PASOS.mayor(pg, h),
  largo: async (pg, h) => { await pg.fill('#sheet.open ' + C.AMT[h], '1116220000'); await pg.waitForTimeout(500); await blur(pg); await pg.waitForTimeout(300); },
  // «Ya pagué» con error: intereses mayores que el total (la app avisa en rojo)
  error: async pg => { await pg.click('#sheet.open .yp-more>summary'); await pg.waitForTimeout(400); await pg.fill('#sheet.open #pInt', '50000'); await pg.fill('#sheet.open #pTotal', '1000'); await pg.waitForTimeout(500); await blur(pg); await pg.waitForTimeout(300); },
  // un préstamo: la hoja tiene la fila de dos campos (intereses y póliza). Se abre con shPay() de esa deuda (el botón de Hoy abre la tarjeta) y se despliega «Cambiar…»
  prestamo: async pg => { const ok = await pg.evaluate(() => { const d = S.debts.find(x => debtType(x) === 'loan' && x.balance > 0.005); if (!d) return false; shPay(d.id); return true; }); if (!ok) throw new Error('no hay préstamo'); await pg.waitForTimeout(1200); await pg.click('#sheet.open .yp-more>summary'); await pg.waitForTimeout(500); await blur(pg); },
  nombre: async () => {}, uno: async () => {}, seis: async () => {},
};
const DATOS_DE = { base: 'base', largo: 'largo', uno: 'uno', seis: 'seis' };
// ---- medidas dentro de la página ----
const geo = () => { const S0 = document.querySelector('#sheet.open'); const B0 = S0.querySelector('#sheetBody'); const bb = B0.getBoundingClientRect();
  const vis = el => { const r = el.getBoundingClientRect(), s = getComputedStyle(el); return r.width > 0 && r.height > 0 && s.display !== 'none' && s.visibility !== 'hidden' && !el.closest('details:not([open]) > :not(summary)'); };
  const caja = el => { const r = el.getBoundingClientRect(); return { id: el.id || (typeof el.className === 'string' ? el.className.split(' ')[0] : '') || el.tagName.toLowerCase(), top: +r.top.toFixed(1), bottom: +r.bottom.toFixed(1), left: +r.left.toFixed(1), right: +r.right.toFixed(1), w: +r.width.toFixed(1), h: +r.height.toFixed(1) }; };
  const campos = [...S0.querySelectorAll('input,select')].filter(vis).filter(e => !e.closest('.yp-amt')).map(caja);
  const dato = S0.querySelector('.yp-amt'); const datoC = dato && vis(dato) ? caja(dato) : null;
  const filas2 = [...S0.querySelectorAll('.two')].filter(vis).map(t => [...t.querySelectorAll('input,select')].map(e => +e.getBoundingClientRect().bottom.toFixed(1)));
  const toques = [...S0.querySelectorAll('button,summary,input,select,a[href],[role=button]')].filter(vis).filter(e => !e.parentElement.closest('button')).map(caja);
  const rgb = s => (s.match(/[\d.]+/g) || []).map(Number);
  const apri = [...S0.querySelectorAll('button,.btn')].filter(vis).filter(e => { const c = rgb(getComputedStyle(e).backgroundColor); return c[0] === 241 && c[1] === 179 && c[2] === 140 && (c[3] === undefined || c[3] > .5); }).map(e => e.innerText.trim());
  const h = B0.querySelector(':scope>h3'); const lin = e => { if (!e) return null; const rg = document.createRange(); rg.selectNodeContents(e); return new Set([...rg.getClientRects()].filter(x => x.width > 1).map(x => Math.round(x.top))).size; };
  const amt = S0.querySelector('#xAmt') || S0.querySelector('#pTotal');
  // lo que va de borde a borde: campos, la caja del dato, el botón principal, las filas de cuenta
  const anchos = [...campos.filter(c => !/^(pInt|pIns)$/.test(c.id) || true), ...(datoC ? [datoC] : []), ...[...S0.querySelectorAll('.btnrow .btn.wide, #xCajitas, #ypCajitas')].filter(vis).map(caja)];
  const twoIds = new Set([...S0.querySelectorAll('.two input,.two select')].map(e => e.id));
  const borde = anchos.filter(c => !twoIds.has(c.id)).map(c => ({ id: c.id, izq: +(c.left - bb.left).toFixed(1), der: +(bb.right - c.right).toFixed(1) }));
  // texto de cada campo cortado (el menú no parte líneas: se mide el nombre de la opción elegida contra el espacio que tiene)
  const ctx = document.createElement('canvas').getContext('2d');
  const menus = [...S0.querySelectorAll('select')].filter(vis).map(s => { const cs = getComputedStyle(s); ctx.font = cs.fontWeight + ' ' + cs.fontSize + ' ' + cs.fontFamily; const t = s.options[s.selectedIndex] ? s.options[s.selectedIndex].text : ''; const libre = s.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight) - 24; return { id: s.id, texto: t, ancho: Math.round(ctx.measureText(t).width), libre: Math.round(libre), cabe: ctx.measureText(t).width <= libre }; });
  const btn = S0.querySelector('#xBtn') || S0.querySelector('[data-action=pay-confirm]'); const bc = btn && vis(btn) ? caja(btn) : null;
  const fsT = h ? parseFloat(getComputedStyle(h).fontSize) : null, fsA = amt ? parseFloat(getComputedStyle(amt).fontSize) : null;
  const err = [...S0.querySelectorAll('.warn')].filter(vis).filter(e => e.textContent.trim()).map(e => e.textContent.trim().slice(0, 60));
  const art = S0.querySelector('#sheetBody>.card-art'); const artV = art && vis(art) ? caja(art) : null;
  let toca = []; if (artV) { const R = art.getBoundingClientRect(); const tw = document.createTreeWalker(S0, NodeFilter.SHOW_TEXT); let n; while ((n = tw.nextNode())) { if (!n.textContent.trim() || art.contains(n)) continue; const p = n.parentElement; if (!vis(p)) continue; const rg = document.createRange(); rg.selectNodeContents(n); for (const x of rg.getClientRects()) if (Math.min(x.right, R.right) - Math.max(x.left, R.left) > 1 && Math.min(x.bottom, R.bottom) - Math.max(x.top, R.top) > 1) toca.push(n.textContent.trim().slice(0, 24)); }
    for (const f of S0.querySelectorAll('input,select,button')) { if (!vis(f)) continue; const x = f.getBoundingClientRect(); if (Math.min(x.right, R.right) - Math.max(x.left, R.left) > 1 && Math.min(x.bottom, R.bottom) - Math.max(x.top, R.top) > 1) toca.push('campo/botón ' + (f.id || f.className)); } }
  return { pantalla: [innerWidth, innerHeight], hoja: caja(S0), cuerpo: caja(B0), titulo: h ? { texto: h.textContent.trim(), letra: getComputedStyle(h).fontSize + '/' + getComputedStyle(h).fontWeight, lineas: lin(h) } : null, monto: amt ? { id: amt.id, letra: fsA, fit: amt.dataset.fit || null } : null, montoManda: fsA && fsT ? fsA > fsT : null,
    campos, dato: datoC, filas2, toques, apri, borde, menus, boton: bc, botonVisible: !!bc && bc.bottom <= innerHeight + .5 && bc.top >= 0, avisos: err, dibujo: artV, dibujoToca: toca, desliza: S0.scrollHeight > S0.clientHeight + 2 };
};
// para la foto de contraste: cada pedazo de texto visible con su color (como armar11.js), solo dentro de lo que se ve de la hoja
const items = () => { const S0 = document.querySelector('#sheet.open'); const out = []; const col = s => (s.match(/[\d.]+/g) || []).map(Number); const r0 = S0.getBoundingClientRect(); const top = Math.max(0, r0.top), bot = Math.min(innerHeight, r0.bottom);
  const vis = el => { const r = el.getBoundingClientRect(), s = getComputedStyle(el); return r.width > 0 && r.height > 0 && s.display !== 'none' && s.visibility !== 'hidden' && s.opacity !== '0' && !el.closest('[aria-hidden=true]') && !el.closest('details:not([open]) > :not(summary)'); };
  for (const el of S0.querySelectorAll('*')) { if (!vis(el)) continue; const s = getComputedStyle(el); const tn = [...el.childNodes].filter(n => n.nodeType === 3 && n.textContent.trim()); if (!tn.length) continue; const m = col(s.color); if (m.length < 3) continue;
    tn.forEach(n => { const rg = document.createRange(); rg.selectNodeContents(n); [...rg.getClientRects()].filter(r => r.width > 2 && r.height > 2 && r.top >= top - 1 && r.bottom <= bot + 1).forEach(r => out.push({ t: n.textContent.trim().slice(0, 40), c: m.slice(0, 3), a: m[3] === undefined ? 1 : m[3], fs: parseFloat(s.fontSize), fw: +s.fontWeight, x: r.left, y: r.top, w: r.width, h: r.height })); }); }
  // el texto escrito en los campos (value): la caja del campo menos su relleno, con el color del campo
  for (const el of S0.querySelectorAll('input:not([type=hidden]),select')) { if (!vis(el)) continue; const s = getComputedStyle(el); const r = el.getBoundingClientRect(); if (r.top < top - 1 || r.bottom > bot + 1) continue; const v = el.tagName === 'SELECT' ? (el.options[el.selectedIndex] || {}).text : el.value; if (!v) continue;
    const ctx = document.createElement('canvas').getContext('2d'); ctx.font = s.fontWeight + ' ' + s.fontSize + ' ' + s.fontFamily; const tw = Math.min(ctx.measureText(v).width + 2, r.width - parseFloat(s.paddingLeft) - parseFloat(s.paddingRight)); const fh = parseFloat(s.fontSize);
    const x = r.left + parseFloat(s.paddingLeft) + parseFloat(s.borderLeftWidth) + (el.tagName === 'SELECT' ? 4 : 0); const y = r.top + (r.height - fh * 1.15) / 2; const m = col(s.color); out.push({ t: 'campo ' + el.id + ': ' + v.slice(0, 30), c: m.slice(0, 3), a: m[3] === undefined ? 1 : m[3], fs: fh, fw: +s.fontWeight, x, y, w: tw, h: fh * 1.15, campo: true }); }
  return out; };
// bordes, foco, error e iconos: puntos para bordes.py (en px de CSS)
const bordes = () => { const S0 = document.querySelector('#sheet.open'); const r0 = S0.getBoundingClientRect(); const top = Math.max(0, r0.top), bot = Math.min(innerHeight, r0.bottom); const out = [];
  const vis = el => { const r = el.getBoundingClientRect(), s = getComputedStyle(el); return r.width > 0 && r.height > 0 && s.display !== 'none' && s.visibility !== 'hidden' && !el.closest('details:not([open]) > :not(summary)'); };
  const caj = [...S0.querySelectorAll('input:not([type=hidden]),select')].filter(vis).map(e => e.closest('.yp-amt') || e);
  for (const el of new Set(caj)) { const r = el.getBoundingClientRect(); if (r.top < top + 2 || r.bottom > bot - 2) continue; const s = getComputedStyle(el); const foco = el.matches(':focus,:focus-within');
    const bw = parseFloat(s.borderLeftWidth); const color = s.borderLeftColor; const rojo = /244, 124, 124|179, 38, 30/.test(color);
    const inp = el.matches('input,select') ? el : el.querySelector('input'); const tipo = inp.tagName === 'SELECT' ? 'menu' : inp.type === 'date' ? 'fecha' : 'texto';
    out.push({ id: inp.id, tipo, estado: foco ? 'enfocado' : rojo ? 'error' : 'normal', borde: bw, colorDeclarado: color, y: r.top + r.height / 2, x: r.left, der: r.right, top: r.top, alto: r.height }); }
  return out; };
// competencia a–e (la misma medida de armar11.js / armar10.js)
const competencia = () => { const S0 = document.querySelector('#sheet.open'); const H = innerHeight;
  const rgb = s => { const m = (s || '').match(/[\d.]+/g); return m ? m.map(Number) : null; }; const sat = ([r, g, b]) => (Math.max(r, g, b) - Math.min(r, g, b)) / 255;
  const lum = ([r, g, b]) => { const f = c => { c /= 255; return c <= 0.03928 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4); }; return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b); }; const cr = (a, b) => { const x = lum(a), y = lum(b); return (Math.max(x, y) + .05) / (Math.min(x, y) + .05); };
  const vis = el => { const r = el.getBoundingClientRect(), s = getComputedStyle(el); return r.width > 0 && r.height > 0 && r.bottom > 0 && r.top < H && s.display !== 'none' && s.visibility !== 'hidden' && s.opacity !== '0' && !el.closest('details:not([open]) > :not(summary)'); };
  const zona = [...S0.querySelectorAll('*')].filter(vis); const own = el => [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim()) || (el.tagName === 'INPUT' && el.value); const textos = zona.filter(own);
  const sheetBg = rgb(getComputedStyle(S0).backgroundColor); const tam = [...new Set(textos.map(el => getComputedStyle(el).fontSize))].sort((a, b) => parseFloat(b) - parseFloat(a));
  const rell = zona.filter(el => { const s = getComputedStyle(el), r = el.getBoundingClientRect(); if (r.width < 24 || r.height < 24 || el.closest('svg')) return false; const c = rgb(s.backgroundColor); const op = c && (c[3] === undefined || c[3] > 0.05); const fuerte = op && (sheetBg ? (cr(c.slice(0, 3), sheetBg.slice(0, 3)) >= 1.15 || sat(c) >= 0.08) : true); return fuerte || /gradient/.test(s.backgroundImage) || (el.tagName === 'IMG' && r.width >= 40); });
  const acento = textos.filter(el => { const s = getComputedStyle(el); return +s.fontWeight >= 600 || sat(rgb(s.color)) >= 0.15; });
  const acc = [...S0.querySelectorAll('button, a, [role=button], summary')].filter(vis).filter(el => !el.parentElement.closest('button'));
  const fsz = textos.map(el => ({ el, fs: parseFloat(getComputedStyle(el).fontSize) })).sort((a, b) => b.fs - a.fs); const big = fsz[0]; const sig = big && fsz.find(x => x.fs < big.fs);
  const nom = el => (el.value || el.innerText || el.textContent || el.tagName).replace(/\s+/g, ' ').trim().slice(0, 34);
  return { a_tamanos: tam.length, tamanos: tam, b_rellenos: rell.length, rellenos: rell.map(el => (el.id || (typeof el.className === 'string' ? el.className : el.tagName)) + ''), c_negritaOAcento: acento.length, negritas: acento.map(nom), d_acciones: acc.length, acciones: acc.map(nom),
    e_cifra: big ? big.fs : null, e_cifraTexto: big ? nom(big.el) : null, e_siguiente: sig ? sig.fs : null, e_siguienteTexto: sig ? nom(sig.el) : null, e_razon: big && sig ? Math.round(big.fs / sig.fs * 100) / 100 : null }; };
// foto con el texto transparente (para contraste8.py) + su json
async function fotoContraste(pg, dir, k) { const it = await pg.evaluate(items); const st = await pg.addStyleTag({ content: '*,*::first-line,*::placeholder{color:transparent!important;-webkit-text-fill-color:transparent!important;text-shadow:none!important;caret-color:transparent!important}' });
  await pg.waitForTimeout(150); const f = path.join(dir, `c-${k}.png`); await pg.screenshot({ path: f }); fs.writeFileSync(f + '.json', JSON.stringify({ w: await pg.evaluate(() => innerWidth), items: it })); await st.evaluate(n => n.remove()); await pg.waitForTimeout(80); }
async function fotoBordes(pg, dir, k) { const b = await pg.evaluate(bordes); if (!b.length) return; const f = path.join(dir, `b-${k}.png`); await pg.screenshot({ path: f }); fs.writeFileSync(f + '.json', JSON.stringify({ w: await pg.evaluate(() => innerWidth), campos: b })); }
const tn = th => th === 'light' ? 'dia' : 'noche';
// una página por (versión, ancho, tema, grupo de datos); dentro, cada hoja y cada estado
async function correr(br, o, v, w, th, grupo, cb) {
  const [ctx, pg] = await C.nuevo(br, w, th, DATOS_DE[grupo]); await C.maqueta(pg, v);
  try {
    for (const [h, ests] of Object.entries(GRUPOS[grupo])) for (const e of ests) { if (o.solo && !o.solo.split("|").some(x => `${h}-${e}-${w}-${tn(th)}`.includes(x))) continue;
      await pg.evaluate(() => { if (typeof sheetOpen === 'function' && sheetOpen()) closeSheet(true); }); await pg.waitForTimeout(700);
      await C.HOJAS[h](pg); if (!(await pg.evaluate(() => !!document.querySelector('#sheet.open')))) throw new Error('no abrió ' + h);
      let fallo = null; try { await PASOS[e](pg, h); } catch (x) { fallo = String(x).slice(0, 160); } await pg.waitForTimeout(250);
      await cb(pg, { v, h, e, w, th, grupo, fallo, k: `${h}-${e}-${w}-${tn(th)}` }); }
  } finally { await ctx.close(); }
}
// pool de trabajos (las páginas corren de a N a la vez)
async function pool(trabajos, n) { const res = []; let i = 0; const uno = async () => { while (i < trabajos.length) { const t = trabajos[i++]; res.push(await t()); } }; await Promise.all(Array.from({ length: n }, uno)); return res; }
module.exports = { GRUPOS, PASOS, geo, items, bordes, competencia, fotoContraste, fotoBordes, correr, pool, revisar, T, C, tn };
