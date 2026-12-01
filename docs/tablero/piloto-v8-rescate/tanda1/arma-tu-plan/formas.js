// Ronda de cobertura · qué cambia de lugar o de forma, medido. Para cada estado, en la 7.114 (antes) y en la maqueta (v8), a 390 de día
// (y a 320 de día), toma cada pieza que importa: letra (tamaño, peso, mayúsculas), color, fondo, borde, caja (x, y, ancho, alto).
// También lista cada texto que se ve en MAYÚSCULAS (text-transform) y confirma que las reglas «#sheet.atp-hoja …» no alcanzan nada fuera de la hoja.
// Uso: HC_PUERTO=8122 bash ./con-servidor-p.sh node tanda1/arma-tu-plan/formas.js   → datos/formas.json
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'); const C = require('./comun');
const PIEZAS = ['.onb-art', '.onb-back', '.eyebrow', 'h1', '.lead', 'p.hint', 'p.body', 'label', '.seg button', '.seg', '.wz-list', '.wz-item', '.wz-rm', '.wz-check', '.wz-help summary', '.wz-help .hint',
  'input', '.onb-err', '.wz2-caj', '.wz2-caj .eyebrow', '.wz2-caj .num', '.wz2-caj .sub', '.result', '.result p', '.btn', '.wz-top .wz-card', '.wz-starts', '.wz-zero', '.wz-fund', '.wz-k', '.wz-v', '.wz-h', '.wz-lbl', '.wz-rows', '.wz-row', '.wz-row small', '.brk-row', '.rc-edit', '.doors .door', '.wz-moves'];
const SHEET = ['#sheetBody>h3', '.mx-lab', '.mx-name', '.mx-why p.body', '.btn'];
const toma = ([sel, piezas]) => { const Z = document.querySelector(sel); const out = []; if (!Z) return { out, mayus: [] };
  const vis = el => { const r = el.getBoundingClientRect(), s = getComputedStyle(el); return r.width > 0 && r.height > 0 && s.display !== 'none' && s.visibility !== 'hidden' && !el.closest('details:not([open]) > :not(summary)') && !el.closest('.sr'); };
  for (const p of piezas) [...Z.querySelectorAll(p)].filter(vis).forEach((el, i) => { const s = getComputedStyle(el), r = el.getBoundingClientRect();
    out.push({ p, i, t: (el.innerText || el.value || el.placeholder || '').replace(/\s+/g, ' ').trim().slice(0, 50), fs: s.fontSize, fw: s.fontWeight, tt: s.textTransform, color: s.color, bg: s.backgroundColor, borde: s.borderTopWidth + ' ' + s.borderTopColor, radio: s.borderTopLeftRadius,
      x: Math.round(r.left), y: Math.round(r.top + scrollY), w: Math.round(r.width), h: Math.round(r.height) }); });
  const mayus = [...Z.querySelectorAll('*')].filter(el => vis(el) && [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim()) && getComputedStyle(el).textTransform === 'uppercase').map(el => el.innerText.replace(/\s+/g, ' ').trim().slice(0, 50));
  return { out, mayus }; };
(async () => { const br = await chromium.launch(); const res = {};
  for (const [W, H] of [[390, 844], [320, 568]]) for (const v of ['antes', 'v8']) {
    const [ctx, pg] = await C.L.nuevo(br, W, H); await C.preparar(pg, 'light'); await C.poner(pg, v);
    for (const [n, f] of Object.entries(C.ESTADOS)) { if (n.startsWith('entrada')) continue;
      await C.reiniciar(pg); const sel = await f(pg); await pg.waitForTimeout(300);
      const m = await pg.evaluate(toma, [sel, sel === '#sheet.open' ? SHEET : PIEZAS]);
      // las reglas de las 23:16Z: ¿alcanzan algo fuera de la hoja de «¿Cuál me conviene?»?
      m.reglasHoja = await pg.evaluate(() => ['#sheet.atp-hoja .mx-hero .mx-lab', '#sheet.atp-hoja .mx-name', '#sheet.atp-hoja .mx-why p.body', '#sheet.atp-hoja .btnrow .btn.wide'].map(s => [...document.querySelectorAll(s)].filter(e => { const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0 && r.bottom > 0 && r.top < innerHeight && !!e.closest('#sheet.open'); }).length).reduce((a, b) => a + b, 0)); // solo lo que se ve
      m.hojaAbierta = await pg.evaluate(() => !!document.querySelector('#sheet.open'));
      res[`${n}-${v}-${W}`] = m; console.log(n, v, W, m.out.length, 'piezas', 'mayús', m.mayus.length, 'reglas hoja', m.reglasHoja, m.hojaAbierta ? '(hoja abierta)' : ''); }
    await ctx.close(); }
  fs.writeFileSync(path.join(C.YO, 'datos', 'formas.json'), JSON.stringify(res, null, 1)); await br.close(); })();
