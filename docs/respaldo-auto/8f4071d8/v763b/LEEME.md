# Pruebas de la v7.63: puntos 11, 14, 16 y 17 del spec 8e

Las pruebas salen del spec (punto 8e, decidido el 17 oct, y 8c, viñetas 1, 3 y 6). No se leyó el código de la app para escribirlas. De la app solo se usa lo que hace falta para llegar a cada pantalla: el estado en localStorage, Deudas, «+ Agregar una deuda», Armá tu plan y el recorrido.

Van en `pruebas/v763/`. Importan `lista6l/_comun.py` con `sys.path` relativo a `pruebas/`. Reciben la carpeta de la app por argumento o con `APP=`.

```
cd pruebas
export CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome
python v763/t11.py ../app        # y otra vez con FONTCONFIG_FILE=$PWD/letra-angosta.conf
python v763/t14.py ../app
python v763/t16.py ../app
python v763/t17.py ../app        # SOLO=17-d3 corre un caso
```

Cada prueba:
- imprime un JSON por caso (`ok_*`, `ok_control_*`, `info_*`, `errores*`);
- termina con `assert`;
- usa un reloj fijo: viernes 2 oct 2026, 10:00 en Costa Rica.

Un `ok_control_*` que falla quiere decir que la prueba no llegó a medir lo que busca. En ese caso no es un fallo del punto.

## Cómo se mostró que cada prueba puede fallar

- **Hoy:** `w762/app` (v7.62), sin tocar.
- **Copia:** `v763b/copia/`. Es la v7.62 con el cambio mínimo de los cuatro puntos, cinco líneas en total. La hice solo para ver pasar las pruebas: **no es la implementación** y no hay que copiarla. Por ejemplo, el cambio del 14 cambia el id de la línea de Tu plan, y eso puede tocar otras pruebas.
- **Mutación:** `v763b/mut/mNN/`. Es la copia con el punto NN hecho a medias o pasado de largo.
- Los cambios están en `_sondeo/cambiar.py`. Cada texto viejo aparece una sola vez.
- Las salidas completas están en `_sondeo/corridas/`.

Todas las corridas terminaron sin errores de consola.

## t11 · «sept.» en la caja «Terminás» (11 · B)

**Qué mide.** En el paso 5 de Armá tu plan, a 320 px, mira los 12 meses cortos en español y en inglés:
- setiembre dice «sept. 2027» en español y sigue «Sep 2027» en inglés;
- los otros 11 meses no cambian.

Mide también que cada fecha cabe en un renglón, dentro del relleno de la caja, y que la página no se desborda.

El caso `11-largo` arma dos compras a cuotas y mira dos cosas:
- «Terminás» dice «sept. 2028»;
- el nombre largo sigue igual: «Ropa queda en cero en septiembre de 2027» / «Ropa reaches zero in September 2027».

| App | Letra del contenedor (Inter) | Letra angosta (Liberation Sans) |
|---|---|---|
| Hoy | FALLA `ok_11_es_k12_dice` («sep. 2027») y `ok_11_largo_es_dice` («sep. 2028»). El inglés pasa. | Igual |
| Copia | PASA. «sept. 2027» en un renglón, con 16,5 px de aire (el spec dice 16,5) | PASA, 22,8 px |
| Mutación m11: «Sept» también en inglés | FALLA `ok_11_en_k12_dice` («Sept 2027») y `ok_11_largo_en_dice`. El español pasa. | — |
| Mutación m11b: la copia con `letter-spacing:5px` en la fecha | FALLA `ok_11_es_k12_un_renglon` (2 renglones) y `k08`. El texto está bien: falla solo la medida. | — |

**Supuestos.**
- Un préstamo al 0 % de ₡30,000 × k, con ₡30,000 al mes y pago el día 5, termina en el mes k. Octubre de 2026 cuenta como el 1, así que k = 12 cae en setiembre de 2027. Lo comprueba el control «en k meses».
- Los otros meses cortos son los de `v7602test.py`.
- «Sin tocar el borde» quiere decir que el texto queda dentro del relleno de la caja, en un solo renglón.
- La caja es la segunda `.wz-stat` de `.wz-top`, con el rótulo «Terminás» / «You finish».
- El nombre largo se mira solo en la cajita «queda en cero».

No comprobado en iPhone: la letra de Apple no está en el contenedor.

## t14 · el recorrido de Deudas en un paso con lo de más en ₡0 (14 · A)

**Qué mide.** Arma dos deudas con mínimos de ₡35,000 y un pago de ₡35,000 al mes. En pantalla, Tu plan dice «Lo de más ₡0».

El recorrido de Deudas tiene que tener un solo paso: «Tu plan», «1 de 1», «Listo». Nunca sale «A cuál le toca primero». Se mide dos veces: cuando sale solo al entrar y cuando se abre con «¿Cómo funciona esta pantalla?». También se mide en inglés («1 of 1», «Done»).

Controles:
- con ₡50,000 al mes («Lo de más ₡15,000») siguen saliendo dos pasos, y el segundo es «A cuál le toca primero», en español y en inglés;
- con solo compras a cuotas sale un paso, como hoy.

| App | Resultado |
|---|---|
| Hoy | FALLA `14-cero`: sale «1 de 2» y el paso 2 «A cuál le toca primero», en español, en inglés y con la puerta. `14-control` pasa. |
| Copia | PASA los dos casos, con las dos letras |
| Mutación m14: el paso 2 no sale nunca | `14-cero` pasa. FALLA `14-control`: con ₡15,000 de más sale «1 de 1». |

**Supuestos.**
- El recorrido sale solo cuando `S.tips` no tiene «debts», como en `tourtest.py`.
- Los pasos se cuentan tocando «Siguiente» hasta que el recorrido se cierra.
- Los textos del paso 2 son los que copia 8c.
- «Queda en un paso» se lee como hoy con solo compras a cuotas: «1 de 1» y «Listo».
- No se prueba un pago menor que los mínimos: el spec no dice qué pasa ahí.

## t16 · `ct_debts1_b` (16 · A)

**Qué mide.** En el paso 1 del recorrido de Deudas («Tu plan»), el texto tiene que ser exactamente:
- «Cuánto pagás al mes, si seguís así.»
- «How much you pay each month, if you keep going.»

Se mide con lo de más en ₡15,000 y en ₡0. También se mira la clave en I18N, solo de apoyo.

| App | Resultado |
|---|---|
| Hoy | FALLA `16-es` y `16-en`: sigue «…y el mes en que terminás…» / «…and the month you finish…» |
| Copia | PASA, con las dos letras |
| Mutación m16: solo el español | `16-es` pasa. FALLA `16-en`. |

**Supuestos.**
- El paso 1 se reconoce por «1 de…» / «1 of…» y por el título «Tu plan» / «Your plan».
- La frase se lee de `#tourB` y tiene que ser exacta, con el punto final.

## t17 · deshacer y rehacer en un monto (17 · A)

**Qué mide.** Usa el teclado de verdad:
1. escribir «500»;
2. Ctrl+A y escribir «0»;
3. Ctrl+Z tiene que dar «500»;
4. Ctrl+Shift+Z tiene que dar «0»;
5. después, escribir «7» tiene que dar «7»: D3 sigue funcionando sobre ese «0».

Se prueba en dos campos:
- el saldo de Deudas › «+ Agregar una deuda» (`17-deudas`);
- «¿Cuánto debés hoy?» del paso 1 de Armá tu plan (`17-plan`).

Control `17-d3`: con el campo en «0», escribir «5» delante o detrás del 0 deja «5». Es la regla D3 de hoy.

| App | Resultado |
|---|---|
| Hoy | FALLA `17-deudas` y `17-plan`: deshacer da «50», rehacer da «50» y después sale «507». `17-d3` pasa. |
| Copia | PASA los tres, con las dos letras |
| Mutación m17: D3 apagada entera | FALLA `17-d3`: delante da «50» y detrás «05». También falla `d3_despues_de_rehacer`, que da «07». Con D3 apagada, deshacer da «500»: sin el control, esta mutación pasaría. |

**Supuestos.**
- En la v7.62, «+ Agregar una deuda» de Deudas rotula el campo «Saldo actual». El que dice «¿Cuánto debés hoy?» es el de Armá tu plan. El pedido habla de «¿Cuánto debés?», así que se prueban los dos. Los campos se buscan por su `<label>`.
- Rehacer es Ctrl+Shift+Z, que es el atajo de Chromium en Linux.

No comprobado en iPhone (agitar o deslizar con tres dedos) ni en WebKit.

## Qué más hay en `v763b/`

- `_sondeo/`: los sondeos que usé para ver la pantalla (`s1.py`–`s3.py`), `cambiar.py` y las corridas.
- `_arbol/pruebas/`: un árbol para correr las pruebas desde el scratchpad. Tiene copias de `lista6l/_comun.py`, `fechaquieta_ref.py` y `letra-angosta.conf`, y el enlace `v763 → v763b`. Las pruebas se corrieron con `PYTHONDONTWRITEBYTECODE=1`, para no escribir en `w762`.
- `leer.py`, `rep.py`, `base.txt` y `p07.txt` ya estaban antes y no son de estas pruebas. Ojo: `rep.py` escribe en `w763`.

Al repo van solo `t11.py`, `t14.py`, `t16.py`, `t17.py` y este archivo.
