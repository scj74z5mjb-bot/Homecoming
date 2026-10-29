# Rojo de noche del botón de confirmación (Homecoming v7.64)

Medido el 2026-10-20 sobre una copia de `app/index.html` v7.64. Colores leídos de la página con `getComputedStyle`; contraste con la fórmula WCAG 2.1 (`scripts/wcag.py`). Capturas de noche a 440×956, escala 3.

## 1. Dónde vive el token

- Noche: `:root{ ... --red:#F08A82; ...}` (línea 22 de `index.html`, bloque por defecto, que es el oscuro).
- Día: `:root[data-theme="light"], :root.light{ ... --red:#B3261E; ...}` (línea 31). El tema claro se activa con la clase `light` en `<html>`.
- El botón: `.btn.danger{background:var(--red);color:#fff}` (línea 78). Lo pone `ask(msg, ok, danger, no)` con `$('confirmYes').classList.toggle('danger', !!danger)`.
- Fondo donde cae: el panel `.confirm` usa `var(--card)` = `#272E3D` en noche. El botón siempre se ve sobre ese panel.

**Hallazgo:** solo cuatro confirmaciones piden el botón rojo (`danger` = true): quitar una deuda («Quitar»), cargar datos de ejemplo sobre datos propios, rotar la clave de rescate y borrar el respaldo del servidor. **«Borrar todo y empezar de cero» (`reset`) NO lo pide**: su confirmación usa el botón normal (índigo). No lo cambié; lo dejo anotado por si se quiere que lo sea.

## 2. Otros usos de `var(--red)` de noche (cambian si se cambia el token)

Lista del CSS y de lo medido en pantalla. «Fondo» es el real detrás (compuesto por ancestros):

| Uso | Para qué sirve | Fondo real | Hoy | A | B | C |
|---|---|---|---|---|---|---|
| `.btn.danger` (fondo del botón) | Confirmación roja | `#272E3D` | ver §3 | ver §3 | ver §3 | ver §3 |
| `.warn` en Deudas («así la deuda crece», «Faltan {gap}») | Aviso en texto | tarjeta `#272E3D` | 5,61 | **3,01** | 5,61 | 5,61 |
| `.warn` en las hojas «Ya pagué» y «Me cayó plata extra» (pago imposible, de más) | Aviso en texto dentro del cuadro de vista previa | `#343F60` (accent-soft) | **4,28** | **2,29** | **4,28** | **4,28** |
| `.door.danger` y su flecha `›` («Borrar todo y empezar de cero») | Fila de peligro en Ajustes > Más | `#272E3D` | 5,61 | **3,01** | 5,61 | 5,61 |
| `.onb-err` (`#dErr`, `#fErr`, `#syErr`: errores en hojas) | Mensaje de error | `#272E3D` | 5,61 | **3,01** | 5,61 | 5,61 |
| `.onb-err` (`#wErr`: errores en Armá tu plan) | Mensaje de error | `#202532` (fondo de página) | 6,31 | **3,39** | 6,31 | 6,31 |
| `.wz-rm` («Quitar» en la lista de Armá tu plan, paso 2) | Texto de botón | `#272E3D` | 5,61 | **3,01** | 5,61 | 5,61 |
| Inline `color:var(--red)` en «Quitar de mi plan» (`debt-remove`, `yearly-remove`) | Texto de botón con borde gris | `#272E3D` | 5,61 | **3,01** | 5,61 | 5,61 |

Sin otros usos (no hay bordes, iconos ni SVG con `--red`; el string `hero_gap` con `.warn` existe en el diccionario pero ningún código lo usa, así que no pude verlo en pantalla; su fondo sería `--hero` `#2C354C`). Los 3,01 en negrita fallan 4,5 para texto.

**Antes de cambiar nada (ya pasaba):** el `.warn` dentro del cuadro de vista previa de las hojas «Ya pagué» y «Me cayó plata extra» da 4,28:1 con el token de hoy. No llega a 4,5 aunque no se toque nada.

## 3. Las tres opciones: el botón

Letra = texto del botón (16 px, peso 600: texto normal, pide 4,5). Fondo/panel pide 3:1 (componente no textual) contra `#272E3D`.

| | Letra / fondo del botón | Fondo del botón / panel | Borde / panel | Alto del botón |
|---|---|---|---|---|
| **Hoy** `#F08A82` + blanco | **2,42** (falla) | 5,61 | n/a | 51,8 px |
| **A** token `#E32C1E` + blanco | 4,52 (pasa por 0,02) | 3,01 (pasa por 0,01) | n/a | 51,8 px |
| **B** `#F08A82` + tinta `#202532` | 6,31 | 5,61 | n/a | 51,8 px |
| **C** `#B3261E` + blanco + borde 2 px `#F08A82` | 6,54 | 2,08 (el relleno solo no llega a 3) | **5,61** (el borde sí) | 51,8 px |

De día los cuatro botones son idénticos al de hoy (blanco sobre `#B3261E`: 6,54; contra el panel claro: 6,16).

### Cambio exacto de CSS

**A** (una línea, línea 22):
```
- --paper:#F6F1E7;--red:#F08A82;
+ --paper:#F6F1E7;--red:#E32C1E;
```
**B** (una regla nueva después de la línea 78):
```
:root:not(.light):not([data-theme="light"]) .btn.danger{color:var(--ink)}
```
(`--ink` en noche es `#202532`, el fondo de la página; ya existe.)

**C** (una regla nueva después de la línea 78; el token no cambia):
```
:root:not(.light):not([data-theme="light"]) .btn.danger{background:#B3261E;color:#fff;border:2px solid var(--red);padding:12px 16px}
```
(el relleno es el rojo de día; el padding compensa los 2 px de borde: el botón sigue midiendo 51,8 px, igual que «Cancelar».)

## 4. Qué le pasa al resto con cada opción

- **A: rompe seis usos de texto.** El rojo oscuro/saturado es lo único que pasa 4,5 con blanco, pero como token da apenas 3,01:1 contra la tarjeta y 2,29 contra `#343F60`. Los textos `.warn`, `.onb-err`, `.wz-rm`, «Quitar de mi plan» y «Borrar todo» pasan de 5,61 (bien) a 3,01 (mal). Sirve para el botón y empeora todo lo demás. Además la ventana es de ±0,01: para que a la vez la letra blanca llegue a 4,5 y el botón llegue a 3:1 contra la tarjeta, la luminancia del fondo tiene que estar entre 0,1817 y 0,1833; `#E32C1E` está dentro, con margen mínimo. Y se ve como rojo vivo casi eléctrico, más fuerte que el de día. (Una versión más oscura, `#C4342B`, da 5,42 con blanco, pero 2,51 contra la tarjeta.)
- **B: no cambia ningún otro uso** (el token es el mismo). El botón se ve igual de suave que hoy, con letra oscura. El rojo salmón sigue leyéndose «rojo suave», parecido a un botón de aviso más que de peligro.
- **C: no cambia ningún otro uso** (el token es el mismo). El botón se lee como el rojo de día con un halo salmón. El relleno solo contra la tarjeta es 2,08, y el contorno lo salva (5,61).

## 5. Controles

- `#F08A82` con blanco: **2,42:1** (esperado ~2,4). Coincide.
- El botón de hoy leído de la página: 2,42, menor que 4,5: el cálculo detecta la copia rota (el script lo exige con `assert`).
- Controles de la fórmula: blanco/negro 21,0; `#777`/blanco 4,48 (valor conocido).
- De día no cambia nada en ninguna opción (se comparó el botón de las cuatro copias de día).
- Ninguna copia dio errores de consola.

## 6. Lo que no pude medir

- No probado en un iPhone real ni en Safari: solo Chromium (Playwright). El renderizado de color en iPhone (pantalla P3) puede cambiar la percepción, no la cifra WCAG.
- En la captura, la hoja de detrás no aparece más oscura bajo la pregunta (el fondo `shade` es casi del mismo tono que la hoja), así que «botón contra el fondo de la hoja» se midió contra el panel `.confirm` (`#272E3D`), que es donde está de verdad. Es el mismo valor que la hoja detrás.
- El `.warn` de `hero_gap` no se puede disparar (nadie lo usa). Sus cifras serían contra `#2C354C`: hoy 5,03 y A 2,70 (calculado con el fondo del token, no medido en pantalla) en pantalla.
- Solo medí los botones de pregunta con `danger`; cargué la de «Quitar deuda» y comprobé que las otras tres usan el mismo botón `#confirmYes.btn.danger` (mismo código), pero no abrí las otras tres una por una.
- Las capturas esconden el aviso «Logro nuevo» de los datos de ejemplo, que tapaba el texto de la pregunta. Eso lo hace solo el script; la app no se tocó.
- No medí tamaño táctil ni tema automático del sistema (`auto`), solo `S.theme='dark'`.

## 7. Archivos y cómo volver a correrlos

```
cd scripts
python3 build.py       # arma copias/hoy, a, b, c desde la app v7.64 (cada reemplazo debe aparecer 1 vez)
python3 medir.py       # lee colores de la página y escribe medidas.json
python3 forzados.py    # estados que disparan .warn reales y escribe forzados.json
python3 tabla.py       # contrastes WCAG + controles (con assert)
python3 capturas.py    # hoy.png, a.png, b.png, c.png a 440x956 @3x
python3 hoja.py        # hoja.png (las cuatro lado a lado)
```
Variable `BASE` en `build.py` para apuntar a otra copia de la app; `CHROME` para otro Chromium.
