### 6l T · Comentarios de Wilmer del 5 oct (propuestas, esperan su visto bueno)

Base para construir: v7.56. Las maquetas se hicieron sobre e6f8b37, la versión que Wilmer probó. Antes de construir hay que revisar `TIPS.savings` y `cueCheck`, que cambiaron en la v7.56. Nada de esto está comprobado en iPhone, Safari ni el visor de claude.ai. Maquetas en `final/01–15` (más `01b`).

**T1 · «¿Cuál me conviene?»** Reemplaza D3-A de 6l A: se quita el ejemplo con números. Dos opciones (Wilmer pidió menos palabras; la de 48 la revisión la juzgó todavía larga).
- **Opción A (recomendada, 29 palabras con título y botón, como las 75 y 48 de antes):** `why_mine`, `why_aval_a`, `why_snow_a`. Sin `why_rule`/`why_rule_nosal`: la hoja ya no explica la regla de la semana de trabajo (el motor la sigue aplicando; `why_mine` dice el resultado).
  - `why_aval_a`: «**Primero la que cobra más intereses:** casi siempre pagás menos.» / «**Highest interest first:** you usually pay less.»
  - `why_snow_a`: «**Primero la más pequeña:** la ves en cero antes.» / «**Smallest first:** you see it at zero sooner.»
  - Sin `why_mine` (una sola deuda viva) la hoja queda con las dos líneas.
- **Opción B (48 palabras):** `why_mine`, `why_aval`, `why_snow`, `why_rule` (o `why_rule_nosal`).
- En las dos se quita `why_ex`. Los textos están en la tabla de `para-wilmer.md`.
- La negrita va dentro del diccionario. `shWhy()` ya no envuelve en `<strong>`.
- Tope: 30 palabras (A) o 50 (B), contando título y botón. 6l A ponía 70, y la hoja actual ya se pasaba (76).
- Regla 10: dice «casi siempre». Hay casos en que la más pequeña primero cobra menos intereses (préstamo con póliza; 5 de 1,266 escenarios).
- `why_rule_nosal` (solo B) sigue a D3/`SW_NEUTRO` («Sin ingreso»).
- `plan_aval` se coordina con 11b (`topUnclear`): no dice «la que cobra más intereses» cuando hay empate arriba.
- Borde conocido: el motor redondea, y sugiere la más cara desde 39,5 h.
- Probar con 5 personas si «la que cobra más intereses» se entiende sin la regla.

**T2 · Compra a cuotas.** Cambia la línea que 6l A cita palabra por palabra.
- `wz_cuo_note`: «**Anotala acá solo si no viene en el pago de tu tarjeta.**».
- `wz_type_cuo_h`: 14 palabras, sin «tasa cero, minicuotas, Credix». No hay fuente de que estas vengan siempre dentro de la tarjeta; lo decide la foto del estado de cuenta.

**T3 · Tarrito de noche.** Cambia la línea Noche de 6e9 G.
- El vidrio entre las monedas pasa a noche, igual que el de arriba.
- El contorno del vidrio queda crema en todo el frasco.
- Vale también para el lleno: cierra el pendiente «franja celeste».
- Es solo conversión de color (`noche2`), sin imágenes nuevas.
- Prueba: el vidrio claro de noche mide ≤ 1,3 × el del vacío. Con lo actual falla en 8 de 8.

**T4 · Ajustes.**
- a) `.door .val` va en `--text`: blanco de noche, tinta de día. También en Progreso. Cambia cómo se ve la puerta de 6l A F4.
- b) «Atrás» (`ob_back`) debajo de «Guardar» en la hoja de cada dato, en Idioma y en Tema.
  - En «Más» y «Tu respaldo», «Atrás» va antes de «Borrar todo», que sigue de último (6l A F5, B.4).
  - Si el campo cambió, pregunta «¿Salir sin guardar?» con «Salir» y «Seguir aquí». Son textos nuevos en ES y EN. No se reusa `sy_go`, porque en inglés dice «Continue».
  - En la hoja de un dato, el rótulo que repite el título se esconde a la vista. El lector de pantalla lo sigue leyendo.
  - q12 de qtest cambia: ya no hay «un solo botón».
- c) **Un solo candado** para hojas, confirmaciones y recorrido.
  - Fija el `body` (`position:fixed; top:-Y`). Al soltar vuelve con `scrollTo(Y)`.
  - Lleva un contador, porque el paso 2 abre «Ya pagué» con el recorrido abierto.
  - Tiene un seguro en `visibilitychange`/`pageshow` y un `try/catch`.
  - No se apoya en `touchmove`+`preventDefault`, que no frenó la página en el iPhone de Wilmer (E03).
  - **No comprobado en iPhone** (medido solo en Chromium y WebKit de escritorio, sin dedo). Riesgo conocido en Safari: fijar el `body` puede mover la barra del navegador o hacer saltar la página al soltar. Va primero a un enlace de prueba aparte.
- d) Hoja (opción 1) o pantalla dentro de la página, como Armá tu plan, con el encabezado y el logo (opción 2).
  - La opción 2 cambia 6l A F5 y 6l Q 16a, y hay que reescribir journey, nametest, márgenes y 11 casos de qtest.
  - Primero va c), y las dos opciones van a un enlace de prueba aparte.

**T5 · Recorrido.** Cambia 6l G.
- La página queda fija con el candado de T4c.
- «Siguiente»: se apagan el marco y la tarjeta, la página viaja sola (450–700 ms; antes 250–350 ms) y después se enciende el paso, con un fundido de 0,2 s. El marco no viaja encendido.
- «Saltar»: fundido de 220 ms y se suelta.
- Paso 2: se ilumina `.focus-card` entera. Un círculo gris translúcido, encima de la palabra «Ya pagué», hace como que toca. Deja de latir al primer toque.
  - Es control de interfaz, no ilustración.
  - Con «reducir movimiento», queda quieto.
  - Opciones A (repite), B (3 veces) y C (sin círculo).
- `ct_today2_b`: «La app no ve tu banco. Así baja tu deuda aquí.» / «The app can't see your bank. This is how your debt goes down here.»
- Incluye 6l S 7 (SW_BRINCO). Va después de 6 (SW_APOYADO).
- Interruptores: `SW_QUIETA`, `SW_VIAJE`, `SW_ACLARA` y `SW_PUNTITO`.
- `tourtest` «animacion» cambia en el mismo commit.

**T6 · Recibo repetido.** Opción A cambia 6l R2, R1 a y D.
- Hoy queda con el número, sin la billetera. «Ver de dónde sale ›» lleva a Tu plata y baja a «Tu mes» (`#payOrder`), con el título a la vista.
- Se quitan `shUntil()` y sus claves.
- «Tu mes» lleva «−» en las salidas.
- Cuando no alcanza, el consejo corto (`r_short_b`) va arriba en Tu plata. En EN dice «what you add on top», no «extra» (6l F).
- Pendiente:
  - Atrás vuelve a Hoy arriba; ¿a la tarjeta?
  - Probar el paso 3 del recorrido, que cambia de pestaña en medio.
  - Los atajos de ahorro y de pago quedan en Ajustes y Deudas.

**T7 · Qué falta (orden propuesto).**
1. Enlace de beta en una rama aparte de Netlify.
2. «Ya pagué» con el interés del mes (6e5 D).
3. No perder datos: pedir que instalen y recordar el respaldo.
4. «Contanos», y la guía y la encuesta al día.
5. Ingreso sin día de pago, si el barbero lo confirma.

«Mes flojo» ya existe (`ob_h3note`, `sal_hint`).

**T8 · Errores de los videos.**
- E01: `transition()` no anima con una hoja, una confirmación o el recorrido abiertos. Sin cambio visible.
- E05/E08 (salta arriba al cerrar):
  - En WebKit de escritorio no se reproduce.
  - Si sigue después de T4c, va una versión de diagnóstico solo en el enlace de prueba.
- E14: el aviso de logro espera a que cierre la hoja. Espera decisión.
- E12 se descarta: el inglés confirma que las frases van en tercera persona.
- «5 Oct 2026» en los videos: parece el iPhone de Wilmer en inglés; no comprobado.
