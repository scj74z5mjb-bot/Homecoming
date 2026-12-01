// spec 6v8.59 (P195, Wil 23 nov 21:03:02Z «solo traducilos y ponelos, sin mi aprobación»): app/terms.html es la traducción de app/terminos.html.
// Mide: lang="en", título y h1 en inglés, el pie «Version of [date]» marcado; las mismas 9 secciones numeradas en el mismo orden y los
// mismos 11 párrafos; lo que no puede cambiar al traducir (18 años, Ley 7472, MEIC, correo, nombre, San José, Costa Rica); la frase de que vale
// el español (la misma de privacy.html); el mismo <style> que terminos.html; ninguna palabra común del español; y en Chromium, a 320 y 440,
// de día y de noche, sin desborde a lo ancho. Sale con 1 si algo falla.
// Uso (desde pruebas/): node v8/terms-en.cjs   ·   MUTANTE=1 (sin la sección 4), 2 (una frase en español), 3 (16 años), 4 (cobrar sin el sí) tienen que fallar.
const fs = require('fs'), path = require('path'); const { chromium } = require('playwright');
const APPD = process.env.APPD || path.join(__dirname, '..', '..', 'app'); const MUT = process.env.MUTANTE || '';
let en = fs.readFileSync(path.join(APPD, 'terms.html'), 'utf8'); const es = fs.readFileSync(path.join(APPD, 'terminos.html'), 'utf8');
const priv = fs.readFileSync(path.join(APPD, 'privacy.html'), 'utf8');
if (MUT === '1') en = en.replace(/<h3>4\.[\s\S]*?<h3>5\./, '<h3>5.');
if (MUT === '2') en = en.replace('Do not copy or resell it.', 'No la copiés ni la revendás.');
if (MUT === '3') en = en.replace('You must be 18 or older.', 'You must be 16 or older.');
if (MUT === '4') en = en.replace('We never charge you unless you say yes.', 'We may charge you.');
const fallas = []; let comprob = 0; const ok = (c, m) => { comprob++; if (!c) fallas.push(m); };
const tags = (s, t) => [...s.matchAll(new RegExp(`<${t}\\b[^>]*>([\\s\\S]*?)</${t}>`, 'g'))].map(m => m[1].replace(/<[^>]+>/g, '').trim());
const cuerpo = s => s.slice(s.indexOf('<main>'), s.indexOf('</main>')).replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ');
ok(/<html lang="en">/.test(en), 'lang no es "en"');
ok(/<title>Homecoming · Terms of use<\/title>/.test(en), 'título');
ok(tags(en, 'h1').join() === 'Terms of use', 'h1: ' + tags(en, 'h1'));
// P194 (Revisión 3, 1 dic, hallazgo 2): con LEGAL_DIA puesto por herramientas/fecha_legal.py el pie es la fecha escrita en inglés, sin marca
const DIA = (fs.readFileSync(path.join(APPD, 'index.html'), 'utf8').match(/const LEGAL_DIA = '(\d{4})-(\d{2})-(\d{2})';/) || null);
if (DIA) { const EN = 'January,February,March,April,May,June,July,August,September,October,November,December'.split(','), f = `${EN[+DIA[2] - 1]} ${+DIA[3]}, ${DIA[1]}`;
  ok(en.includes(`<p class="ver">Version of ${f}</p>`) && !/\[date\]|\[fecha\]/.test(en.replace(/<!--[\s\S]*?-->/g, '')), `con LEGAL_DIA el pie no es «Version of ${f}» sin marca`); }
else ok(/<p class="ver">Version of <span class="ph">\[date\]<\/span><\/p>/.test(en), 'el pie no es «Version of [date]» marcado');
const h3es = tags(es, 'h3').map(x => x.split('.')[0]), h3en = tags(en, 'h3').map(x => x.split('.')[0]);
ok(h3en.length === 9 && JSON.stringify(h3en) === JSON.stringify(h3es), `secciones ${JSON.stringify(h3en)} contra ${JSON.stringify(h3es)}`);
ok(tags(en, 'p').length === tags(es, 'p').length, `párrafos ${tags(en, 'p').length} contra ${tags(es, 'p').length}`);
const cE = cuerpo(en);
for (const f of ['You must be 18 or older.', 'Law 7472', '(MEIC)', 'wblandon@outlook.com', 'Wilmer Blandón Cabrera', 'San José, Costa Rica', 'Homecoming is free today.', 'It is not a bank.',
  // Revisión 23 nov (P195, huecos.txt): frases que fijan el sentido
  'We never charge you unless you say yes.', 'Nothing here takes away your rights', 'It does not give financial or legal advice.', 'before they take effect'])
  ok(cE.includes(f), 'falta «' + f + '»');
const frase = 'If this translation and the Spanish version differ, the Spanish version applies.';
ok(cE.includes(frase) && priv.includes(frase), 'falta la frase de que vale el español (la de privacy.html)');
const sty = s => (s.match(/<style>[\s\S]*?<\/style>/) || [''])[0];
ok(sty(en) && sty(en) === sty(es), 'el <style> no es el de terminos.html');
const esp = cE.replace(/Wilmer Blandón Cabrera|San José|Costa Rica|wblandon@outlook\.com/g, '').match(/\b(que|los|las|del|para|con|una|el|la|de|términos|tenés|podés|usala|la app|aceptás)\b/gi);
ok(!esp, 'palabras en español: ' + (esp || []).join(', '));
(async () => {
  const br = await chromium.launch({ executablePath: process.env.CHROME || undefined });
  const tmp = path.join(require('os').tmpdir(), 'terms-en-' + process.pid + '.html'); fs.writeFileSync(tmp, en);
  for (const w of [320, 440]) for (const sch of ['light', 'dark']) {
    const ctx = await br.newContext({ viewport: { width: w, height: 800 }, colorScheme: sch }); const pg = await ctx.newPage(); const err = [];
    pg.on('pageerror', e => err.push(e.message)); await pg.goto('file://' + tmp);
    const r = await pg.evaluate(() => ({ sw: document.documentElement.scrollWidth, bg: getComputedStyle(document.body).backgroundColor }));
    ok(r.sw <= w, `${w} ${sch}: desborda (${r.sw})`); ok(err.length === 0, `${w} ${sch}: errores ${err}`);
    ok(sch === 'dark' ? r.bg === 'rgb(26, 30, 41)' : r.bg === 'rgb(246, 241, 231)', `${w} ${sch}: fondo ${r.bg}`);
    await ctx.close(); }
  await br.close(); fs.unlinkSync(tmp);
  console.log(JSON.stringify({ prueba: 'v8/terms-en.cjs', mutante: MUT || null, comprobaciones: comprob, pasan: comprob - fallas.length, fallas }, null, 1)); process.exit(fallas.length ? 1 : 0);
})();
