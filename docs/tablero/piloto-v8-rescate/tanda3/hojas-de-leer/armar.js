// Hojas de leer · CAPTURAS de cada hoja: antes-<hoja>-<estado>-<ancho>-<dia|noche>.png (la 7.114) y despues-… (Vidrio + leer.css),
// 9 anchos, día y noche, cada estado de datos (base, largo, muchos, vacia, cuotas, pro), y «-bajada» cuando la hoja se desliza.
// Es el mismo recorrido de medir.js con CAPTURAS=1 (así cada foto sale del mismo estado que se mide y no se corre dos veces).
// Las fotos van primero a $HC_SCRATCH/leer-tmp/capturas/<hoja>/ (la carpeta de red es lenta); copiar.sh las pasa a capturas/.
// Uso: HC_PUERTO=8129 bash ./con-servidor-p.sh node tanda3/hojas-de-leer/armar.js   (acepta las mismas variables que medir.js)
process.env.CAPTURAS = '1';
require('./medir').principal().catch(e => { console.error(e); process.exit(1); });
