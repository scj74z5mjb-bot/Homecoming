// Tanda 2 · arte · recortes para el lado a lado. No abre el navegador: recorta las capturas de armar.js (foto entera; las fotos con «clip» pintan mal el desenfoque).
// Por cada hoja, ancho y tema: lado/<hoja>-<ancho>-<tema>-<versión>.png, la hoja sola desde su borde de arriba hasta donde termina (o hasta el borde de abajo
// de la pantalla si la hoja sigue y se desliza). Cada versión con SU propia caja (la hoja cambia de alto). Cajas en px de CSS en lado/<hoja>-<ancho>-<tema>.json.
// Uso: node tanda2/arte/lado.js   (después de armar.js)
const fs = require('fs'), path = require('path'); const { execFileSync } = require('child_process'); const C = require('./comun');
const A = JSON.parse(fs.readFileSync(path.join(C.B, 'datos', 'armar.json'), 'utf8')); const OUT = path.join(C.B, 'lado'); fs.mkdirSync(OUT, { recursive: true });
let n = 0, malos = [];
for (const h of Object.keys(C.HOJAS)) for (const w of [440, 320]) for (const tema of ['dia', 'noche']) { const j = { hoja: h, nombre: C.HOJAS[h].nombre, ancho: w, tema, cajas: {} };
  for (const v of C.versiones(h)) { const k = `${h}-${w}-${tema}-${v}`, d = A[k]; if (!d || !d.hoja) { malos.push(k); continue; }
    const [W, H] = d.pantalla, top = Math.max(0, d.hoja.top), bottom = Math.min(H, d.hoja.bottom); const caja = { x: 0, y: +top.toFixed(1), width: W, height: +(bottom - top).toFixed(1) };
    j.cajas[v] = { recorte: caja, hojaEntera: { top: d.hoja.top, alto: +(d.hoja.bottom - d.hoja.top).toFixed(1) }, cortadaAbajo: d.hoja.bottom > H + 0.5, dibujo: d.dibujo && { x: d.dibujo.left, y: +(d.dibujo.top - top).toFixed(1), w: d.dibujo.w, h: d.dibujo.h }, titulo: d.titulo && { lineas: d.titulo.lineas, letra: d.titulo.letra }, primeroQueImporta: d.importa };
    execFileSync('python3', ['-c', 'import sys;from PIL import Image;im=Image.open(sys.argv[1]);x,y,w,h=[float(v) for v in sys.argv[3:7]];im.crop((round(x*2),round(y*2),round((x+w)*2),round((y+h)*2))).save(sys.argv[2])', path.join(C.B, 'capturas', 'hojas', k + '.png'), path.join(OUT, `${h}-${w}-${tema}-${v}.png`), caja.x, caja.y, caja.width, caja.height].map(String)); n++; }
  fs.writeFileSync(path.join(OUT, `${h}-${w}-${tema}.json`), JSON.stringify(j, null, 1)); }
console.log(`${n} recortes en lado/` + (malos.length ? ` · faltan ${malos.length}: ${malos.join(', ')}` : ''));
if (malos.length) process.exit(1);
