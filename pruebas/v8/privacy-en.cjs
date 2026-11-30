// spec 6v8.51 (Wil 21 nov 07:02:25Z, tarjeta cmsg_0133ZathTTJuAGqCPyYETvPGMJfPGVaBohKGz7G8RHVJ8W): la política de privacidad
// también en inglés (app/privacy.html) y la app la abre cuando está en inglés. La escribió quien construye.
// Qué mide:
//  A · app/privacy.html dice, párrafo por párrafo, la sección «English» de politica-con-respaldo.md (sin la nota de la
//      aprobación y con la coma después de «(not the password)», como dice 6v8.51 punto 1); lang="en".
//  B · cada nombre entre “…” que cita la página existe en el diccionario en inglés de la app.
//  C · la bienvenida (lg_onb) y la hoja «Privacy and terms» abren privacy.html en inglés y privacidad.html en español,
//      también después de cambiar el idioma con la app abierta; desde 6v8.59 los términos también: terms.html en inglés.
//  D · la página a 320, 390 y 440, de día y de noche: nada más ancho que la pantalla, fondo y letra distintos de día
//      y de noche (el mismo estilo que privacidad.html) y sin errores.
// Uso (desde pruebas/): NODE_PATH=$(npm root -g) node v8/privacy-en.cjs · PRIV_MD= otra ruta del .md
//   MUTANTE=1: una copia de la app con el botón de la hoja siempre a privacidad.html (app/mutante-privacy.html, se borra
//   al terminar): tiene que fallar.
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
const RAIZ = path.join(__dirname, '..', '..');
const MD = process.env.PRIV_MD || '/mnt/project-files/legal/beta-2026-11-30/politica-beta.md';   // 6v8.10 punto 8 (P139): la beta sin el respaldo; el de antes en respaldo-2026-11-20/politica-con-respaldo.md
const CHROME = process.env.CHROME || '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome';
const PAG = path.join(RAIZ, 'app', 'privacy.html');
let APP = path.join(RAIZ, 'app', 'index.html');
const fallas = []; const cuenta = {}; let casos = 0;
const ok = (regla, c, m) => { casos++; cuenta[regla] = cuenta[regla] || [0, 0]; cuenta[regla][1]++; if (c) cuenta[regla][0]++; else fallas.push(regla + ' · ' + m); };
const norm = s => s.replace(/\s+/g, ' ').trim();

function esperado() {
  const L = fs.readFileSync(MD, 'utf8').split('\n');
  const i = L.indexOf('## English (new page: today there is no English privacy page)');
  if (i < 0) throw new Error('no encontré la sección English en ' + MD);
  let j = i + 1; while (j < L.length && L[j].trim() !== '---') j++;
  return L.slice(i + 1, j).filter(l => l.trim()).map(l => norm(l
    .replace(/ \*\(Inglés aprobado[^)]*\)\*/, '')
    .replace('(not the password) some random', '(not the password), some random')
    .replace(/^### /, '').replace(/\*\*/g, '')));
}

(async () => {
  for (const f of [MD, PAG, APP]) if (!fs.existsSync(f)) { console.log('no está ' + f); process.exit(1); }
  let mut = null;
  if (process.env.MUTANTE === '1') {
    const s = fs.readFileSync(APP, 'utf8'); const a = 'href="${POLITICA()}"';
    if (s.split(a).length !== 2) { console.log('MUTANTE 1 sin dónde entrar'); process.exit(1); }
    mut = path.join(RAIZ, 'app', 'mutante-privacy.html'); fs.writeFileSync(mut, s.replace(a, 'href="privacidad.html"')); APP = mut;
  }
  const br = await chromium.launch({ executablePath: CHROME });
  try {
    // A y B · el texto de la página
    {
      const ctx = await br.newContext({ viewport: { width: 390, height: 844 } }); const pg = await ctx.newPage();
      await pg.goto('file://' + PAG);
      const lang = await pg.evaluate(() => document.documentElement.lang);
      ok('A idioma', lang === 'en', 'lang=' + lang);
      const hay = (await pg.evaluate(() => [...document.querySelectorAll('main > h1, main > p, main > h3')].map(e => e.innerText))).map(norm);
      const esp = esperado();
      ok('A párrafos', hay.length === esp.length, `la página tiene ${hay.length} bloques y el .md ${esp.length}`);
      for (let k = 0; k < Math.max(hay.length, esp.length); k++)
        ok('A párrafos', hay[k] === esp[k], `bloque ${k + 1}: «${(hay[k] || '').slice(0, 90)}» ≠ «${(esp[k] || '').slice(0, 90)}»`);
      // 6v8.10 punto 8 (P139, Wil 30 nov 18:00:35Z «Sí, quitar esas frases»): el párrafo «Automatic backup.» sale de la beta, y con él P184 y la coma de R8,
      // que vuelven con el texto con respaldo (PRIV_MD=…/respaldo-2026-11-20/politica-con-respaldo.md)
      const conResp = /politica-con-respaldo\.md$/.test(MD);
      if (conResp) {
        ok('A P184', hay.some(x => x.includes('the date it will be deleted, and the day it was last used.')), 'falta la frase de P184');
        ok('A coma R8', hay.some(x => x.includes('(not the password), some random')), 'falta la coma después de «(not the password)»');
      } else {
        const resp = hay.filter(x => /automatic backup|rescue key|locked copy|backup copy|Delete my copy from the server|the backup and/i.test(x));
        ok('A sin respaldo (P139)', !resp.length, 'la página todavía habla del respaldo automático: ' + resp.map(x => x.slice(0, 70)).join(' / '));
      }
      const citas = [...new Set(hay.join(' ').match(/“[^”]+”/g) || [])].map(x => x.slice(1, -1));
      await ctx.close();
      const ctx2 = await br.newContext({ serviceWorkers: 'block' }); const p2 = await ctx2.newPage();
      await p2.goto('file://' + APP); await p2.waitForFunction(() => typeof I18N === 'object' && I18N.en && typeof render === 'function');
      const en = await p2.evaluate(() => Object.values(I18N.en).filter(v => typeof v === 'string').join(' ¦ '));
      ok('B citas', citas.length >= (/politica-con-respaldo\.md$/.test(MD) ? 8 : 5), 'solo ' + citas.length + ' citas');   // la beta (P139) cita 5 botones: sin los del respaldo
      for (const c of citas) ok('B citas', en.includes(c), `«${c}» no está en el diccionario en inglés`);
      await ctx2.close();
    }
    // C · los enlaces según el idioma
    for (const W of [390, 320]) {
      const ctx = await br.newContext({ serviceWorkers: 'block', viewport: { width: W, height: 844 } }); const pg = await ctx.newPage();
      const err = []; pg.on('pageerror', e => err.push(String(e.message).slice(0, 160)));
      await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof render === 'function' && typeof shSettings === 'function');
      const onb = () => pg.evaluate(() => [...document.querySelectorAll('.lg-onb a')].map(a => a.getAttribute('href')));
      const hoja = () => pg.evaluate(() => { closeSheet && closeSheet(true); const b = document.createElement('button'); b.dataset.action = 'lg-legal';
        document.body.appendChild(b); b.click(); b.remove();
        return [...document.querySelectorAll('.lg-leer a')].map(a => a.getAttribute('href')); });
      for (const [l, pol, ter] of [['es', 'privacidad.html', 'terminos.html'], ['en', 'privacy.html', 'terms.html'], ['es', 'privacidad.html', 'terminos.html'], ['en', 'privacy.html', 'terms.html']]) {   // 6v8.59: los términos también siguen al idioma
        await pg.evaluate(l => { S.lang = l; render(); }, l); await pg.waitForTimeout(250);
        const o = await onb();
        ok('C bienvenida', JSON.stringify(o) === JSON.stringify([ter, pol]), `${W} ${l}: ${JSON.stringify(o)}`);
        const h = await hoja(); await pg.waitForTimeout(150);
        ok('C hoja', JSON.stringify(h) === JSON.stringify([pol, ter]), `${W} ${l}: ${JSON.stringify(h)}`);
      }
      // con datos y en Ajustes, como la persona: la fila abre la hoja con el idioma de ahora
      await pg.evaluate(() => { closeSheet && closeSheet(true); loadDemo('base'); S.demo = null; S.onboarded = true; S.toured = true; S.swHint = true;
        S.tips = { today: 1, debts: 1, savings: 1, money: 1, progress: 1, pro: 1 }; S.lang = 'en'; save(true); render(); });
      const h2 = await hoja();
      ok('C hoja con datos', h2[0] === 'privacy.html', `${W}: ${JSON.stringify(h2)}`);
      ok('C errores', err.length === 0, `${W}: ${err.join(' | ')}`);
      await ctx.close();
    }
    // D · la página a lo ancho, de día y de noche
    const colores = {};
    for (const W of [440, 390, 320]) for (const tema of ['light', 'dark']) {
      const ctx = await br.newContext({ viewport: { width: W, height: 900 }, colorScheme: tema }); const pg = await ctx.newPage();
      const err = []; pg.on('pageerror', e => err.push(String(e.message).slice(0, 160)));
      await pg.goto('file://' + PAG);
      ok('D ancho', await pg.evaluate(w => document.documentElement.scrollWidth <= w, W), `${W} ${tema}: más ancha que la pantalla`);
      colores[tema] = await pg.evaluate(() => { const c = getComputedStyle(document.body); return c.backgroundColor + ' ' + c.color; });
      ok('D errores', err.length === 0, `${W} ${tema}: ${err.join(' | ')}`);
      await ctx.close();
    }
    ok('D día y noche', colores.light && colores.dark && colores.light !== colores.dark, JSON.stringify(colores));
  } finally {
    await br.close();
    if (mut) fs.unlinkSync(mut);
  }
  const res = Object.fromEntries(Object.entries(cuenta).map(([k, [a, b]]) => [k, `${a} de ${b}`]));
  console.log(JSON.stringify({ total: `${casos - fallas.length} de ${casos}`, reglas: res, fallas: fallas.slice(0, 30), mutante: process.env.MUTANTE || null }, null, 1));
  process.exit(fallas.length ? 1 : 0);
})();
