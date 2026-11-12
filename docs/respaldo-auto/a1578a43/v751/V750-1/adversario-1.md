# V750-1 · Emojis compuestos partidos: adversario 1

**Veredicto: aprobado.** El parche arregla lo que dice, no rompe nada que encontré y respeta las reglas. Dejo tres notas que no lo bloquean (abajo).

Base: `claude/dreamy-faraday-wt46rh` (9666926). Mi worktree venía de f4146a1 y lo moví a esa rama antes de aplicar.
- `git apply --check`: limpio. `git apply`: limpio.
- Mi parche, `adversario-1.diff`, es igual a `parche.diff`. No cambié nada.

Todo lo que corrí está en `adv1/`: `con/` (con parche), `sin/` (base v7.50), `zwj3.py`, `otro_tel.py`, `bordes.py` y las capturas.

## 1. ¿Arregla el hallazgo? Sí
Corrí el script del hallazgo (`un/zwj.py`, copiado como `adv1/zwj3.py`) contra v7.49, v7.50 y el parche:

| paso | v7.49 | v7.50 | parche |
|---|---|---|---|
| 1 bienvenida («Hola, Vale 👩‍👧») | entero | partido | entero |
| 2 Ajustes, solo el día | U+1F469 U+200D U+1F467 | U+1F469 U+1F467 | U+1F469 U+200D U+1F467 |
| 3 Cambiar solo el saldo | entero | entero | entero |
| 4 Armá tu plan, solo la cuota | entero | partido | entero |
| 5 gasto del año, solo el monto | entero | entero | entero |
| 6 .ics y CSV | entero | partido | entero |
| 7 deuda nueva | entero | partido | entero |

Captura `adv1/zwj-v751.png`: la familia sale en un solo emoji en el saludo y en la tarjeta de Hoy.

La prueba nueva `pruebas/v751/v750-1.py`:
- con el parche pasa (7 casos, sin errores de consola);
- contra la base, corrí cada caso con `SOLO=`, y los 7 fallan en su `assert`. Por ejemplo, `limpieza` da `cleanName_emojis [False×4]` y `presupuesto` da `csv_nombre False`.

## 2. ¿Rompe algo alrededor? No
Corrí 12 scripts con el parche, y 7 de ellos también con la base. Las copias de `seguridadtest` y `synctest` usan puertos al azar, y el servidor quedó apagado. Leí los valores:

| prueba | con parche | contra la base |
|---|---|---|
| campostest | rc 0. a7: «Ana», deudas limpias, `guardado/ics/csv_limpio` true, a7_viejos [True, True]. a3 «malos» siguen rechazados | **idéntico** |
| nametest | todo true, errores [] | **idéntico** |
| invariantes | i1–i8 true, idioma 779 = 779, errors [] | **idéntico** |
| presupuestotest | todo true, errores [] en las 7 listas | **idéntico** |
| journey | .ics bien formado, toggle_failures [], errors [] | **idéntico** |
| seguridadtest | todos los `*_hits` [], rechazos true | idéntico salvo el código al azar |
| wiztest | 390/360/320 sin errores | **idéntico** (ver nota) |
| synctest | 41 claves, ninguna false, errors [] | — |
| presupuestocheck | 512 escenarios, 41 948 comparaciones, diferencia máxima 0 | — |
| mathcheck | 240 escenarios con 0 diferencias; 400 nuevos con 0 | — |
| onbtest, hoytest | todas las listas de errores [] | — |

Nota sobre wiztest: `after_dismiss` me da `["pay"]` y en la corrida del arreglador daba `["pay","yearly"]`. La base me da lo mismo que el parche, y una segunda corrida con parche también. wiztest no fija el reloj, así que la diferencia viene del día y no del parche.

## 3. Reglas
- **Regla 5:** `grep -c '(?<'` da 0 en `app/index.html`, `presupuesto.html`, `guia.html`, `encuesta.html` y en la prueba nueva.
- **Regla 4:** cada línea vieja aparecía una vez en la base (cleanName 1, icsEsc 1, cleanName de presupuesto 1). En `app/` ya no queda ningún `​-‏`.
- **Regla 7, sin texto visible nuevo:** el diff de `index.html` toca solo las líneas 1159 y 1708. El diccionario I18N (≈383–1087) no cambia y la paridad sigue 779 = 779.
- **Regla 6:** el parche no agrega salidas a HTML. `esc()` sigue en los mismos lugares.
- **Invisibles literales:** 0 en los tres archivos. Todo va como `\uXXXX`.
- **Regla 10:** el motor no se toca. mathcheck y presupuestocheck dan 0.

## 4. Casos borde del arreglo

**El otro teléfono** (`adv1/otro_tel.py`):
- A activa el respaldo con una deuda «Préstamo 👨‍👩‍👧» y un gasto del año «Cumple de 👩‍💻».
- B se conecta con el código, a 320 px y de noche. Los dos nombres le llegan enteros.
- B cambia solo la cuota en Armá tu plan: el nombre sigue entero.
- A recibe la cuota nueva con el nombre entero, y `shared()` da igual en los dos.
- B recarga: sigue entero. El .ics de B lo trae entero.
- Deudas de noche a 320 px, sin desborde (captura `adv1/otro-B-deudas-con.png`).
- Con la base, el mismo recorrido deja el nombre partido en B y en A.
- El único error de consola es un 404 del respaldo. Sale igual con la base, así que no viene del parche.

**Recargar, 320 px y noche:** cubiertos por la prueba nueva y por `otro_tel.py`.

**Datos de ejemplo:** los nombres siguen iguales («Tarjeta BAC», «Préstamo Popular», …). El CSV y el .ics se arman bien.

**Sin deudas:** `remindersICS` sale antes de llamar a `icsEsc`, así que el arreglo no entra en juego.

**Lo de v7.50 se sigue quitando:** `cleanName('‮Ana\u0000\u0007​‌‎‏⁦‪')` da `'Ana'`.

## Notas que no bloquean
También las vio `/code-review` (nivel bajo), que corrí sobre el diff. Lo medí con `adv1/bordes.py`.

**N1 · Un nombre hecho solo de U+200D ya no queda vacío.**
- v7.50: la deuda queda «Nueva deuda» y Hoy dice «Hola».
- Con el parche: la deuda queda con un nombre invisible y Hoy dice «Hola, ‍».
- No lo cuento como regresión de fondo, por tres razones:
  - v7.49 hacía lo mismo.
  - v7.50 ya deja pasar U+2060 solo («Hola, ⁠»), igual que U+FE0F, U+3164 y U+00AD.
  - En el iPhone no se escribe un U+200D suelto: hay que pegarlo.
- Si se quiere cerrar, es un cambio aparte, como ya propuso el arreglador: «si no queda nada que se vea, el nombre queda vacío». Se puede hacer sin lookbehind, quitando los U+200D del principio y del final.

**N2 · En el presupuesto, `cut()` puede partir un emoji compuesto que cae justo en el tope (20 o 40).**
- «Valentina María 👨‍👩‍👧» cortado a 20 da «…👨‍👩‍»: dos personas y un U+200D suelto.
- v7.50 daba «…👨👩👧»: tres caritas sueltas.
- Las dos salen partidas, y ninguna deja media letra («�»), que era lo de g7-A6.
- En `index.html` el parche hasta mejora un caso: 27 letras más la familia, cortado a 30, ya no deja «�» (v7.50 sí); deja «👨» y un U+200D suelto. Con 29 letras, los dos dejan «�», como antes.
- Si algún día importa, la salida es cortar por grafema con `Intl.Segmenter`. Va aparte.

**N3 · Spec, nota v7.50 a7** (regla 1, para cuando se arme v7.51).
- Dice «sin caracteres de control ni invisibles». Ahora U+200D se queda.
- Hay que agregar «salvo U+200D, que une los emojis compuestos (v7.51)». El arreglador ya lo dejó anotado y no lo editó para no chocar con R2.
- El caché de `sw.js` tampoco se subió. Va una vez al armar v7.51.

## Skills
- Usé `code-review` (nivel bajo, sobre el diff sin commitear). Encontró N1 y N2. Los medí y los dejo como notas.
- No aplicaban: artifact-design, dataviz, docs, docx, pdf, xlsx y los demás. No hay página, gráfico ni documento que entregar; el informe va en .md porque la tarea pide este archivo.

## Cómo llegué aquí
- **Supuse** que «la base» era 9666926. El worktree venía de un commit viejo y lo moví con `reset --hard` antes de aplicar.
- **Lo que más pesé:**
  - Comparar contra la base con los mismos scripts, para que «idéntico» quiera decir algo.
  - Probar el recorrido del otro teléfono de punta a punta, porque el hallazgo decía que el nombre partido viaja.
- **Dónde tengo dudas:**
  - El dibujo de los emojis lo vi en Chromium de Linux, no en un iPhone. El dato sí es seguro: el U+200D ya no se borra.
  - No probé un teléfono en v7.50 sincronizando con otro en v7.51. El de v7.50 seguiría partiendo lo que edite hasta que se actualice, y eso el parche no lo puede evitar.
- **Sesgos posibles:**
  - El hallazgo, el arreglador y `/code-review` apuntan en la misma dirección, y eso empuja a aprobar. Por eso busqué casos donde el parche quedara peor que v7.50.
  - Encontré dos (N1 y N2). Los dos son de borde, y v7.50 ya tenía el mismo tipo de defecto con otros caracteres. Los pesé como notas y no como rechazo; otro revisor podría pesar N1 más.
