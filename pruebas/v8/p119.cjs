// spec 6v8.109 (P119): la encuesta sin la casilla «Tus logros (en Progreso)» (6v8.85, Wil 25 nov 14:50:17Z «Quitarlos de la beta»)
// y la guía sin «¿Solo querés mirar? Tocá Ver con datos de ejemplo.» (6v8.50, Wil 20 nov 06:48:46Z). Lo demás de «¿Qué usaste?»
// y de la tarjeta «2. Empezá», igual que antes, en el mismo orden. La escribió quien construye.
// Uso (desde pruebas/): NODE_PATH=$(npm root -g) node v8/p119.cjs · ENCUESTA= y GUIA= otras páginas (con las de 38c5c39a falla)
const { chromium } = require('playwright');
const path = require('path');
const APP = path.join(__dirname, '..', '..', 'app');
const ENC = process.env.ENCUESTA || path.join(APP, 'encuesta.html'), GUIA = process.env.GUIA || path.join(APP, 'guia.html');
let fails = 0, passes = 0;
const ok = (c, m, d) => { if (c) { passes++; console.log('  ok   ' + m); } else { fails++; console.log('  FALLA ' + m + (d ? ' · ' + JSON.stringify(d) : '')); } };
const USO = ['Registré pagos', 'Tu mes (en Tu plata)', 'Ahorro de emergencia', 'Hasta tu día de pago (en Hoy)', 'Gastos del año', 'Aguinaldo',
  'Deuda por deuda', 'Compra a cuotas', '¿Y si…?', 'Contanos'];
const T2 = ['Tocá Empezar y respondé las preguntas. La app te va guiando.'];
(async () => {
  const b = await chromium.launch(process.env.CHROME ? { executablePath: process.env.CHROME } : {});
  const errs = [];
  for (const w of [390, 320]) {
    const pg = await b.newPage({ viewport: { width: w, height: 900 } }); pg.on('pageerror', e => errs.push(String(e)));
    await pg.goto('file://' + ENC); await pg.waitForTimeout(400);
    const u = await pg.evaluate(() => ({ t: [...document.querySelectorAll('[name="uso"]')].map(e => e.closest('label').textContent.trim()),
      v: [...document.querySelectorAll('[name="uso"]')].map(e => e.value), body: document.body.innerText }));
    ok(JSON.stringify(u.t) === JSON.stringify(USO), `${w}: «¿Qué usaste?» tiene las 10 opciones de antes, en orden, sin «Tus logros (en Progreso)»`, u.t);
    ok(!/logros|álbum/i.test(u.v.join('|')) && !/Tus logros/.test(u.body), `${w}: ningún value ni texto de la encuesta nombra los logros o el álbum`, u.v);
    await pg.goto('file://' + GUIA); await pg.waitForTimeout(400);
    const g = await pg.evaluate(() => { const c = [...document.querySelectorAll('.card')].find(x => /2\. Empezá/.test(x.querySelector('h2') ? x.querySelector('h2').textContent : ''));
      return { p: c ? [...c.querySelectorAll('p')].map(x => x.textContent.trim()) : null, body: document.body.innerText }; });
    ok(JSON.stringify(g.p) === JSON.stringify(T2), `${w}: la tarjeta «2. Empezá» queda solo con «Tocá Empezar…»`, g.p);
    ok(!/datos de ejemplo/i.test(g.body), `${w}: la guía no nombra «Ver con datos de ejemplo»`);
    await pg.close();
  }
  ok(!errs.length, 'sin errores de consola', errs.slice(0, 3));
  await b.close();
  console.log(`P119: ${passes} de ${passes + fails}`);
  process.exit(fails ? 1 : 0);
})();
