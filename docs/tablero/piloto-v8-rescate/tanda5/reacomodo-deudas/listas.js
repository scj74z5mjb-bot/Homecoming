// listas.js — compara el bloque «Cuánto va a cada deuda este mes» de Deudas (v8 de hoy) con la hoja que abre «Ver los N pagos del mes»
// (shMonth, la que abre la fila nueva de «Una lista, un plan»): filas, montos, total y nota. Estados base, pagada y ocho. Escribe datos/listas.json.
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'); const L = require('./lib'), E = require('./estados');
(async () => { await L.servir(); const br = await chromium.launch(); const out = {};
  for (const st of ['base', 'pagada', 'ocho']) { const [ctx, pg] = await L.nuevo(br, 440, 956); await E.capa(pg); await E.poner(pg, st, 'light'); await E.deudas(pg, null);
    const blq = await pg.evaluate(() => { const c = document.querySelector('#splitCard'); const n = s => (s || '').replace(/\s+/g, ' ').trim();
      return { titulo: n(c.querySelector('.eyebrow').innerText), filas: [...c.querySelectorAll('.wz-row')].map(r => ({ nombre: n(r.querySelector('span').firstChild.textContent), linea: n(r.querySelector('small').innerText), monto: n(r.querySelector('strong').innerText) })), nota: n(c.querySelector(':scope>.hint').innerText) }; });
    await E.deudas(pg, 'orden'); await pg.locator('#view #planCard [data-action=month]').click(); await pg.waitForTimeout(1300);
    const hoja = await pg.evaluate(() => { const b = document.querySelector('#sheet.open #sheetBody'); const n = s => (s || '').replace(/\s+/g, ' ').trim();
      return { titulo: n((b.querySelector('h3') || {}).innerText), filas: [...b.querySelectorAll('.mp-row')].map(r => ({ nombre: n(r.querySelector('.mp-n span').innerText), linea: n(r.querySelector('.mp-l small').innerText), monto: n(r.querySelector('.mp-r .amt').innerText), derecha: n(r.querySelector('.mp-r small').innerText), elegible: !r.querySelector('.mp-pick').disabled })),
        resto: n(b.innerText).slice(0, 600), botones: [...b.querySelectorAll('button')].filter(x => x.offsetParent && !x.matches('.mp-pick,.mp-open')).map(x => n(x.innerText)) }; });
    out[st] = { bloque: blq, hoja }; await ctx.close(); }
  await br.close(); L.cerrar(); fs.writeFileSync(path.join(__dirname, 'datos', 'listas.json'), JSON.stringify(out, null, 1)); console.log(JSON.stringify(out, null, 1));
})();
