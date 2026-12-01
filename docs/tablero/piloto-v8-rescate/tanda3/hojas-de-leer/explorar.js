// Hojas de leer · INVENTARIO y vistazo: abre cada hoja por su camino en la 7.114 y en Vidrio de hoy (sin leer.css, o con VER=leer),
// guarda una foto y la estructura (título, si es pantalla completa, dibujo, textos con su letra, cajas con fondo claro).
// Uso: HC_PUERTO=8129 bash ./con-servidor-p.sh node tanda3/hojas-de-leer/explorar.js   (ANCHO=390 TEMAS=dia,noche VERS=app,base SOLO=deuda)
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'); const C = require('./comun');
const TMP = path.join(process.env.HC_SCRATCH, 'leer-tmp', 'explorar'); fs.mkdirSync(TMP, { recursive: true });
const W = +(process.env.ANCHO || 390); const VERS = (process.env.VERS || 'app,base').split(','); const TEMAS = (process.env.TEMAS || 'dia').split(',').map(x => x === 'dia' ? 'light' : 'dark');
const info = () => { const S0 = document.querySelector('#sheet.open'); if (!S0) return null; const B0 = S0.querySelector('#sheetBody');
  const vis = el => { const r = el.getBoundingClientRect(), s = getComputedStyle(el); return r.width > 0 && r.height > 0 && s.display !== 'none' && s.visibility !== 'hidden' && s.opacity !== '0'; };
  const rgb = s => (s.match(/[\d.]+/g) || []).map(Number); const lum = c => { const f = v => { v /= 255; return v <= .03928 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4); }; return .2126 * f(c[0]) + .7152 * f(c[1]) + .0722 * f(c[2]); };
  const h = B0.querySelector(':scope>h3') || B0.querySelector('h3');
  const textos = [...S0.querySelectorAll('*')].filter(vis).filter(el => [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())).map(el => { const s = getComputedStyle(el); return `${s.fontSize}/${s.fontWeight} ${s.textAlign} ${s.fontVariantNumeric === 'tabular-nums' ? 'tab' : ''} ${el.tagName.toLowerCase()}.${(typeof el.className === 'string' ? el.className : '').replace(/ /g, '.')} «${el.textContent.trim().replace(/\s+/g, ' ').slice(0, 40)}»`; });
  const cajas = [...S0.querySelectorAll('*')].filter(vis).filter(el => { const c = rgb(getComputedStyle(el).backgroundColor); return c.length >= 3 && (c[3] === undefined || c[3] > .3) && el.getBoundingClientRect().width > 30; }).map(el => { const c = rgb(getComputedStyle(el).backgroundColor); const r = el.getBoundingClientRect(); return `${el.tagName.toLowerCase()}#${el.id}.${(typeof el.className === 'string' ? el.className : '').replace(/ /g, '.')} ${getComputedStyle(el).backgroundColor} lum ${lum(c).toFixed(2)} rad ${getComputedStyle(el).borderRadius} ${Math.round(r.width)}×${Math.round(r.height)}`; });
  const toques = [...S0.querySelectorAll('button,a[href],[role=button],summary,[data-action]')].filter(vis).map(e => { const r = e.getBoundingClientRect(); return `${e.dataset.action || e.tagName} ${Math.round(r.width)}×${Math.round(r.height)} bg ${getComputedStyle(e).backgroundColor} «${(e.innerText || e.getAttribute('aria-label') || '').trim().slice(0, 30)}»`; });
  const art = S0.querySelector('.card-art');
  return { n: S0.dataset.n || '', full: S0.classList.contains('full'), titulo: h ? h.textContent.trim() : null, tituloLetra: h ? getComputedStyle(h).fontSize + '/' + getComputedStyle(h).fontWeight : null, dibujo: art ? (vis(art) ? 'se ve' : 'escondido') : 'no', desliza: S0.scrollHeight > S0.clientHeight + 2, alto: [S0.scrollHeight, S0.clientHeight], fondoHoja: getComputedStyle(S0).backgroundColor, padding: getComputedStyle(B0).paddingLeft + ' ' + getComputedStyle(B0).paddingRight, textos, cajas, toques, inputs: [...S0.querySelectorAll('input,select,textarea')].filter(vis).map(e => e.id) }; };
(async () => { const br = await chromium.launch(); const out = {};
  for (const v of VERS) for (const th of TEMAS) for (const [h, H] of Object.entries(C.HOJAS)) { if (process.env.SOLO && !process.env.SOLO.split(',').includes(h)) continue;
    const g = process.env.GRUPO && H.grupos.includes(process.env.GRUPO) ? process.env.GRUPO : H.grupos[0];
    const [ctx, pg] = await C.nuevo(br, W, th, g); await C.maqueta(pg, v); let ok = false;
    try { ok = await C.abrirHoja(pg, h); } catch (e) { out[`${v}-${h}`] = { error: String(e).slice(0, 200) }; }
    const k = `${v}-${h}-${g}-${W}-${C.tn(th)}`;
    if (ok) { out[k] = await pg.evaluate(info); out[k].errores = pg._err.slice(); await pg.screenshot({ path: path.join(TMP, k + '.png') }); if (await C.bajar(pg)) { await pg.waitForTimeout(300); await pg.screenshot({ path: path.join(TMP, k + '-bajada.png') }); } }
    else out[k] = out[k] || { error: 'no abrió', errores: pg._err.slice() };
    console.log(k, ok ? `${out[k].full ? 'pantalla' : 'sube'} «${out[k].titulo}» dibujo:${out[k].dibujo} campos:${out[k].inputs.length} ${out[k].errores.length} err` : JSON.stringify(out[k]));
    await ctx.close(); }
  fs.mkdirSync(path.join(C.B, 'datos'), { recursive: true }); fs.writeFileSync(path.join(C.B, 'datos', `explorar-${VERS.join('-')}-${W}${process.env.SUF ? '-' + process.env.SUF : ''}.json`), JSON.stringify(out, null, 1)); await br.close(); })();
