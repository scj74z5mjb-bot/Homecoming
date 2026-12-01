// Tanda 2 · hojas sobre hojas · lado/: por cada paso de cada ejemplo, a 440×956 y 390×844, de día y de noche, las dos capturas (pantalla entera, sin recortar)
// con nombres claros y un .json con el ejemplo, el paso, el camino en palabras y lo que hay abierto en cada columna. Sale de las capturas y datos que dejó medir.js
// (no vuelve a abrir la app): correr medir.js antes.  Uso: node tanda2/hojas-sobre-hojas/lado.js
const fs = require('fs'), path = require('path'); const M = require('./motor'); const O = __dirname;
const C = path.join(O, 'capturas'), OUT = path.join(O, 'lado'); fs.mkdirSync(OUT, { recursive: true });
const datos = JSON.parse(fs.readFileSync(path.join(O, 'datos', 'textos-por-paso.json'), 'utf8'));
const capa = f => f.capas.map((n, i) => (n || '(sin nombre)')).join(' › ');
const cuantas = f => f.capas.length + (f.confirm && !f.dentro ? 1 : 0);
let n = 0, faltan = [];
for (const ej of Object.keys(M.EJ)) for (const [w] of [[440], [390]]) for (const t of ['dia', 'noche']) {
  const H = datos[`${ej}-${w}-${t}-hoy`], S = datos[`${ej}-${w}-${t}-sin`]; if (!H || !S) { faltan.push(`${ej}-${w}-${t}`); continue; }
  M.EJ[ej].pasos.forEach((P, i) => {
    const base = `${ej}-${P.n}-${w}-${t}`, a = path.join(C, `${base}-hoy.png`), b = path.join(C, `${base}-sin.png`);
    if (!fs.existsSync(a) || !fs.existsSync(b)) { faltan.push(base); return; }
    const izq = `${base}-1-como-funciona-hoy.png`, der = `${base}-2-sin-hoja-sobre-hoja.png`;
    fs.copyFileSync(a, path.join(OUT, izq)); fs.copyFileSync(b, path.join(OUT, der));
    const fh = H[i].firma, fs_ = S[i].firma;
    fs.writeFileSync(path.join(OUT, base + '.json'), JSON.stringify({ ejemplo: ej, titulo: M.EJ[ej].titulo, paso: i, nombrePaso: P.n, camino: P.camino, ancho: w, alto: w === 440 ? 956 : 844, tema: t === 'dia' ? 'día' : 'noche',
      izquierda: { titulo: M.COL.hoy, archivo: izq, abierto: capa(fh), pantallaCompleta: fh.full, confirmacion: fh.confirm ? 'encima' : null, capasSobreLaPestana: cuantas(fh) },
      derecha: { titulo: M.COL.sin, archivo: der, abierto: capa(fs_), pantallaCompleta: fs_.full, confirmacion: fs_.confirm ? (fs_.dentro ? 'dentro de la hoja' : 'encima') : null, capasSobreLaPestana: cuantas(fs_) },
      nota: 'Los nombres de «abierto» son los de la lista PANT de la app (el título visible está en «camino»). Pantalla entera, sin recorte.' }, null, 1));
    n++;
  });
}
console.log(`${n} pasos en lado/ (${n * 2} capturas)`, faltan.length ? 'faltan: ' + faltan.join(', ') : '');
