// Captura el deslizador de «¿Y si…?» («Deslizar y ver») con un tope de F veces lo que te llega al mes. Uso: F=1 K=surprise node ver-tope.js
// Salida: capturas/tope<F>-<k>-max-440-dia.png (deslizador al tope) y tope<F>-<k>-igual-440-dia.png (el mismo monto en las dos: MONTO, por defecto 300000)
const { chromium } = require('playwright'); const path = require('path'), fs = require('fs');
const h = require(path.join(__dirname, '..', 'reacomodo-tu-plata', 'h'));
(async () => { await h.servir(); const br = await chromium.launch(); const F = +(process.env.F || 2), w = 440, monto = +(process.env.MONTO || 300000);
  const [ctx, pg] = await h.nuevo(br, w, 956, 'v8');
  await h.estado(pg, 'base', 'light'); await h.capa(pg, null);
  await pg.evaluate(() => { S.debts.forEach(d => { if (d.name === 'Préstamo Popular') d.name = 'Préstamo personal'; }); save(true); render(); }); // sin marcas (P130)
  await pg.evaluate(() => document.documentElement.setAttribute('data-reac', 'respuesta-arriba'));
  let js = fs.readFileSync(path.join(__dirname, 'reac.js'), 'utf8'); const n = js.split('sal * 2').length - 1; if (n !== 3) throw new Error('esperaba 3 «sal * 2», hay ' + n);
  js = js.split('sal * 2').join('sal * ' + F);
  await pg.addStyleTag({ content: fs.readFileSync(path.join(__dirname, 'reac.css'), 'utf8') }); await pg.addScriptTag({ content: js });
  await pg.evaluate(() => { tab = 'debts'; render(); scrollTo(0, 0); }); await pg.waitForTimeout(600);
  for (const k of (process.env.K || 'surprise,extra').split(',')) {
    await pg.evaluate(k => shWhatIf(k), k); await pg.waitForTimeout(900);
    const d = await pg.evaluate(() => { const r = document.querySelector('.ys-rango'); r.value = r.max; r.dispatchEvent(new Event('input', { bubbles: true })); return { max: +r.max, paso: +r.step, sal: +S.salary, campo: document.getElementById('wAmt').value }; });
    await pg.waitForTimeout(700); console.log('F', F, k, JSON.stringify(d));
    await pg.screenshot({ path: path.join(__dirname, 'capturas', `tope${F}-${k}-max-440-dia.png`), animations: 'disabled' });
    await pg.evaluate(v => { const i = document.getElementById('wAmt'); i.value = amtIn(v); i.dispatchEvent(new Event('input', { bubbles: true })); }, monto);
    await pg.waitForTimeout(700);
    await pg.screenshot({ path: path.join(__dirname, 'capturas', `tope${F}-${k}-igual-440-dia.png`), animations: 'disabled' });
    await pg.evaluate(() => closeSheet(true)); await pg.waitForTimeout(500); }
  console.log('errores', pg._err.length, JSON.stringify(pg._err.slice(0, 3))); await br.close(); process.exit(0); })();
