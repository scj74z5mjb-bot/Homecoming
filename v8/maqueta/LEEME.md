# Maqueta aprobada de la v8 (copia de trabajo)

Copia de `/mnt/project-files/diseno/v8-piloto/` (12 nov 2026, ~20:25Z) con solo lo aprobado según `PASE-V8.md` (sección 4).
Es la referencia medida para construir; **no se pega en la app** (PASE-V8.md, sección 1).

Cambios contra el original:
- `vidrio-espacios.css`: sin los dos arreglos de Tu plata «tight» y vacía (sección 7: Wil no los vio).
- `vidrio-hojas.css`: sin la parte de la hoja de un gasto del año (ronda 11, sin aprobar).
- `hojas-detalle.js` no se copió: solo agrupa la hoja de un gasto del año.
- `corredor.css` no se copió: se arma con `fuente/corredor.fuente.css` + `fuente/fuentes-*.css` (mismo md5 que el original, e3df5915…).

Orden de carga (PASE-V8.md, sección 4): corredor.css, vidrio.css, vidrio-accesos.css, vidrio-espacios.css, vidrio-ayuda.css,
vidrio-hojas.css, vidrio-hoja-fondo.css, vidrio-encabezado-390.css, vidrio-anillo.css, vidrio-anillo-centro.css,
vidrio-fila-resaltada.css; JS corredor.js, ayuda.js, anillo-centro.js; en `<html>`: data-fondo, data-encabezado,
data-encabezado-en, data-anillo.
