# Rojo de noche y peso de la app (Diseño, 20 oct 2026)

Lo pidió la coordinación del project el 20 oct a las 01:31Z, como dos pendientes de diseño antes de la beta («Contraste» y «Peso» en los Pendientes de CLAUDE.md). Las dos cosas las decide Wilmer. Ninguna toca `app/`. Si se aprueba, primero se escribe en el spec (regla 1) y después el hilo de la app la construye.

Medido sobre la v7.64 de beta-prueba (`origin/beta-prueba` 57436a1, `app/index.html` de 6.006.800 bytes). La medición mecánica la hicieron dos subagentes y los datos crudos están en la carpeta compartida. No se comprobó nada en iPhone ni en Safari: todo es Chromium.

## 1 · El rojo de noche

### El problema
- De noche, `--red` vale `#F08A82` (`app/index.html`, línea 22).
- El botón rojo de las confirmaciones (`.btn.danger{background:var(--red);color:#fff}`, línea 78) lleva letra blanca sobre ese rojo, con **2,42:1** de contraste. WCAG 2.1 pide 4,5:1 para texto normal.
- Lo usan 4 confirmaciones: quitar una deuda, cargar datos de ejemplo, rotar la clave y borrar el respaldo.
- «Borrar todo y empezar de cero» no lo usa: su confirmación sale con el botón normal.

### Opciones
Medidas leyendo los colores de la página con `getComputedStyle`, sobre el panel `.confirm` de noche (`#272E3D`).

| | Qué cambia | Letra / fondo (pide 4,5) | Botón / panel (pide 3) | Otros usos de `--red` de noche |
|--|--|--:|--:|--|
| Hoy | — | 2,42 | 5,61 | — |
| A | token de noche `--red:#E32C1E` | 4,52 | 3,01 | **rompe 6 textos**: `.warn`, `.door.danger`, `.onb-err`, `.wz-rm` y los «Quitar de mi plan» bajan de 5,61 a 3,01 (y de 6,31 a 3,39) |
| **B** | solo el botón de noche: letra `var(--ink)` (`#202532`, ya existe) | **6,31** | 5,61 | no cambian (el token queda igual) |
| C | solo el botón de noche: fondo `#B3261E` (el rojo de día), letra blanca y borde de 2 px de `--red` | 6,54 | relleno 2,08; borde 5,61 | no cambian |

CSS de B (una línea, en el mismo bloque que la regla 78):
```
:root:not(.light):not([data-theme="light"]) .btn.danger{color:var(--ink)}
```

### Lo que recomiendo
- **Recomiendo B.** Es la línea más corta, no toca el token y el botón se ve igual que hoy, con la letra oscura.
- **C** se lee más como «peligro», pero mete el rojo de día en la noche y solo pasa el 3:1 gracias al borde.
- **A** queda descartada: además baja el aviso `.warn` de la vista previa de 4,28 a 2,29.

### Visto de paso
- El aviso `.warn` sobre la vista previa de «Ya pagué» y «Me cayó plata extra» (fondo `#343F60`) ya da **4,28:1** hoy y no llega a 4,5. Ninguna opción lo arregla.
- Es aparte y se le pasa al hilo de la app.

### Archivos
- En `/mnt/project-files/diseno/rojo-noche-20oct/`:
  - `hoja.png`: las cuatro lado a lado, de noche, a 440 px.
  - `hoy.png`, `a.png`, `b.png` y `c.png`.
  - `medidas.md`.
  - `css-*.diff`.
  - `scripts/`.
- Control: el script exige que el botón de hoy dé menos de 4,5 (da 2,42).
- La fórmula da 21,0 para blanco con negro y 4,48 para #777 con blanco, que son los valores conocidos.

## 2 · El peso

### Qué pesa
- `index.html` pesa **6.006.800 bytes**; con gzip, 4.151.801 (zlib de Node, nivel 6; con el `gzip -6` de la terminal, 4.171.468).
- El 88,7 % son las 102 imágenes WebP en base64. No traen metadatos.
- El desperdicio grande:
  - 11 ilustraciones de 1200 × 900 px se muestran solo a 96 × 72 px CSS (`.card-art`): paraguas, tendedero, calendario, chanchito, sobre, llave, lámpara, taza, recibo, alas y calculadora. Las tarjetas también salen a 340 px en Armá tu plan, así que no se redujeron.
  - En un iPhone con DPR 3 bastan 288 px de ancho.
  - Las 8 con pérdida (calendario, paraguas, alas, chanchito, llave, lámpara, tendedero y calculadora) pesan de 63 a 127 KB cada versión; sobre, taza y recibo pesan de 10 a 23 KB.

### Lo que se probó
- Se reescalaron y recomprimieron las imágenes.
- Ninguna se redujo por debajo de 3 veces su ancho en pantalla, que es lo que pide un iPhone con DPR 3. Las franjas de arriba (amanecer, billetera, reloj de arena) ya estaban por debajo de 3× a 768 px de ancho y solo se recomprimieron.
- Cada imagen cambiada da SSIM de 0,98 o más contra la original, en los píxeles con dibujo.
- La copia abre en Chromium a 440 × 956, de día y de noche, sin errores ni imágenes rotas.
- Control: las mismas imágenes reducidas a 1× dan SSIM de 0,51 a 0,95, así que la medida separa una imagen muy chica. No separa bien 2× de 3× (11 de 180 a 2× pasan 0,98): lo que impide bajar de 3× es la regla, no el SSIM.

| | bytes | gzip | carga emulada a 1,6 Mbps |
|--|--:|--:|--:|
| Hoy | 6.006.800 | 4.151.801 | 21,0 s |
| Copia (≥ 3×, SSIM ≥ 0,98) | 4.402.472 (−26,7 %) | 2.962.222 (−28,7 %) | 15,0 s |
| Con más resolución (≥ 4×, SSIM ≥ 0,98) | 4.509.248 (−24,9 %) | 3.025.341 (−27,1 %) | no medida; solo se pesó, no se abrió |
| Solo recomprimir, sin reducir | 5.568.216 (−7,3 %) | 3.825.478 | no medida |

- La red es emulada, no es 4G real.
- La cabecera vacía sale a los 0,3 s; el resto de la app espera a que baje el archivo entero.

### Lo que recomiendo
- **Recomiendo la copia (≥ 3×)**, porque es la única que se abrió en Chromium, con capturas y sin errores.
- La de ≥ 4× no da más margen de parecido: tiene 11 piezas en el borde de 0,98 contra 14 de la copia, con el mismo mínimo (0,98001). Solo agrega resolución a 18 piezas, por si acaso, y no se abrió nunca.
- Antes de subir cualquiera de las dos, hay que verla en el iPhone de Wilmer en un enlace de prueba. Si algo se nota, se sube el umbral a SSIM ≥ 0,99 (−16 %).

### Lo que App tendría que saber
1. `pruebas/hoytest.py` (`piggy_night_face`) cuenta píxeles en un recorte fijo de la imagen de 1200 px.
   - Con el chanchito más chico, el recorte cae fuera y da 0.
   - Escalado a la misma medida da 2.405 contra 2.380: la cara sigue ahí.
   - Hay que ajustar la prueba, no la imagen.
2. `v740test.py` compara la casa de la bienvenida a píxel, y su base pasaría de 1200 a 1020 px. No se pudo correr en este árbol; de la casa solo hay el SSIM de la zona del arte en la bienvenida (0,983).
3. Hay 10 piezas que ningún código usa: clock, scale, window, plant y domino, de día y de noche. Quitarlas ahorra unos 340 KB en base64 (unos 250 KB con gzip). Es un cambio de código y no se aplicó.
4. `house` (310 KB) solo es respaldo, pero el código la nombra.
5. Hay 5 pares en los que la versión de noche es igual a la de día.

### Archivos
- En `/mnt/project-files/diseno/peso-20oct/`:
  - `medidas.md`;
  - `inventario.csv` y `pruebas.csv` (1.381 filas);
  - `politicas.csv` y `seleccion.csv`;
  - `capturas/` (antes, después y el control roto, con `comparaciones/`);
  - `scripts/`.
- La copia armada está en el scratchpad de Diseño, que es temporal: md5 `3148f31b…`, 4.402.472 bytes. Solo cambia la línea de las imágenes. Los scripts traen fijas las rutas de ese scratchpad: para rehacerla hay que cambiar `P` y `BASE` y correr la cadena entera.

## 3 · Lo que eligió Wilmer (20 oct, tarjetas en el hilo de Diseño)
- **Rojo de noche: A** (03:04:04Z, «A: rojo vivo»). La recomendada era B. La tarjeta decía de A: «Rojo vivo en todo: 4,5:1 justo, y 6 avisos rojos de noche pasan a no leerse».
- **Peso: después de la beta** (03:04:09Z). No se toca nada antes de abrir la beta.

### Paquete para el hilo de la app (propuesta; primero el spec, regla 1)
- El cambio: en el token de noche (`app/index.html` l.22 en la v7.64), `--red:#F08A82` pasa a `--red:#E32C1E`. Es una sola línea (`/mnt/project-files/diseno/rojo-noche-20oct/css-a.diff`). El rojo de día (`#B3261E`) no cambia.
- Lo que queda, medido en Chromium:
  - el botón de las 4 confirmaciones: 4,52:1 la letra y 3,01:1 contra el panel;
  - de noche, `.warn`, `.door.danger` («Borrar todo» y su flecha), `.wz-rm` y los «Quitar de mi plan» bajan de 5,61 a 3,01:1;
  - `.onb-err` de Armá tu plan baja de 6,31 a 3,39:1;
  - el `.warn` de la vista previa de «Ya pagué» y «Me cayó plata extra» baja de 4,28 a 2,29:1.
- Que A tiene poco margen: la luminancia del rojo tiene que quedar entre 0,1817 y 0,1833 para pasar las dos cuentas. Si se cambia un poco el tono, se rompe una de las dos.
- Una prueba que puede fallar: que el botón de noche dé 4,5:1 o más y que de día no cambie nada (`/mnt/project-files/diseno/rojo-noche-20oct/scripts/medir.py` con su `assert`; la copia de hoy da 2,42 y falla).

## Cómo llegué aquí
- Supuse que el fondo del botón es el panel `.confirm`: en las capturas, la hoja de atrás tiene el mismo tono.
- El SSIM mide parecido, no si se nota en un iPhone. Por eso pido verlo en el teléfono antes de subirlo.
- No sé si Netlify sirve gzip o brotli para este archivo.
