# CRITICA.md · crítica de `v758test.py` (v7.58 «Textos»)

Quien critica no es quien escribió las pruebas ni quien construye. Todo lo de abajo se corrió; lo que no, dice «no comprobado». Líneas del spec = `docs/HOMECOMING-v7-SPEC.md` de `claude/dreamy-faraday-wt46rh` @ cf005bb; «PW» = `docs/investigacion/2026-10-03/lista-6l/para-wilmer.md`.

## 1. Contra la base (10ded26) y contra la referencia

Corridas finales en `corridas/v2_base_10ded26.*` y `corridas/v2_referencia.*`.

- **Base:** 38 corridas (Chromium 21, WebKit 17). 37 fallan, todas **por valor** (cero excepciones, cero errores de consola). Pasa solo p17 (control de `plan_first_only`, que ya estaba bien). p22 (añadida después) también pasa con la base: es control de la regla 5.
- **Todos los `ok_control_*` están en verde con la base** (se comprobó con un analizador sobre el JSON): lo nuevo que se añadió como «control» de verdad no cambia con v7.58.
- **Referencia:** Chromium 21/21; WebKit 15/17. Los dos rojos son reales (D5 en inglés a 320 px: alto distinto de los dos botones, p13 y p14).
- **p20** falla con el spec actual por valor (W3 y W7 sin corregir) y pasa con `tmp/spec_ref.md`.
- Un hallazgo menor de las pruebas viejas: el log guardado `corridas/referencia_chromium.stderr.txt` mostraba p11 en rojo; era de una referencia anterior (p11 pasa con la actual).

## 2. ¿Cada aserción dice lo que dice el spec?

| Caso | Spec (línea) | Veredicto |
|---|---|---|
| p01 | 6l S arreglo 1, l. 1011 «Su hoja y su formulario dicen «Pago al mes» (T1)»; PW 1 | Bien. Solo la deuda de la bienvenida; el préstamo tuyo sigue con «Cuota» (l. 1012). |
| p02 | PW 5 (T5); l. 1033 (lista 1–31) | Bien. El alcance no nombra T5; lo cubre «T1–T8 sí a todos» (l. 1004). |
| p03 | arreglo 9, l. 1030–1032; PW 2 | Bien. **Faltaba** un control de que el tope es solo de la compra a cuotas (una tarjeta con intereses sigue anotando más que su saldo). Añadido. |
| p04 | PW 2 (T2), l. 1031 | Bien. |
| p05 | D10 l. 1068; P5 l. 1004 | Estaba floja: el regex EN buscaba «extra money **came** in» y el texto viejo es «Did extra money **come** in?». Corregido. |
| p06 | D3 l. 1055; P3 A l. 1004; PW 3 | Bien en las 15 claves, pero (a) EN de `wi_job_r` solo pedía «sin salary»; PW dice «With no income, …»: ahora lo exige; (b) no miraba claves olvidadas: ahora ninguna otra clave conserva «te pagan», «Sin salario», «when you get paid», etc. (salvo `hero_free`/`hero_all_done`, sin uso: spec l. 1615); (c) «Hoy te pagan → Día de pago» del calendario no se miraba en la salida: ahora se lee `remindersICS()`. |
| p07 | D8 l. 1065–1066; PW 4 | Cuenta bien (max(antes, pagos nuevos + lo de más)). Faltaba: segunda deuda seguida (110,000), «si cambia» (pago 0 no avisa, ni cambia), y sin lo de más (70,000). Añadidos. |
| p08 | D7 l. 1061–1062; PW 6 | Bien. La fila «Tus cuotas…» queda fuera (v7.59). |
| p09 | D6 l. 1060 + P7 l. 1004; cierre (4) l. 1205 | Bien, pero solo probaba el salario. Añadido: el nombre (texto) y el día de pago (lista) también preguntan; el mismo día de pago no es cambio (v7.43). |
| p10 | arreglo 11 l. 1037; W4 l. 1822; spec prueba 3 | Bien, pero el único control de «tasa clara» era de 3 deudas: «siempre ‹Es la más pequeña.›» con 2 deudas pasaba. Añadido el control con la pareja de W4 sin «No la sé». |
| p11 | W5 l. 1823; spec prueba 4 | Bien. Faltaban dos controles de lo que W5 **no** toca: empate con órdenes iguales (la base ya dice «la más pequeña… cuestan casi lo mismo») y tasa clara sin empate («la más cara»). Añadidos. |
| p12 | W6 l. 1824; spec prueba 5 | Bien. Faltaba el control de la más pequeña a la vista. Añadido. |
| p13 | D5 l. 1056–1059, arreglo 3 l. 1015; T8 | Bien. «Mismo tamaño ±1 px» es decisión de la prueba (no está en el spec) y ya demostró que sirve. |
| p14 | D5/T8; PW 8 | Comprobaba rótulos, **no** que cada uno haga lo que dice. Añadido: se toca, se termina y se mira `S.method` (cuatro rótulos). |
| p15 | W8 l. 1826; spec prueba 6 | Bien. Pasaba de forma vacía si la píldora se escondía siempre; añadido control a 640 y 844 px (la píldora sigue saliendo). |
| p16 | cierre (1) l. 1205 | Cubre la rama «más pequeña». **La rama «más cara» no tiene prueba de pantalla** (no hay texto aprobado ni en ES ni en EN, y en los escenarios que probé el texto de «la más cara» ni sale con la tasa supuesta de la bienvenida). Solo el conteo ≥ 10 de claves con «de las que anotaste» la toca. |
| p17 | cierre (2) l. 1205 | Control, bien. |
| p18 | spec prueba 8; regla 7 | Bien. |
| p19 | l. 1864 «Caché … en un commit propio» | El valor, sí. Que sea «un commit propio al final» no lo puede ver una prueba. |
| p20 | W3 l. 1821, W7 l. 1825 | Frase de W7 ahora entera (antes bastaban dos pedazos sueltos). Si la carpeta `docs/` de la app no trae 6l, ahora busca el siguiente spec que sí la traiga en vez de fallar con «no encontrada». |
| p21 (nueva) | CLAUDE.md regla 6 | Los textos nuevos con `{name}` van a `innerHTML`; un `esc()` olvidado no lo vería ninguna otra prueba. |
| p22 (nueva) | CLAUDE.md regla 5 | Chromium y WebKit actuales entienden `(?<`; ninguna prueba de pantalla lo vería. |

## 3. Alcance: ¿falta algún punto?

Cubierto: T1–T8, 1 (hoja), 9, D10, D3, D8, D7 frase, D6 (+P7), 11/T7, D5 con 3, W3–W8 (W3 y W7 en el spec), «de las que anotaste», atrás con dato sin guardar, `plan_first_only`, paridad, caché, y las reglas 5 y 6.

No tienen caso (y está bien): D1 texto (v7.59), T9, P2 b, pago a medias, U2, W1, W2, fila de cuotas (v7.59), coma de miles (v7.60), «dólares desde $10» (3 del cierre, no está en el alcance dado).

**Huecos reales que quedan:**
1. «de las que anotaste», rama «más cara»: sin prueba de pantalla (ver p16). La referencia solo rellena claves de mentira para pasar el conteo: el conteo se puede cumplir sin traducir bien, así que **hay que mirar los ~14 textos a ojo** (EN sin aprobar).
2. D5 cuando los dos órdenes coinciden por completo («Da casi igual…», una sola deuda posible): el spec no dice cuántos botones; la referencia deja uno. Sin caso.
3. Regla 7 (frases armadas con pedazos): la referencia une los nombres con un « y » / « and » puesto en el código (`joinY`). Una prueba de pantalla no lo ve; el revisor debe pedir una clave del diccionario.
4. Cierre (1) pide «unos 14»; la prueba pide ≥ 10 (margen para el que construye).
5. Regla 3 del commit propio, regla 12 y los mensajes de commit: no son comprobables aquí.
6. Nada en iPhone ni en Safari real; el gesto atrás es `history.back()`.

## 4. Dos implementaciones equivocadas por punto: ¿se atrapan?

Mutantes hechos a mano sobre la referencia (carpeta `crit/mut/`, no se entrega), corridos con la versión **original** de la prueba y con la **corregida** (solo Chromium, caso del punto):

| Mutante (qué hace mal) | Original | Corregida |
|---|---|---|
| p03 · el tope se aplica a todas las deudas, no solo a cuotas | atrapa (control 0 %) | atrapa (0 % y tarjeta) |
| p05 · EN deja «Did extra money come in?» en `wi_extra_how` | **pasa** | atrapa |
| p06 · EN `wi_job_r` dice «With no pay,» | **pasa** | atrapa |
| p07 · el aviso «Tu pago al mes pasa a…» sale siempre | **pasa** | atrapa |
| p09 · el atrás pregunta solo con el salario | **pasa** | atrapa |
| p10 · «Es la más pequeña.» siempre | atrapa (por el control de 3 deudas) | atrapa (también 2 deudas ES y EN) |
| p11 · `plan_aval_tie` con empate aunque los órdenes coincidan | **pasa** | atrapa |
| p12 · «Con los pagos de este mes…» siempre que gana la bola de nieve | **pasa** | atrapa |
| p14 · rótulos «Siempre por la más cara» y «Pasarme…» con el camino cambiado | **pasa** | atrapa |
| p15 · la píldora se esconde siempre en Hoy | **pasa** | atrapa |
| p21 · botón «Por {name}» sin `esc()` | (no existía) | atrapa |
| p22 · `(?<=x)` en index.html | (no existía) | atrapa |

Ya atrapados antes (por razonamiento y por los casos): p01 (solo hoja o solo formulario, o cambiar también el préstamo tuyo), p02, p04, p08 (singular en plural, nombres de más), p13 (los dos botones llenos, o el título «Te sugiero» al revisar, o que el toque no avance o no guarde).

Mutantes que **no** hice, con razón: p07 «mayor entre antes y nuevos» contra «antes + nuevo pago» son la misma cuenta mientras el pago al mes no sea menor que los pagos; no hay prueba que los distinga y no hace falta.

## 5. Fragilidad de tiempos

- **p15** muestrea 62 veces con 110 ms reales (≈ 7,5 s) contra la vida de 6,5 s de la píldora. Con la máquina cargada el muestreo se alarga, no se acorta: no da falsos verdes por eso. Los 20 muestreos de los controles caen dentro de los 6,5 s. No es una prueba para correr en paralelo con otra (mide tiempo real; el reloj de Playwright no se detiene).
- Muchas esperas fijas (`esperar 500–900 ms`) después de tocar. Los casos p03, p05–p07, p09–p12, p14, p15 y p21 se corrieron dos veces contra la referencia en Chromium (una suelta y otra en la corrida completa) con el mismo resultado; la suite completa se corrió una vez por motor, no más: **la estabilidad entre corridas completas no está medida**. En una máquina mucho más lenta, p09 (atrás con `history.back()`, 800 ms) es la más expuesta.
- Puertos al azar entre 20000 y 60000, un servidor por caso; sin choques.
- p13/p14 en WebKit a 320 px: el rojo es del producto (alto distinto), no de la prueba.
- Duración: Chromium ≈ 9 min, WebKit ≈ 7 min en 4 núcleos; un navegador a la vez.

## 6. Qué se cambió en las pruebas (sin bajar la exigencia)

Solo se añadió o se endureció; ninguna aserción se quitó ni se aflojó. `v758test.py`: p03, p05, p06, p07, p09, p10, p11, p12, p14, p15, p20 más estrictos o con controles nuevos; casos nuevos p21 y p22. `LEEME.md` al día. Salidas nuevas en `corridas/v2_*`.
