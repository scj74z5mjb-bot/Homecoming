// Hojas con campos (tanda 1) · piezas comunes de armar.js, medir.js y lado.js. Usa el arnés (lib.js) sin cambiarlo.
// Dos hojas de muestra: «Anotar un pago extra» (shExtra) y «Ya pagué» (shPay). Las dos suben desde abajo (no están en PANT: no son #sheet.full).
const fs = require('fs'), path = require('path'); const L = require('../../lib'); const D = path.join(__dirname, '..', '..'); const B = __dirname;
const ANCHOS = [[320, 568], [360, 780], [375, 667], [390, 844], [393, 852], [402, 874], [414, 896], [430, 932], [440, 956]];
const ALTO = Object.fromEntries(ANCHOS);
// la maqueta aprobada (mismo orden que armar10.js; PASE-V8 §4)
const BASE = { css: path.join(D, 'corredor.css'), js: path.join(D, 'corredor.js'), extra: ['vidrio.css', 'vidrio-espacios.css', 'vidrio-ayuda.css', 'vidrio-hojas.css', 'vidrio-hoja-fondo.css', 'vidrio-encabezado-390.css', 'vidrio-titulo-hojas.css', 'vidrio-anillo.css', 'vidrio-anillo-centro.css', 'vidrio-fila-resaltada.css'].map(x => path.join(D, x)) };
const JS2 = ['hojas-detalle.js', 'ayuda.js', 'anillo-centro.js'].map(x => path.join(D, x));
// versiones: app = 7.114 sin v8 · sin-dibujo = la maqueta «final» de hoy (referencia) · al-lado / arriba = la regla de la familia + el dibujo en un lugar
const V = {
  'app': null,
  'sin-dibujo': [],
  'al-lado': ['hc-campos.css', 'hc-dibujo-al-lado.css'],
  'arriba': ['hc-campos.css', 'hc-dibujo-arriba.css'],
  'campos-sin-dibujo': ['hc-campos.css'], // solo para comparar: la regla sin devolver el dibujo
};
const NOMBRE = { 'app': '7.114', 'sin-dibujo': 'Sin dibujo (la maqueta de hoy)', 'al-lado': 'Dibujo al lado del título', 'arriba': 'Dibujo arriba, como hoy', 'campos-sin-dibujo': 'Regla sin dibujo' };
async function nuevo(br, w, th, datos = 'base') {
  const [ctx, pg] = await L.nuevo(br, w, ALTO[w] || 844); await L.estado(pg, 'base', th);
  if (datos !== 'base') { await pg.evaluate(DATOS[datos], NOMBRE_LARGO); await pg.waitForTimeout(500); }
  return [ctx, pg];
}
// datos de prueba (no son textos de la app: son lo que una persona podría anotar)
const NOMBRE_LARGO = 'Tarjeta de crédito de la tienda'; // 31 letras con los espacios. Sin marca (Wil, P130, 13 nov). Hasta el 13 nov 02:25Z decía «Tarjeta del Banco Nacional Oro» (30): la corrida de 342 casos se hizo con ese
const DATOS = {
  // una sola deuda con saldo: se quedan solo con la primera
  uno: () => { const k = S.debts[0]; S.debts = [k]; S.payments = S.payments.filter(p => p.debt === k.id); save(true); render(); },
  // seis deudas: se copian las del ejemplo con otro id y otro nombre corto
  seis: () => { const base = S.debts.slice(); let i = 0; while (S.debts.length < 6) { const o = base[i % base.length]; const c = JSON.parse(JSON.stringify(o)); c.id = 'x' + (S.debts.length + 1); c.name = o.name + ' ' + (S.debts.length + 1); c.balance = Math.round(o.balance * (0.4 + 0.1 * i)); S.debts.push(c); i++; } if (typeof fixCols === 'function') fixCols(S); save(true); render(); },
  // el nombre de la deuda sugerida, de 30 letras
  largo: n => { const tg = (typeof extraTarget === 'function' && extraTarget()) || (typeof targetDebt === 'function' && targetDebt()) || S.debts[0]; tg.name = n; S.debts.forEach(d => { if (d !== tg && d.name === n) d.name += '2'; }); save(true); render(); },
};
async function maqueta(pg, v) {
  if (V[v] === null) { await L.maqueta(pg, null); return; }
  await pg.evaluate(() => { const r = document.documentElement.dataset; r.fondo = 'brillo-de-noche-tambien-de-dia'; r.encabezado = 'titulo-grande-bajo-la-barra'; r.encabezadoEn = 'todas'; r.anillo = 'colores-de-noche'; });
  await L.maqueta(pg, { css: BASE.css, js: BASE.js, extra: BASE.extra.concat(V[v].map(x => path.join(B, x))).concat(process.env.FALLA ? [path.join(B, 'falla.css')] : []) });
  for (const j of JS2) await pg.addScriptTag({ content: fs.readFileSync(j, 'utf8') });
  if (V[v].includes('hc-campos.css')) await pg.addScriptTag({ content: fs.readFileSync(path.join(B, 'hc-campos.js'), 'utf8') });
  await pg.waitForTimeout(800);
}
// abrir cada hoja por el camino real: el botón de Hoy
const HOJAS = {
  extra: async pg => { await pg.evaluate(() => { const b = [...document.querySelectorAll('#view [data-action]')].find(x => /extra/i.test(x.innerText)); b.click(); }); await pg.waitForTimeout(1500); },
  pago: async pg => { await pg.click('#view [data-action=pay]'); await pg.waitForTimeout(1600); },
};
const NOMBRE_HOJA = { extra: 'Anotar un pago extra', pago: 'Ya pagué' };
const AMT = { extra: '#xAmt', pago: '#pTotal' };
// estados (por el camino real: teclear y tocar)
const ESTADOS = {
  abre: { datos: 'base', f: async () => {} },
  enfocado: { datos: 'base', f: async (pg, h) => { await pg.click('#sheet.open ' + AMT[h]); await pg.waitForTimeout(400); } },
  vacio: { datos: 'base', f: async (pg, h) => { await pg.fill('#sheet.open ' + AMT[h], ''); await pg.click('#sheet.open ' + (h === 'extra' ? '#xBtn' : '[data-action=pay-confirm]')); await pg.waitForTimeout(600); } },
  mayor: { datos: 'base', f: async (pg, h) => { const s = await pg.evaluate(h => { const d = h === 'extra' ? S.debts.find(x => x.id === document.getElementById('xDebt').value) : null; return d ? d.balance : null; }, h); const v = h === 'extra' ? String(Math.round((s || 0) + 2000000)) : '9999999'; await pg.fill('#sheet.open ' + AMT[h], v); await pg.waitForTimeout(500); await pg.evaluate(() => document.activeElement && document.activeElement.blur()); await pg.waitForTimeout(300); } },
  largo: { datos: 'base', f: async (pg, h) => { await pg.fill('#sheet.open ' + AMT[h], '1116220000'); await pg.waitForTimeout(500); await pg.evaluate(() => document.activeElement && document.activeElement.blur()); await pg.waitForTimeout(300); } },
  nombre: { datos: 'largo', f: async () => {} },
  uno: { datos: 'uno', f: async () => {} },
  seis: { datos: 'seis', f: async () => {} },
};
async function abrir(br, v, hoja, est, w, th) {
  const E = ESTADOS[est]; const [ctx, pg] = await nuevo(br, w, th, E.datos); await maqueta(pg, v); await HOJAS[hoja](pg);
  if (!(await pg.evaluate(() => !!document.querySelector('#sheet.open')))) throw new Error('la hoja no abrió: ' + hoja + ' ' + est);
  await E.f(pg, hoja); await pg.waitForTimeout(300); return [ctx, pg];
}
// el contenedor que se desliza
const bajar = pg => pg.evaluate(() => { const s = document.querySelector('#sheet.open'); const a = s.scrollTop; s.scrollTop = s.scrollHeight; return s.scrollTop !== a; });
// recorte: foto de la pantalla entera y después el corte (las fotos con «clip» de Playwright pintan mal el desenfoque de la hoja y dejan ver lo de atrás)
async function recorte(pg, file, clip) { const tmp = file + '.entera.png'; await pg.screenshot({ path: tmp }); const sc = 2;
  require('child_process').execFileSync('python3', ['-c', 'import sys;from PIL import Image;im=Image.open(sys.argv[1]);x,y,w,h=[float(v) for v in sys.argv[3:7]];s=float(sys.argv[7]);im.crop((round(x*s),round(y*s),round((x+w)*s),round((y+h)*s))).save(sys.argv[2])', tmp, file, clip.x, clip.y, clip.width, clip.height, sc].map(String)); fs.rmSync(tmp); }
module.exports = { recorte, D, B, L, ANCHOS, ALTO, V, NOMBRE, HOJAS, NOMBRE_HOJA, AMT, ESTADOS, DATOS, nuevo, maqueta, abrir, bajar, NOMBRE_LARGO };
