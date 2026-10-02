# EN-05-T3 · adversario 1 · APROBADO

Parche: `parche.diff`. Aplica limpio sobre `claude/dreamy-faraday-wt46rh` (9666926, no 7e2ce8c como dice arreglo.md; igual aplica). `git apply --check` y `git apply` dieron OK. El diff que guardé después (`adversario-1.diff`) es idéntico byte a byte al parche.

## 1. ¿Arregla lo que dice el hallazgo?
Sí.
- La prueba nueva `pruebas/v751/en-05-t3.py` pasa con el parche: `cortados: []`, 26 cajitas, la hoja de debt1 abre con «ONE DOWN», 0 errores de consola. Con v7.50 (`APP=` con la copia sin parche) falla con rc=1: etiquetas fuera de la forma y `borde: true` en debt1, debtall y h2076.
- Hice mi propia medición, distinta a la del arreglador, porque la suya supone que las mayúsculas miden 0,72 em y no ve la virgulilla de la Ñ. Dibujé la etiqueta sin recorte en un canvas a 10x y la forma (con el transform de la forma 5) en otro, y conté los píxeles de letra que caen fuera del relleno (`adv/raster.py`).
  - **Con el parche:** 0 píxeles fuera en los 36 casos (18 stickers × ES/EN), incluidos «MEDIO AÑO» y «UN AÑO».
  - **Con v7.50:** 28 de 36 casos con píxeles fuera. El método sí detecta el error.
- Capturas a 320 px, de noche y después de recargar (`adv/con-*.png` y `adv/sin-*.png`): «UNA MENOS» ya no se corta y las puntas de debt1 caben en el SVG. MADRUGADOR y MEDIO AÑO se ven completos.

## 2. ¿Rompe algo alrededor?
- `achtest.py`: rc=0, `layout: []`. Sin errores a 390, 360 y 320 ni con movimiento reducido. `drop_anim` 4.
- `stktest.py`: falla solo en `drop_ok` (espera 3 stickers cayendo y hay 4: img, img, svg, svg). **Falla igual con v7.50**: puse la copia sin parche en `app/index.html`, la corrí y volví a dejar la parcheada (verifiqué con `cmp`). El resto de los valores está bien. No viene de este parche.
- `invariantes.py`: rc=0, los 8 invariantes en true, I18N 779/779, `errors: []`.
- `mathcheck.py`: 240 escenarios con 0 diferencias y 400 nuevos sin diferencias (`split_sum_bad 0`).
- Rendimiento: dibujar los 18 stickers de código toma 12,6 ms la primera vez (con el canvas y el caché de polígonos en frío) y 2,5 ms después. Se puede ignorar.

## 3. Reglas
- `grep -c '(?<'` da 0 en encuesta, guia, index y presupuesto.
- I18N: el parche no toca el diccionario y la paridad sigue en 779/779. No hay texto nuevo.
- esc(): la etiqueta sale de `t('stk_'+id)`, no de algo que escriba el usuario. No aplica.
- Ediciones ambiguas: los tres hunks están dentro de `stickerFR`, y cada uno ancla en líneas únicas.
- No toca la matemática.

## 4. Casos borde
- **Etiqueta de tamaño 0:** el ciclo `for(y=sy0+10; y<=cy-r-2)` siempre corre al menos una vez, porque `cy-r = sy0+13`. El `while(s>4)` deja la letra en 4 como mínimo, así que la etiqueta nunca queda en 0 ni se vuelve invisible.
- **Noche:** la medida no depende del tema. Probado de noche a 320 px: se ve bien.
- **Recargar:** `STK_POLY` se arma de nuevo con la página y no guarda nada en S.
- **Sin deudas, datos de ejemplo y el otro teléfono:** `stickerFR` no depende de los datos, solo del id y del idioma. La prueba usa `loadDemo('base')`.
- **Safari viejo:** usa `measureText` con try/catch y un respaldo, sin sintaxis nueva (el `??` ya estaba antes).
- **El despegado (peel)** queda abajo a la derecha (y ≥ 62) y la etiqueta nunca baja de y≈42, así que no chocan.

## Lo que Wilmer tiene que saber (no es motivo de rechazo)
- **Hay cambio visible**, el que el arreglo necesita: en las formas angostas las etiquetas quedan más pequeñas (MADRUGADOR 9,5→6,5; PLATA EXTRA a 7). En la forma 5, la forma se encoge 6 % y el círculo pasa de r=21 a r=19, así que el dibujo de la puerta o la casa queda unos 15 % más pequeño. El hallazgo decía «no cambia el diseño aprobado». Es el mínimo para que no se corte, pero vale que lo vea en la captura `adv/con-debt1-z.png`.
- No sube el caché en `app/sw.js`. Supongo que lo hace quien junta la versión v7.51.
- «No  20» con los puntos comidos en la forma 0 ya pasaba antes, como dice el arreglador.

## Cómo llegué aquí
- **Qué supuse:** que el canvas de Chromium en Linux es buen sustituto de Safari, porque el parche mide con el mismo motor que dibuja. En iPhone la letra (SF) cambia, pero la medida se adapta sola.
- **Qué pesé más:** una medición de píxeles independiente de la prueba del arreglador, porque la suya tiene un 0,72 fijo que podía tapar la Ñ.
- **Dónde tengo dudas:** no lo vi en un iPhone real, y la legibilidad de 6,5 unidades en la cajita del álbum es cuestión de gusto.
- **Qué sesgos pudieron influir:** leí primero arreglo.md, y eso pudo anclarme. Por eso repetí la reproducción con v7.50 y la falla de stktest con mis propias corridas.
- **Skills:** no cargué ninguno. Ninguno aplica a una revisión de un parche en Playwright.
