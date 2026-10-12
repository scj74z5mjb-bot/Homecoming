# Hoja «Lo que te llega al mes»: tres variantes con cajitas (12 oct)

Wilmer, sobre la hoja del ingreso de la maqueta O: «mucho texto y no hay cajitas». Se armaron tres variantes sobre la maqueta O, se midieron contra la hoja de hoy y se juntaron en una página de opciones para que elija viendo. **Nada publicado; sin commit.** No se tocó `app/`, `pruebas/`, `servidor/`, `arte/` ni el spec. La línea `const WEBP=` nunca se imprimió: se trabajó en `index.sinwebp.html` y se volvió a poner con el mismo md5 que en O (`843b34cf`). No se abrió ningún `.xlsx`.

**No comprobado en: iPhone, Safari de iOS, visor de claude.ai.** Todo se midió en Chromium (Playwright), con el reloj fijo en el 5 oct 2026. **La revisión independiente (agente `revisor-entrega`, regla 12) no se corrió**: desde este agente no se puede lanzar otro. Queda para el director antes de mostrársela a Wilmer. Además, las medidas y las pruebas las diseñó el mismo que hizo las variantes: falta que otro las mire.

## 1. Las tres variantes

Una sola copia con selector (lo más simple): `$SP/ingreso/maq-Oing/`, variable `INGV` = `'hoy'` (por defecto: la hoja de siempre, igual que O), `'a'`, `'b'` o `'c'`; también `?ingv=a` en la dirección. Todas las entradas pasan por `shSetField('sal')` (la cajita «Hasta que te paguen» de Tu plata, la fila «Te llega al mes» de Tu mes, Ajustes y el paso «Tu aguinaldo» de Hoy), así que el cambio es uno solo.

| | Qué es | Al tocar |
|---|---|---|
| **A · Cajitas y «Cambiar»** (recomendada) | Cuatro cajitas celestes 2 × 2 (Cada mes, Día de pago, Aguinaldo, Salario escolar), una línea de quincena y la sugerencia del aguinaldo en tres filas. «Cambiar» arriba a la derecha, junto al título. | «Cambiar» abre los cuatro campos (día de pago y aguinaldo en una fila de dos, alineados abajo). «Guardar» vuelve a las cajitas con los datos nuevos; «Atrás» vuelve a las cajitas (pregunta «¿Salir sin guardar?» si cambiaste algo). |
| **B · Monto grande y cajitas** | El monto en grande, editable ahí mismo (el campo de «Ya pagué», `yp-amt`), la línea de quincena y tres cajitas con «›» (Día de pago, Aguinaldo, Salario escolar; la tercera ancha). «Guardar» y «Atrás». | Cada cajita abre su hoja chica encima y vuelve (el día de pago es la hoja de Ajustes de siempre). Lo que escribiste en el monto se guarda mientras vas y volvés. Al abrir, el monto no toma el foco: el teclado no tapa las cajitas. |
| **C · Filas con «›»** | Cuatro filas como en Ajustes (dato a la izquierda, monto a la derecha, «›» en 347). La línea de quincena va chica debajo de «Cada mes»; «llega en diciembre / enero» debajo de cada uno. Solo «Atrás». | Cada fila abre su hoja chica y vuelve a la lista con el dato nuevo. |

En B y C la sugerencia del aguinaldo vive en la hoja del aguinaldo, y el paso «Tu aguinaldo» de Hoy abre esa hoja encima de la del ingreso (en A abre la hoja con sus cajitas, como hoy).

**La cuenta no cambia.** No se tocó `simulate`, `freeCash`, `paydays`, `weekAmount`, `aguiPlan`, `setSave` ni ninguna otra cuenta (medida «intactas»: el código de 12 funciones es el mismo en O y en la copia). La sugerencia sale de `aguiParts()`, que es la cuenta de `aguiPlan()` copiada en filas (la medida «valores» la compara con la frase de hoy en los 7 ejemplos); `ingSave()` son las mismas líneas de `setSave()` para el ingreso y el día de pago (la medida «guardar» lo compara).

## 2. Cómo se rearma
```
export SP=/tmp/claude-0/-home-user-Homecoming/<sesión>/scratchpad CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome
# 0. una vez: mkdir $SP/ingreso; cp -r $SP/maq-O $SP/ingreso/maq-O   (la maqueta O sin tocar; md5 de index.sinwebp.html 5dd3fea8)
python guiones/ed_ing.py          # O → $SP/ingreso/maq-Oing (ediciones exactas; rearma app/index.html con la línea WEBP; se puede repetir)
python guiones/medir.py           # todas las medidas (≈ 25 min); --solo=desbordes|menos|valores|guardar|flujo|flechitas|diccionario|intactas
python guiones/medir.py --romper  # cada medida tiene que fallar
python guiones/capturas.py        # imagenes/ing-*.jpg (JPG 80, 780 px)
python build.py                   # $SP/ingreso/pagina/index.html (necesita conteo.json, que escribe medir.py --solo=menos)
python probar.py                  # 18 pruebas de la página y 18 sabotajes
```
`index.html.patch` es el parche de `maq-O/index.sinwebp.html` a `maq-Oing/index.sinwebp.html` (7 bloques, 22 984 bytes; aplicado con `patch` da la copia exacta, md5 `3cf4c425`; sin `const WEBP`, sin `(?<`, sin colores escritos a mano: solo `--muted`, `--t-rotulo` y `--t-lectura` nuevos, más las clases que ya existían).

## 3. Medidas (cada una se vio fallar)

`guiones/medir.py` (todas en Chromium, reloj fijo). «Hoy» es la hoja de O; con `--romper` se rompe a propósito lo que mide cada una.

| Medida | Qué mide | Resultado | La vi fallar así |
|---|---|---|---|
| desbordes | Nada fuera de pantalla ni fuera de su cajita o fila, sin scroll de lado, letra de 14 px o más, botones y campos de 44 px o más, «Cambiar» de A de 44 × 44 sin pisar el título ni las cajitas. 9 vistas (hoy; A y A abierta; B, su aguinaldo y su salario escolar; C, su «Cada mes» y su aguinaldo) × 2 datos (base con aguinaldo; estrés: montos de 8 cifras, día 31 y un nombre de deuda largo) × 320, 360, 384, 390, 414 × día y noche × español e inglés | **360 de 360** | número de las cajitas a 70 px, líneas a 11 px, «Cambiar» de 26 px, filas de 30 px, montos de la sugerencia corridos: **280 de 320** fallan (los 40 que pasan son la hoja del salario escolar, que no tiene nada de eso) |
| consola | Sin errores en las 20 páginas de arriba | **20 de 20** | se borra `ing_esc_when` del diccionario: «i18n missing» en **20 de 20** |
| menos | Cada variante con menos caracteres y palabras que hoy y con 3 o más cajitas o filas (español e inglés) | **6 de 6** | la hoja de hoy dentro de la copia (`INGV='hoy'`): **6 de 6** fallan |
| valores | Monto, día de pago, aguinaldo, salario escolar y los tres montos de la sugerencia iguales a la hoja de hoy (el día, igual al de Ajustes: hoy la hoja no lo trae). 7 ejemplos (base, cards, small, house, tight, split, cuotas) × 3 (sin aguinaldo; ₡650,000 y escolar ₡120,000; ₡1,234,567) × A, B, C × español e inglés | **126 de 126** | día + 1, aguinaldo + ₡1,000, «Para vos» + 1: **126 de 126** fallan |
| guardar | Guardar lo mismo en la hoja de hoy y en cada variante deja los mismos datos y las mismas cuentas (lo que te queda, por semana, próximo pago, sugerencia); con «1.234.567», «₡700,000» y día «15,5». 3 ejemplos × A, B, C | **9 de 9** | el monto + 1 al guardar (A, B) y el aguinaldo a 1 en las hojas chicas: **9 de 9** fallan |
| flujo | A: «Cambiar» abre los 4 campos y «Atrás» vuelve; con un cambio pregunta «¿Salir sin guardar?»; B: lo escrito sigue ahí al volver del aguinaldo y el monto no toma el foco; C: la fila abre su hoja y vuelve con el dato nuevo; el paso «Tu aguinaldo» de Hoy en A, B y C | **8 de 8** | «Atrás» que cierra, borrador que se pierde, filas que no abren, Hoy con la hoja de antes: **7 de 8** fallan (el foco no tiene sabotaje propio) |
| flechitas | C: las cuatro terminan en 347 a 390; B: a 22 px del borde de su cajita (LENGUAJE 11) | **2 de 2** | relleno cambiado: 363 y 9 px |
| diccionario | 1025 claves en cada idioma (1015 + 10), las 10 nuevas con los mismos `{marcadores}`, ninguna vacía, todas usadas | **2 de 2** | una clave borrada en inglés y un marcador cambiado: falla |
| intactas | El código de `simulate`, `freeCash`, `paydays`, `weekAmount`, `aguiPlan`, `fundGoal`, `targetDebt`, `monthParts`, `setSave`, `salExtra`, `daysToPay` y `plan` es el mismo en O y en la copia | **1 de 1** | `freeCash` cambiada en la copia: falla |

Además, a mano: la duda 4 (día 31 en noviembre) se comprobó con el reloj en el 5 nov: Tu plata dice «hasta el 30» y la cajita «31».

**Cuánto texto** (caracteres sin espacios ni «›», con lo que se ve en los campos; sin las etiquetas que solo oye el lector de pantalla; ejemplo base con aguinaldo de ₡650,000; `conteo.json`):

| | Hoja principal | Lo que se abre al tocar |
|---|---|---|
| **Hoy** | 356 caracteres · 83 palabras | — |
| **A** | 223 · 49 | los campos abiertos: 130 · 30 |
| **B** | 140 · 31 | aguinaldo 156 · 35; salario escolar 54 · 9 (día de pago: la hoja de Ajustes, igual que hoy) |
| **C** | 142 · 32 | cada mes 68 · 17; aguinaldo 156 · 35; salario escolar 54 · 9 |

En inglés: hoy 346 · 75; A 236 · 47; B 143 · 29; C 150 · 30.

En B y C la hoja principal baja más porque la sugerencia del aguinaldo se fue a su hoja (156 caracteres aparte). A es la que más texto deja porque la sugerencia se ve sin tocar nada.

## 4. Página de opciones

`build.py` + `plantilla.html` → `$SP/ingreso/pagina/index.html` (un solo archivo, **capturas adentro en base64**, ≈ 1 MB, ASCII puro). Modelo: `preguntas-O` y `pendientes-wilmer` (tokens de la app, día y noche, barra fija «Copiar mis respuestas (n)», caja de texto que crece). Título «Hoja del ingreso». Contenido: «Así está hoy» (captura, la de noche al tocar, conteo y la lista de lo que cambia en las tres); «¿Cuál hoja querés?» con la recomendación en una línea y A, B y C lado a lado (captura de día; «De noche» y «Al tocar…» se abren; tres puntos de qué cambia; conteo; «Texto nuevo, lo aprueba Wilmer» con español, inglés y la clave); una caja de comentario por opción; y la pregunta de cierre «¿Qué cajitas querés ver en Hoy sobre tu ingreso?» (a ninguna nueva, recomendada; b el aguinaldo solo en su temporada; c «Cada mes» siempre), con la captura de las cuatro cajitas de Hoy y su caja de comentario. Lo que se copia, por ejemplo:
```
Hoja del ingreso: B (monto grande y cajitas)
A — me gusta el 2 × 2
Cajitas en Hoy: c (cada mes siempre) — solo en diciembre
```
`probar.py`: 18 pruebas y 18 sabotajes, como en `pendientes-wilmer`: desborde a 320, 360 y 390 con todo abierto (y margen de 16 px), botones de 44 px, letra de 14 px o más, consola, las 12 imágenes cargadas, la de noche solo al tocar «De noche», elegir (una por pregunta), recomendadas (A y a; nada elegido de entrada), copiar (el texto exacto), copiar que falla (el texto queda seleccionado), cajas (4, con etiqueta, letra de 16 px para que el iPhone no haga zoom), recordar al recargar, sin `localStorage`, colores de día y de noche (sistema y `data-theme`), contrato del visor (título, sin html/head/body, sin recursos externos ni `alert`, sin WEBP, solo colores de la app, menos de 3 MB), conteo (los números de la página son los de `conteo.json` y cada variante tiene menos que hoy), textos (los de la página son los del diccionario de la copia) y la barra fija que no tapa el final. **18 de 18 pasan; los 18 sabotajes se vieron fallar.**

## 5. Textos nuevos (10 claves `ing_`, español e inglés; 1015 → 1025 en cada idioma; mismos `{marcadores}`)

| Clave | Español | Inglés | Dónde |
|---|---|---|---|
| `ing_quin` | Si te pagan por quincena, sumá las dos. | If you are paid every two weeks, add both. | A, B, C (es la primera frase de `sal_hint`, sola) |
| `ing_month` | Cada mes | Each month | A (cajita), C (fila) |
| `ing_agui` | Aguinaldo | Aguinaldo | A, B, C |
| `ing_esc` | Salario escolar | Salario escolar | A, B, C; título de su hoja chica en B y C |
| `ing_agui_when` | llega en diciembre | arrives in December | A, B, C |
| `ing_esc_when` | llega en enero | arrives in January | A, B, C |
| `ing_sug_h` | Con tu aguinaldo, te sugiero | With your aguinaldo, I suggest | la sugerencia |
| `ing_sug_fund` | A tu ahorro | To your savings | la sugerencia |
| `ing_sug_debt` | A {name} | To {name} | la sugerencia (el nombre va con `esc()`) |
| `ing_sug_you` | Para vos | For you | la sugerencia |

**Salen de la hoja** (decisión de Wilmer al elegir): «Si lo que te entra cambia, poné lo de un mes flojo.» y «Si tenés negocio, poné lo que sacás para la casa.» (lo del negocio sigue en la bienvenida, `ob_h3hint`); «Diciembre también es para vivir.»; y en A, «Llega a más tardar el 20 de diciembre. Poné el monto que ya sabés.» (en B y C queda en la hoja del aguinaldo). **Entra** el día de pago, que hoy se cambia aparte, en Ajustes.

## 6. Dudas

1. **«Rótulo en mayúscula».** El encargo lo pide; LENGUAJE 8 dice que los rótulos de las cajitas van en minúscula (solo la primera letra). Seguí LENGUAJE 8, como las cajitas de Hoy y de Tu plata.
2. **«Salario escolar (llega en enero)».** En las cajitas y filas va partido: «Salario escolar» y debajo «llega en enero». La frase entera sigue como etiqueta del campo (A al tocar «Cambiar», hoja chica de B y C).
3. **El monto en B sale sin comas** («1450000»), igual que el campo de hoy y que «Ya pagué». Si Wilmer lo quiere con comas, es otro cambio (el campo tendría que formatear mientras se escribe).
4. **El día de pago** muestra el día anotado (como Ajustes), no la fecha del próximo pago: con «31», en un mes de 30 días Tu plata dice «hasta el 30» y la cajita dice «31».
5. **Sin deudas** no sale la fila «A …» de la sugerencia; hoy la frase dice «₡0 a —».
6. **A: «Guardar» ya no cierra la hoja**, vuelve a las cajitas con el dato nuevo (para que se vea qué quedó). Hoy cierra.
7. **B y C cambian a dónde lleva el paso «Tu aguinaldo» de Hoy** (a la hoja del aguinaldo, encima de la del ingreso).
8. **A debajo de 360 px** va en una columna (LENGUAJE 2): a 320 son cuatro cajitas una debajo de la otra y la hoja se baja.
9. Las capturas son la hoja entera (sin el tope de alto de la hoja); en el teléfono lo que no cabe se baja.

## 7. Skills (regla 11)
- **Usado:** `artifact-design`, cargado antes de escribir la página (título de 2 a 4 palabras, tokens en `:root` con modo oscuro de las dos formas, sin recursos externos, margen de 16 px, sin desborde a 390, página completa en reposo: por eso las capturas ya no son `lazy`).
- **No aplican:** `dataviz` (no hay gráficos), `artifact-capabilities` (la página solo guarda en el navegador lo que elegís, como las anteriores), `docx`/`pdf`/`pptx`/`xlsx`, `deep-research`.

## 8. Dónde está todo
- Página generada: `$SP/ingreso/pagina/index.html` (sin publicar).
- Copia con las variantes: `$SP/ingreso/maq-Oing/app/index.html` (con WEBP) y `index.sinwebp.html`.
- En el repo, esta carpeta: `guiones/` (`ed_ing.py`, `comun.py`, `medir.py`, `capturas.py`), `imagenes/ing-*.jpg` (12), `conteo.json`, `build.py`, `plantilla.html`, `probar.py`, `index.html.patch`.
