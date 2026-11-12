# Tarrito a la mitad, de noche: los dos tonos

## Qué pasa (para Wilmer)

Tenés razón: se ven dos tonos. No es transparencia: es la **conversión a noche** que hace nuestro código.

- Arriba de las monedas, el vidrio pasa a azul oscuro.
- Entre las monedas y la pared del frasco, el vidrio se queda **celeste de día**. Esa franja clara es la que viste.
- El borde del frasco también cambia. Arriba de las monedas es crema. Desde las monedas hacia abajo queda mitad crema y mitad oscuro.

Pasa **solo de noche**, en los 7 niveles y en el lleno. El vacío y todo el modo de día están bien.

**No hace falta pedirle imágenes nuevas a ChatGPT para esto.** Se arregla en la conversión a noche, sin dibujar nada (regla 8).

## Antes y después (Chromium a 390 px; no comprobado en iPhone)

- De cerca, como tu captura: `antes-despues-tarrito-cerca.png`
- Progreso entero: `antes-despues-progreso-noche.png`
- De día no cambia nada (diferencia 0): `dia-sin-cambio.png`

Rutas completas al final.

## Qué hay que decidir

1. **¿Aprobás el arreglo?** El vidrio queda azul oscuro parejo y el borde queda crema en todo el frasco. Las monedas y la cara quedan igual que hoy.
2. **El lleno de noche:** ya traía esa franja celeste. Está pendiente desde el 29 de setiembre («la franja celeste del lleno de noche lo decidís vos»). Con este arreglo también queda azul oscuro. ¿Va igual?

## ¿Imágenes nuevas? Solo para otra cosa que ya estaba pendiente

Hay otro problema que no tiene nada que ver con los dos tonos y que sí es de las imágenes:

- En los 7 niveles, la línea del frasco mide 17 a 23 px (en el arte de 1254 px). En el vacío y en el lleno mide 6 a 7. Al llenarse, el frasco pasa de línea fina a gruesa y vuelve a fina.
- Además, faltan los niveles de 12 % y de 87 %.

Esto no frena el arreglo. Si los volvés a pedir, la misma conversión de noche les sirve: se corre la herramienta otra vez.

**Prompt corto (opcional).** Se usa en ChatGPT con «Editar» sobre la imagen 1. Se adjuntan:
1. `arte/aprobadas/tarrito-v736/jar-empty-day.png` (la base).
2. `arte/aprobadas/tarrito-v736/jar-full-day.png` (solo como referencia de las monedas).

Se pide una imagen por cada valor: 12, 24, 34, 46, 52, 63, 70, 74 y 87.

```
Image 1 = the approved empty jar. EDIT it, do not redraw it. Image 2 = only a reference for the coins.
Add a pile of coins inside the glass. The top of the pile sits at {X}% of the inside height (bottom = 0%, lid = 100%). {FACE}
Keep everything else identical to image 1: same 1254x1254 canvas, same jar size and position, same lid, white reflection, apricot floor shadow, sunglasses, nose and smile (same place, same size).
Same THIN outline as image 1 (about 6 px). Never thicker, anywhere.
The glass between and around the coins is the same flat light blue (#DBE5F1) as the empty glass above them: no second shade, no gradient, no see-through effect.
Coins exactly like image 2. Flat colors only: ink #252B3A, indigo #304DB5, light blue #DBE5F1, apricot #F2A97E, peach #F8DCC8, paper #F6F1E7.
PNG 1254x1254, transparent background, day version only. No text, no symbols, no sparkles, no specks.
```

`{FACE}` según el valor:

| X | {FACE} |
|---|---|
| 12 | Coins lie almost flat, two or three coins high, wall to wall. The whole face stays over empty glass. |
| 24, 34 | The whole face stays over empty glass. |
| 46 | The top of the pile stops clearly below the smile. |
| 52 | The top coins just touch the lower edge of the smile; the smile is drawn on top of them. |
| 63 | The coins cover the smile; the nose stays over empty glass. |
| 70 | The coins cover the smile and the whole nose; the sunglasses stay over empty glass. |
| 74 | The coins reach just below the sunglasses. |
| 87 | The coins cover the lower half of the sunglasses; a band of empty glass stays under the lid. |

(Es el prompt 1 del cierre del 29 de setiembre, `docs/investigacion/2026-09-29/presupuesto-cierre.md` §3, más corto. Le sumé la línea del vidrio de un solo color: así ChatGPT no mete grises en el fondo del vidrio, que a la conversión de noche le cuesta leer.)

---

## Para quien lo construya

### La causa, con evidencia

Archivo: `herramientas/tarrito_niveles.py`, función `noche()`.

- **El vidrio queda de día.** `masa` se arma con las monedas cerradas y rellenas, y con `col`, que va columna por columna desde la moneda más alta hasta el fondo (v7.43, el arreglo de la nariz al 70 %). Después, **todo** lo que cae en `masa` vuelve al píxel de día. Eso incluye el vidrio celeste (#D7E7F8) entre las monedas y la pared. Arriba de las monedas, `convertir` lo pasa a (45, 66, 101).
  - Muestra en el 63 %, en el arte de 1254 px:
    - (450, 620), vidrio arriba: de día (215, 231, 248), de noche (45, 66, 101).
    - (600, 905), vidrio junto a la pared: de noche sigue (213, 230, 247).
- **El borde queda en dos tonos.** `dentro` sale del vacío aprobado, que tiene la línea de 6 px, achicado 9 px. Los niveles traen la línea de 17 a 23 px. Así, la mitad de adentro de esa línea cae en `masa` y queda tinta oscura de día, mientras la mitad de afuera pasa a crema.
- **El lleno.** `noche_lleno()` en `herramientas/tarrito_v736.py` devuelve al día todo `dentro`. Por eso queda la franja celeste.
- **No es transparencia.** El alfa dentro del vidrio es 252 a 254 en todos los niveles.
- **Cuánto vidrio claro queda de noche.** Píxeles azulados claros en las imágenes de la app (460 px de ancho), medidos con `b > r + 10` y `r + g + b > 500`. El vacío es la referencia: 992.

| Imagen | Antes | Después |
|---|---|---|
| jarL1 (24 %) | 2119 | 1220 |
| jarL2 (34 %) | 2085 | 1130 |
| jarL3 (46 %) | 2789 | 1105 |
| jarL4 (52 %) | 4074 | 1151 |
| jarL5 (63 %) | 2615 | 967 |
| jarL6 (70 %) | 3340 | 752 |
| jarL7 (74 %) | 3766 | 741 |
| jarF (lleno) | 5255 | 445 |

### El arreglo (prototipo en `noche2.py`; no toca el repo)

Es conversión de color píxel por píxel, con la misma cuenta de `noche_nueva.convertir`. No se inventa ningún píxel.

1. **Dentro de la masa de monedas**, en vez de devolver el píxel de día, se usa `convertir` con una tabla donde solo el celeste pasa a noche. La tinta, las monedas y el papel quedan como de día.
   - Las monedas y sus trazos quedan idénticos: menos de 60 píxeles cambian más de 12, entre 33.000 y 180.000 de moneda por nivel.
   - El vidrio entre las monedas queda igual que el de arriba.
2. **Dentro del vidrio, la cuenta no usa el índigo**, que es de la tapa. Sin esto, unos grises azulados del fondo del vidrio se leían como «índigo con papel» y quedaban claros.
3. **El contorno del vidrio sale de la masa** y queda crema en todo el frasco. Se mide desde afuera hasta el primer píxel que no es tinta, sin contar la sombra del piso. El grosor se suaviza a lo largo del borde (percentil 25 en 50 px), para que el trazo de una moneda pegada a la pared siga oscuro.
4. **Los lentes:** la misma regla de hoy.
5. **El lleno:** el mismo `noche2` reemplaza a `noche_lleno`.

Lo que queda:

- Algún escalón de 1 a 2 px donde una moneda toca el borde.
- Ejemplo: el 63 % abajo a la derecha. Se ve en `zoom-63-780-antes-despues.png`, al doble del arte.
- En la app, el arte se ve a 0,37 de su tamaño, así que ese escalón queda en menos de 1 px de pantalla.

### Spec (regla 1, antes del código)

Sin texto nuevo en la app (no hace falta EN). En 6e9 G, la línea **Noche** queda así:

> «el contorno, la nariz y la boca del vacío pasan a crema; los lentes quedan oscuros con un borde crema fino; las monedas y lo que está encima de ellas quedan como de día; **el vidrio entre las monedas pasa a noche, igual que el de arriba, y el contorno del vidrio queda crema en todo el tarrito, también junto a las monedas** (v7.5x, pedido de Wilmer del 5 oct: "se notan los dos tonos")».

La línea del lleno de 6e7 («dentro de las monedas la tinta queda como de día») sigue valiendo para la tinta. Se cierra el pendiente «la franja celeste del lleno de noche».

### Pruebas

- **Nueva, puede fallar:** de noche, ningún nivel ni el lleno tiene más vidrio claro que 1,3 × el vacío (1290). Con las imágenes de hoy fallan las 8 (2085 a 5255). Con el arreglo pasan las 8 (445 a 1220).
  - Lo diseñé yo, que hice el arreglo. Según la regla 12, la tiene que revisar otro.
- **Las de hoy siguen pasando.** Corrí el contador `JARM` de `v727test.py` contra las dos copias:
  - `jar_full_night_ink` da verdadero.
  - El crema del vacío da 17096 en las dos (mayor que 14000).
  - De día, los 9 niveles dan idéntico.
  - Sin errores de consola.
- **Para integrar:**
  1. Correr `tarrito_v736.py` (lleno) y después `tarrito_niveles.py` (niveles).
  2. Subir el caché.
  3. Correr la suite.
  4. Pasarlo por `revisor-entrega`.
- **No comprobado en iPhone.**

## Archivos (todos en `/tmp/claude-0/-home-user-Homecoming/a1578a43-80b8-53b9-834a-5835530c6961/scratchpad/wilmer-5oct/tarrito/`)

- `antes-despues-tarrito-cerca.png`: de cerca, de noche, 63 %. **Antes / Después.**
- `antes-despues-progreso-noche.png`: Progreso de noche, 63 %. **Antes / Después.** El nivel se forzó con `jarArt(JAR_LV[5])` porque el ejemplo «base» da 24 %; el número de horas no se ve en el recorte.
- `dia-sin-cambio.png`: de día, 63 %. Antes y después son idénticos.
- `noche-todos-antes-despues.png`: los 8 niveles de noche, antes arriba y después abajo. Es para revisar, no para el teléfono.
- `zoom-63-780-antes-despues.png`, `zoom-63-290-antes-despues.png`, `zoom-24-560-antes-despues.png`, `zoom-24-290-antes-despues.png`: ampliados al doble del arte.
- `hoja-day.png`, `hoja-night.png`: los niveles de hoy, de día y de noche.
- `noche2.py`: el prototipo de la conversión. `despues/`: las noches nuevas a 1254 px.
- `app-despues/app/index.html`: copia de e6f8b37 con solo 8 imágenes cambiadas (jarL1–7 y jarF de noche). `app-e6f8b37/`: la copia que probaste.
- `capturas.py`, `jarm.py`, `medir.py`: los scripts de las capturas y de las medidas.

## Cómo llegué aquí

- **Lo que supuse:** que tu «transparencia» es la franja celeste. Lo confirmé:
  - tu captura calza píxel por píxel con el nivel 63 % de noche (boca tapada, nariz libre);
  - el alfa es opaco.
- **Lo que pesé más:** la regla 8. El arreglo solo cambia qué color de noche le toca a cada píxel, como ya hace `convertir`; no agrega formas.
- **Mis dudas:**
  - Las monedas pegadas a la pared ahora tienen el trazo oscuro sobre azul oscuro, con menos contraste que sobre celeste. El relleno naranja las sigue marcando, igual que arriba de la pila hoy.
  - No lo vi en un iPhone.
- **Sesgos posibles:**
  - Diseñé el arreglo y la prueba que lo mide. Falta que lo revise otro.
  - Además, al importar las herramientas desde el repo se actualizó un archivo de caché ignorado por git (`herramientas/__pycache__/tarrito_v736.cpython-311.pyc`). No cambia nada versionado.
