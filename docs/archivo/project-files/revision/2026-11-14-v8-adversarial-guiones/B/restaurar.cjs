// Punto 1: cada archivo raro entra por el <input id=restoreFile> real (setInputFiles), se contesta «Restaurar» y se mira:
// qué aviso sale, si lo de antes sigue guardado, si recargando la app abre y recorre las 4 pestañas, errores, XSS y contaminación de prototipos.
// Uso: node restaurar.cjs [filtro]
const L = require('./lib.cjs'); const fs = require('fs'); const W = __dirname;
const filtro = process.argv[2] ? new RegExp(process.argv[2]) : null;
const lista = [];
for (const f of fs.readdirSync(W + '/f/raros')) if (f !== 'indice.json') lista.push(['raros/' + f.replace('.json', ''), W + '/f/raros/' + f]);
for (const f of fs.readdirSync(W + '/f')) if (f.endsWith('.json')) lista.push([f.replace('.json', ''), W + '/f/' + f]);
(async () => { const br = await L.chromium.launch(); const out = {};
  const { ctx, pg, errs } = await L.nuevo(br);
  await L.sembrar(pg, 'cards'); // lo de antes: 4 deudas, 18 pagos
  const SNAP = await pg.evaluate(() => Object.fromEntries(Object.entries(localStorage)));
  const ANTES = SNAP[L.KEY];
  for (const [k, fn] of lista) { if (filtro && !filtro.test(k)) continue;
    await pg.evaluate(sn => { localStorage.clear(); for (const [a, b] of Object.entries(sn)) localStorage.setItem(a, b); }, SNAP);
    await L.recargar(pg); errs.length = 0;
    // a Ajustes, como la persona (el input vive en la página igual)
    const t0 = Date.now();
    const r = await L.restaurar(pg, fn, true);
    const ms = Date.now() - t0;
    const s1 = await L.resumen(pg);
    const raw1 = await L.guardado(pg);
    const vis1 = await L.rarezas(pg);
    await L.recargar(pg).catch(e => errs.push('recarga: ' + e.message.slice(0, 100)));
    const s2 = await L.resumen(pg);
    const tabs = await L.pestanas(pg).catch(e => ({ error: e.message.slice(0, 100) }));
    const bienvenida = await pg.evaluate(() => !!document.querySelector('.onb,#onb,[data-onb]') && !(S && S.onboarded));
    out[k] = { bytes: fs.statSync(fn).size, ms, confirm: r.conf ? 'sí' : 'no', aviso: r.toast, loDeAntesIntacto: raw1 === ANTES, guardadoDespues: s1.guardado, enPantalla: s1.enS,
      xss: s1.xss + s2.xss, inyectado: Math.max(s1.iny, s2.iny), polluted: s1.polluted || s2.polluted || null, polluted2: s1.polluted2 || s2.polluted2,
      rarezasAlRestaurar: vis1.join(','), alRecargar: s2.enS, bienvenida, pestanas: tabs, errores: errs.slice(0, 5) };
    console.log(k, JSON.stringify(out[k]));
  }
  await ctx.close(); await br.close();
  fs.writeFileSync(W + '/restaurar' + (process.argv[2] ? '-' + process.argv[2].replace(/\W/g, '') : '') + '.json', JSON.stringify(out, null, 1));
})();
