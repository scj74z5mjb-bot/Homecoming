// ¿Qué tan seguido no cabe el número de «Tus horas»? Barre cifras de horas (salario = horas de trabajo al mes → ₡1 la hora → horas = deuda)
// con la pantalla de la revelación real (onbStep 6 y render(): la capa v8 la arma igual que al tocar «Ver mis horas»).
const L = require('./lib.cjs');
const ANCHOS = (process.env.ANCHOS || '320,390,440').split(',').map(Number), ALTO = { 320: 568, 360: 780, 390: 844, 440: 956 };
const N = +(process.env.NUM || 400);
(async () => { const br = await L.chromium.launch(); const res = {};
  for (const w of ANCHOS) {
    const ctx = await br.newContext({ viewport: { width: w, height: ALTO[w] }, deviceScaleFactor: 1, serviceWorkers: 'block', reducedMotion: 'reduce', locale: 'es-CR', timezoneId: 'America/Costa_Rica' });
    const pg = await ctx.newPage(); await pg.goto('file://' + L.APP); await pg.evaluate(() => localStorage.clear()); await pg.reload(); await L.listo(pg); await pg.waitForTimeout(800);
    // muestra: horas al azar con semilla fija, de 10 a 200 000 (escala logarítmica), más casos con muchos «1»
    const r = await pg.evaluate(async ([N]) => { let s = 7; const rnd = () => (s = (s * 16807) % 2147483647) / 2147483647;
      const lista = []; for (let i = 0; i < N; i++) lista.push(Math.round(Math.pow(10, 1 + rnd() * 4.3))); lista.push(111, 1111, 11111, 111111, 21111, 41111, 71111, 11211);
      const out = []; for (const h of lista) {
        Object.assign(onbData, { name: 'Ana', debt: h, pay: 1000, sal: 173, day: '15', hw: 40, hwOther: false, hwSup: false }); onbStep = 6; render();
        await new Promise(r => setTimeout(r, 60)); await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)));
        const b = document.querySelector('.onb-reveal .big'); if (!b) { out.push({ h, sin: 1 }); continue; } const rg = document.createRange(); rg.selectNodeContents(b); const k = rg.getBoundingClientRect();
        const dig = parseFloat(getComputedStyle(b).fontSize) * 0.6;
        out.push({ h, txt: b.textContent.trim(), izq: Math.round(k.left), der: Math.round(k.right), fs: b.style.fontSize, dig: Math.round(dig) }); }
      return out; }, [N]);
    const fuera = r.filter(x => x.izq < 0 || x.der > w), conGutter = r.filter(x => x.izq < 16 || x.der > w - 16), digito = r.filter(x => -x.izq > x.dig / 2 || x.der - w > x.dig / 2);
    res[w] = { casos: r.length, fueraDePantalla: fuera.length, dentroDelMargen16: conGutter.length, pierdeMedioDigitoOMas: digito.length, ejemplos: fuera.slice(0, 8).map(x => x.txt + ' [' + x.izq + ',' + x.der + '] ' + x.fs), peor: digito.slice(0, 6).map(x => x.txt + ' [' + x.izq + ',' + x.der + '] ' + x.fs) };
    console.log(w, JSON.stringify(res[w])); await ctx.close(); }
  await br.close(); })();
