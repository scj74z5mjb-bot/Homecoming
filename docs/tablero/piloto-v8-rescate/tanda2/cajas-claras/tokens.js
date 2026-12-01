// Cajas claras · tokens dentro de la hoja: lista cada propiedad «--…» cuyo valor calculado en #sheet es distinto de día y de noche, con cajas-claras.css puesto.
// Cubre lo que igual.js no ve (seudoelementos como ::placeholder, ::before). SIN=1 quita las reglas de color. Sale con 1 si hay un token distinto que no esté en ESPERADO.
// Uso: HC_PUERTO=8126 bash ./con-servidor-p.sh node tanda2/cajas-claras/tokens.js
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'); const C = require('./comun');
const ESPERADO = [
  [/^--vd-/, 'el fondo y el brillo de la hoja misma y los tokens de la pantalla de Vidrio: aprobado distinto de día y de noche'],
  [/^--cr-(franja|on-franja|on-franja-2|logo|glow-hi|fade1|fade2|glass|glass-solid|nav-ink|hoja|pie|apri-off|on-apri-off|track|ficha-t|celeste|red)$/, 'tokens de la pantalla (franja, barra, vidrio, pie); dentro de la hoja no se usan con ese nombre (igual.js: 0 diferencias)'],
  [/^--nav$/, 'la barra de pestañas: no está dentro de la hoja'],
  [/^--on-cta$/, 'la letra del botón principal de la hoja: no se toca acá, espera su decisión con dibujo'],
  [/^--red$/, 'el fondo de .btn.danger: en las hojas abiertas no hay ninguno (igual.js: 0 diferencias); el rojo lleno es de la confirmación, que va encima y crema'],
  [/^--ill-/, 'colores de los dibujos hechos con código (tarrito, stickers): van con la familia del álbum y los logros, que no se ha diseñado'],
  [/^--on-green$/, 'no se usa en ninguna regla'],
];
const nombres = () => { const s = new Set(); for (const sh of document.styleSheets) { let rs; try { rs = sh.cssRules; } catch (e) { continue; } const ver = r => { if (r.style) for (const p of r.style) if (p.startsWith('--')) s.add(p); if (r.cssRules) for (const x of r.cssRules) ver(x); }; for (const r of rs) ver(r); } return [...s].sort(); };
(async () => { const br = await chromium.launch(); const v = {}; let css = fs.readFileSync(path.join(__dirname, 'cajas-claras.css'), 'utf8'); if (process.env.SIN) css = css.replace(/^html\.light #sheet[^{]*\{[^}]*\}/gm, '');
  const R = JSON.parse(fs.readFileSync(path.join(__dirname, 'datos/rutas.json'), 'utf8')).rutas[5]; let usados = '';
  for (const th of ['light', 'dark']) { const [ctx, pg] = await C.abrir(br, 440, 956, th, null, { arreglo: false }); await pg.addStyleTag({ content: css }); const snap = await pg.evaluate(() => JSON.stringify(S)); await C.volver(pg, snap, R.tab, R.pasos); await C.quieto(pg);
    const ns = await pg.evaluate(nombres); v[th] = await pg.evaluate(ns => { const cs = getComputedStyle(document.querySelector('#sheet.open')); const o = {}; for (const n of ns) o[n] = cs.getPropertyValue(n).trim(); return o; }, ns);
    // dónde se usa cada token: todo el texto de las hojas de estilo (para saber si un token distinto importa dentro de la hoja)
    if (!usados) usados = await pg.evaluate(() => { let t = ''; for (const sh of document.styleSheets) { try { for (const r of sh.cssRules) t += r.cssText + '\n'; } catch (e) {} } return t; });
    await ctx.close(); }
  await br.close(); const dif = Object.keys(v.light).filter(n => v.light[n] !== v.dark[n] && !/^data:|base64/.test(v.light[n])); const mal = [];
  for (const n of dif) { const esp = ESPERADO.find(([re]) => re.test(n)); const usos = (usados.match(new RegExp('var\\(' + n + '\\b', 'g')) || []).length; console.log(`${esp ? '(esperado) ' : ''}${n} · día ${v.light[n].slice(0, 40)} · noche ${v.dark[n].slice(0, 40)} · ${usos} usos`); if (!esp) mal.push(n); }
  console.log(`${Object.keys(v.light).length} tokens · ${dif.length} distintos entre día y noche dentro de la hoja · ${mal.length} sin permiso`); if (mal.length) { console.log('FALLA'); process.exit(1); } console.log('PASA'); })();
