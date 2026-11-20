// spec 6v8.47 (Wil 20 nov 00:40:05Z): la guía de la beta, sección 6 «Grupos y quincena», el texto de Diseño (guia-textos.json, en español).
// Qué mide:
//  1 · la tarjeta 6 de app/guia.html dice exactamente el texto aprobado (título, tres párrafos y la línea gris), en ese orden;
//  2 · la guía no dice «PRO», «Precio en colones» ni «no se cobra»;
//  3 · cada botón que la sección nombra existe con ese mismo texto en la app (I18N.es de app/index.html): Lo básico, Repartí lo básico en grupos,
//      Lo que te llega al mes, Cambiar, Por quincena, ¿Te pagan el 30?, Sí;
//  4 · a 440, 390 y 320 la página no se sale de la pantalla y la tarjeta 6 se ve entera (Chromium).
// Uso (desde pruebas/): NODE_PATH=$(npm root -g) node v8/guia6.cjs · GUIA= otra guia.html · APP= otra index.html
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
const GUIA = process.env.GUIA || path.join(__dirname, '..', '..', 'app', 'guia.html');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const CHROME = process.env.CHROME || '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome';
const fallas = []; let casos = 0; const ok = (c, m) => { casos++; if (!c) fallas.push(m); };
// el texto aprobado (diseno/v8-piloto/semana-16nov/viene/maqueta/guia-textos.json, «es»)
const H = '6. Grupos y quincena';
const P = ['Cuando ya anotaste lo básico, podés repartirlo en grupos: en Tu plata, tocá <strong>Lo básico</strong> y después <strong>Repartí lo básico en grupos</strong>.',
  'Si te pagan por quincena: <strong>Ajustes → Lo que te llega al mes → Cambiar → Por quincena</strong>.',
  'Si Hoy pregunta <strong>¿Te pagan el 30?</strong>, tocá <strong>Sí</strong>. Si te pagan otro día, tocá <strong>Cambiar</strong>.'];
const M = 'Todo esto viene con la app y es gratis.';
const BOTONES = { 'Lo básico': null, 'Repartí lo básico en grupos': 'bg_start', 'Lo que te llega al mes': 'f_salary', 'Cambiar': null, 'Por quincena': 'pp_q_q', '¿Te pagan el 30?': 'pd30_q', 'Sí': null };

(async () => {
  const g = fs.readFileSync(GUIA, 'utf8');
  const m = g.match(/<div class="card"><h2>6\.[^<]*<\/h2>([\s\S]*?)<\/div>/);
  ok(!!m, 'no hay tarjeta 6');
  if (m) {
    const h2 = g.match(/<div class="card"><h2>(6\.[^<]*)<\/h2>/)[1];
    ok(h2 === H, `título «${h2}», esperado «${H}»`);
    const ps = [...m[1].matchAll(/<p( class="muted")?>([\s\S]*?)<\/p>/g)].map(x => [!!x[1], x[2]]);
    ok(ps.length === 4, `la tarjeta 6 tiene ${ps.length} párrafos, se esperan 4`);
    P.forEach((p, i) => ok(ps[i] && !ps[i][0] && ps[i][1] === p, `párrafo ${i + 1}: «${ps[i] && ps[i][1]}»`));
    ok(ps[3] && ps[3][0] && ps[3][1] === M, `línea gris: «${ps[3] && ps[3][1]}»`);
  }
  const txt = g.replace(/<[^>]+>/g, ' ');
  ok(!/\bPRO\b/.test(txt), 'la guía dice «PRO»'); ok(!/Precio en colones/.test(txt), 'la guía dice «Precio en colones»'); ok(!/no se cobra/.test(txt), 'la guía dice «no se cobra»');
  // los botones, contra el diccionario de la app
  const br = await chromium.launch({ executablePath: CHROME });
  {
    const ctx = await br.newContext({ serviceWorkers: 'block' }); const pg = await ctx.newPage();
    await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof I18N === 'object' && I18N.es);
    const vals = await pg.evaluate(() => Object.values(I18N.es).filter(v => typeof v === 'string'));
    const claves = await pg.evaluate(k => k.map(c => c && I18N.es[c]), Object.values(BOTONES));
    Object.keys(BOTONES).forEach((b, i) => {
      ok(vals.includes(b), `«${b}» no es un texto de la app`);
      if (Object.values(BOTONES)[i]) ok(claves[i] === b, `«${b}»: la clave ${Object.values(BOTONES)[i]} dice «${claves[i]}»`);
    });
    await ctx.close();
  }
  // a tres anchos: sin salirse y la tarjeta 6 entera
  for (const W of [440, 390, 320]) {
    const ctx = await br.newContext({ viewport: { width: W, height: 900 } }); const pg = await ctx.newPage();
    await pg.goto('file://' + GUIA); await pg.waitForTimeout(300);
    const r = await pg.evaluate(() => { const c = [...document.querySelectorAll('.card')].find(c => /^6\./.test(c.querySelector('h2').textContent)); const b = c.getBoundingClientRect();
      return { sx: document.documentElement.scrollWidth, iw: innerWidth, l: b.left, r: b.right, corto: [...c.querySelectorAll('h2,p')].some(e => e.scrollWidth > e.clientWidth + 1) }; });
    ok(r.sx <= r.iw, `${W}: la página se sale (${r.sx} > ${r.iw})`); ok(r.l >= 0 && r.r <= r.iw + .5 && !r.corto, `${W}: la tarjeta 6 se sale o se corta ${JSON.stringify(r)}`);
    await ctx.close();
  }
  await br.close();
  for (const f of fallas) console.log('  ' + f);
  console.log(`\nguia6${process.env.GUIA ? ' [GUIA=' + process.env.GUIA + ']' : ''}: ${casos - fallas.length} de ${casos}`);
  process.exit(fallas.length ? 1 : 0);
})();
