// toques.js — por cada función de «Deudas»: toques desde la pestaña (clics reales con Playwright), en la v8 de hoy y en cada propuesta,
// y la huella de lo que abre (texto de la hoja o de la pantalla, primeros 160 caracteres) para comprobar que es LA MISMA hoja.
// Ejemplo «base», 440 de día. Sale con 1 si una función no llega, o si la huella cambia contra la v8 de hoy.
// FALLA=7: la fila «Cuánto va a cada deuda este mes» abre el historial de pagos (data-action=pays) en vez de la lista del mes → tiene que fallar.
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const L = require('./lib'), E = require('./estados');
const HOY = 'nav [data-action=tab][data-tab=today]';
// [función, {v8: [selectores], orden: [...], camino: [...]}, ¿qué se compara?]; [] = se ve en la pantalla sin tocar nada
const F = [
  ['Abrir la hoja de una deuda (Tarjeta)', { v8: ['#dList .row-btn[data-id=d1]'], orden: ['#dList .row-btn[data-id=d1]'], camino: ['#dList .row-btn[data-id=d1]'] }, 'hoja'],
  ['Lista «Cuánto va a cada deuda este mes» (la hoja de Hoy «Ver los 3 pagos del mes»)', { v8: [HOY, '#view [data-action=month]'], orden: ['#view #planCard [data-action=month]'], camino: [HOY, '#view [data-action=month]'] }, 'hoja'],
  ['Ver cuánto va a cada deuda este mes (las cifras, en la pantalla)', { v8: [], orden: ['#view #planCard [data-action=month]'], camino: [] }, 'nada'],
  ['Cambiar mi pago', { v8: ['#view [data-action=budget]'], orden: ['#view [data-action=budget]'], camino: ['#view [data-action=budget]'] }, 'hoja'],
  ['¿Y si…?', { v8: ['#view [data-action=whatif]'], orden: ['#view [data-action=whatif]'], camino: ['#view [data-action=whatif]'] }, 'hoja'],
  ['Revisar mi plan paso a paso', { v8: ['#view [data-action=wiz-open]'], orden: ['#view [data-action=wiz-open]'], camino: ['#view [data-action=wiz-open]'] }, 'vista'],
  ['+ Agregar una deuda', { v8: ['#view [data-action=edit][data-id=""]'], orden: ['#view [data-action=edit][data-id=""]'], camino: ['#view [data-action=edit][data-id=""]'] }, 'hoja'],
  ['Ver deuda por deuda', { v8: ['#view [data-action=total]'], orden: ['#view [data-action=total]'], camino: ['#view [data-action=total]'] }, 'hoja'],
  ['¿Cómo funciona esta pantalla? (el «?»)', { v8: ['[data-action=tour][data-tt=debts]'], orden: ['[data-action=tour][data-tt=debts]'], camino: ['[data-action=tour][data-tt=debts]'] }, 'recorrido'],
];
(async () => {
  await L.servir(); const br = await chromium.launch(); const filas = []; let mal = 0;
  const huellas = {};
  for (const r of ['v8', 'orden', 'camino']) {
    for (const [nom, rutas, que] of F) {
      const [ctx, pg] = await L.nuevo(br, 440, 956); await E.capa(pg); await E.poner(pg, 'base', 'light');
      if (process.env.FALLA === '7') await pg.addScriptTag({ content: "(window.__v8runs=window.__v8runs||[]).push(()=>{const b=document.querySelector('#planCard .rc-mes');if(b)b.dataset.action='pays';})" });
      await E.deudas(pg, r === 'v8' ? null : r); await pg.waitForTimeout(500);
      const ruta = rutas[r]; let ok = true, huella = '';
      try { for (const s of ruta) { await pg.locator(s).first().click({ timeout: 4000 }); await pg.waitForTimeout(1100); } } catch (e) { ok = false; huella = 'NO LLEGA: ' + String(e).split('\n')[0].slice(0, 120); }
      if (ok && que === 'recorrido') { const pasos = []; for (let k = 0; k < 5; k++) { const x = await pg.evaluate(() => { const t = document.querySelector('#tour'); if (!t || !document.body.classList.contains('touring')) return null; const h = document.querySelector('#tourHole'); const r = h ? h.getBoundingClientRect() : null; return (t.querySelector('#tourT') || t).innerText.trim() + (r && r.height > 4 ? '' : ' (sin marco)'); }); if (!x) break; pasos.push(x); await pg.locator('#tourNext').click(); await pg.waitForTimeout(900); } huella = 'recorrido: ' + pasos.join(' → '); }
      else if (ok) huella = await pg.evaluate(q => { const n = s => (s || '').replace(/\s+/g, ' ').trim().slice(0, 160);
        if (q === 'hoja') { const h = document.querySelector('#sheet.open #sheetBody') || document.querySelector('#sheet.open'); return h ? 'hoja: ' + n(h.innerText) : 'sin hoja'; }
        if (q === 'vista') return 'vista: ' + n(document.querySelector('#view').innerText);
        if (q === 'recorrido') { const t = document.querySelector('.tour-tip,#tourTip,[class*=tour] h3,[class*=tour] strong'); return 'recorrido: ' + n(t ? t.closest('[class*=tour]').innerText : (typeof tourI === 'number' ? 'paso ' + tourI : '')); }
        return 'en pantalla: ' + n([...document.querySelectorAll('#view .wz-row strong, #view .rc-este-mes strong, #sheet.open .mp-r .amt')].filter(e => e.offsetParent).map(e => e.textContent).join(' '));
      }, que);
      // en «nada» se comparan las cifras: tienen que ser las mismas ₡140,000 ₡165,000 ₡215,000, se vean en la pantalla o en la hoja
      if (que === 'nada') huella = 'cifras: ' + (huella.match(/₡[\d,]+/g) || []).slice(0, 3).sort().join(' ');
      huellas[nom] = huellas[nom] || {}; huellas[nom][r] = huella;
      filas.push({ funcion: nom, r, toques: ok ? ruta.length : null, huella }); if (!ok) mal++;
      if (pg._err.length) { mal++; filas.push({ funcion: nom, r, consola: pg._err }); }
      await ctx.close();
    }
  }
  await br.close(); L.cerrar();
  let igual = 0, tot = 0;
  for (const [nom, h] of Object.entries(huellas)) for (const r of ['orden', 'camino']) { tot++; const same = h[r] === h.v8; if (same) igual++; else { mal++; console.log('HUELLA DISTINTA', r, nom, '\n  v8:', h.v8, '\n  ', r + ':', h[r]); } }
  console.log('| Función | v8 de hoy | Una lista, un plan | El camino a casa | ¿misma hoja? |\n|---|---|---|---|---|');
  for (const [nom] of F) { const g = r => filas.find(f => f.funcion === nom && f.r === r && 'toques' in f); console.log(`| ${nom} | ${g('v8').toques} | ${g('orden').toques} | ${g('camino').toques} | ${huellas[nom].orden === huellas[nom].v8 ? 'sí' : 'NO'} / ${huellas[nom].camino === huellas[nom].v8 ? 'sí' : 'NO'} |`); }
  console.log(`\nmisma hoja ${igual} de ${tot}`);
  fs.mkdirSync(path.join(__dirname, 'datos'), { recursive: true }); fs.writeFileSync(path.join(__dirname, 'datos', process.env.FALLA ? 'toques-falla.json' : 'toques.json'), JSON.stringify({ filas, huellas }, null, 1));
  if (mal) { console.log('FALLA', mal); process.exitCode = 1; }
})();
