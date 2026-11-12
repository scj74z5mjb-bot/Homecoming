# CIERRE v7.58 · «Textos» (proto/v758)

## Commits de esta ronda (sobre 76a320f)
- 823dc5c · Adversario 3: el paso 4 ya no dice «tanto por la más pequeña como por la más cara» con la tasa «No la sé» o empatada; dice el texto aprobado W6 «Con los pagos de este mes, es la más pequeña.» Prueba `v758c.py` (500 escenarios al azar, ES y EN): falla con 76a320f, pasa; con la tasa clara la frase de siempre sigue (control).
- 15b76bc · Adversario 5 (regla 7): Hoy junta los nombres de las compras a cuotas con la clave `list_and` (ES y EN), no con `Intl.ListFormat`. «Ropa y Internet» (antes «Ropa e Internet»). Prueba `v758d.py`: falla con 76a320f, pasa.
- Push a proto/v758 hecho tras cada commit. El caché sigue en `homecoming-v7.58` (5f7eaca); no cambió, así que no hubo otro commit de caché.

## Atribución de los commits
Los trailers de esta ronda llevan `el modelo rápido` (el que pide el sistema de la sesión y el modelo real que trabaja), no `el modelo grande` como decía la orden. No reescribí los 19 commits ya publicados. Wilmer decide si importa.

## Lo que NO se arregló y por qué
- Hallazgo 1 / p20 (W3 y W7): son solo spec, y el spec con 6l vive en `claude/dreamy-faraday-wt46rh` (prohibida). El spec de esta rama no trae 6l. Frases a pegar allá: abajo.
- 4 (tocar un tipo en «Todas mis deudas» cambia «Pago al mes»), 6 («36 %» vs «36%»), 7 (D3 «El día de pago, en este orden» vs spec «sin efecto»), 9 (iconos a 331 px en WebKit, ya pasaba), gusto de la hoja a 320 y los botones de «¿Salir sin guardar?»: de gusto o de Wilmer, ver abajo.
- 8 (ramas muertas `wiz-pick` en campostest y v751): pasan; no se tocan.
- 10 (tuitest u15 en WebKit): inestable, pasa una vez y falla otra con el mismo código (vi las dos); falla también con 10ded26.
- `hero_free` y `hero_all_done` conservan «hasta que te paguen» pero no se usan; no se tocaron.

## Suite completa (Chromium; dos corridas en paralelo, reloj fijo)
Verde: invariantes, journey, onbtest, wiztest, v710, achtest, mathcheck, stktest, nametest, hoytest, v725test, v727test, v729test, v734test, synctest, v740test, presupuestocheck, presupuestotest, syncfix, seguridadtest, botonestest, margenestest, campostest, listatest, etiquetadtest, anillotest, cazatest, ntest, primerusotest, paso3test, ttxttest, cuotastest, v751test (38 de 38), qtest, rtest, cambiartest, iniciotest, tourtest, v758b, v758c, v758d.
Rojo: `v758test` p20 (solo spec, W3 y W7; los otros 21 casos pasan) y `tuitest` u15 WebKit (inestable, preexistente).
Salida: `scratchpad/build758/fix/{A,B}.sum` y `fix/d/`.
No comprobado en iPhone ni Safari reales.

## Reglas que salieron al construir (para pegar en el spec)
1. Una frase que dice «la más cara» solo sale cuando la tasa de arriba es clara (`topUnclear` falso); con «No la sé» o empate se dice solo lo que se sabe (la más pequeña con los pagos de este mes).
2. Un texto que junta nombres de deudas con «y» lo hace con una clave del diccionario (`list_and`), no con `Intl.ListFormat`: cambia con el navegador («e» antes de «i», coma de más en inglés) y no existe en Safari viejo.
3. Cuando se arregla una rama de un texto (plain), buscar las otras ramas que dicen lo mismo (la de «pagos de este mes» seguía diciendo «más cara»).

### Frases del spec para W3 y W7 (aplicar en claude/dreamy-faraday-wt46rh)
- W3: en 6l R, «a 360 y 320 px el marco del recorrido puede dejar el total afuera» pasa a «en pantallas bajas (menos de unos 740 px de alto) el marco puede dejar afuera las últimas filas y el total».
- W7: en 6l S, D9 y «Detalles fijados al construir v7.56», «un préstamo al 0 % cuenta como hoy» pasa a «un préstamo al 0 % es deuda sin intereses: si las demás son compras a cuotas, las horas de Hoy cuentan todo». Con eso `v758test` p20 queda verde.

## Filas para el registro de errores de docs/ESTADO.md 7b
| Error | Cómo se escapó | Regla que lo evita |
|---|---|---|
| El paso 4 decía «más cara» con la tasa «No la sé» o empatada (rama «pagos de este mes») | T7/W4 se arreglaron solo en la rama `plain`; nadie buscó las otras ramas con la misma afirmación | Al corregir una frase, listar todas las claves que afirman lo mismo y probarlas con un barrido al azar (v758c) |
| Nombres unidos con `Intl.ListFormat`: «Ropa e Internet», coma de más en inglés | Se usó la API del navegador para evitar escribir una clave; la prueba solo usó nombres que no cambian | Regla 7 incluye unir nombres: clave del diccionario; probar con nombres que empiecen con «i» y con tres nombres en inglés |
| 19 commits con otro nombre de modelo en el trailer que el pedido | La orden y el sistema de la sesión decían cosas distintas y nadie lo avisó al empezar | Si la orden y la sesión no coinciden en el trailer, decirlo en el primer commit |
| p20 rojo en la entrega: dos cambios solo de spec en una rama que no trae el spec | El alcance incluía spec y la rama de trabajo no tiene 6l | Antes de aceptar un alcance con spec, comprobar en qué rama vive el spec |

## Necesita a Wilmer (corto)
1. **Textos «de las que anotaste» (14 en ES, 15 en EN)**: solo aprobaste una frase; el resto lo escribió el constructor. Recomendada: leerlos antes de `beta`.
2. **Tres nombres en inglés**: «A, B and C» (hoy) o «A, B, and C». Recomendada: la de hoy, sin coma.
3. **D3 «El día de pago, en este orden»**: el spec (l. 982) dice «sin efecto» para ese cambio y v7.58 lo hizo. Opciones: dejarlo (recomendada, ya aprobaste P3 A) o volver a «Cuando te pagan, en este orden».
4. **«Todas mis deudas»: tocar el tipo cambia «Pago al mes»** a «Cuota al mes» o «Pago mínimo al mes». Opciones: dejarlo (recomendada: es lo normal del tipo) o fijar «Pago al mes» para esa deuda.
5. **«36 %» (paso 4) y «36%» (Tu plan)**: unificar. Recomendada: «36 %» en español y «36%» en inglés en las dos.
6. **Hoja «Anotar un pago extra» a 320 px**: el título se parte en dos líneas. Recomendada: dejarlo.
7. **Botones de «¿Salir sin guardar?»**: lado a lado a 390, en columna a 360 y 320. Recomendada: dejarlo.
8. **Trailer de los commits**: el modelo rápido 5.5 vs el modelo grande (arriba).
9. Pegar W3 y W7 en el spec de `claude/dreamy-faraday-wt46rh` (frases arriba).
