# Tanda 4 de Kimi, el cierre: revisión

21 nov 2026, Revisión. Pedido de la directora a las 9:28 a. m. (hora de Costa Rica). Repo `jubilant-fishstick`, rama `kimi/tanda4`, punta `9f3f628`. Son 10 commits después de la Parte G (`3867dc4`).

No corrí código de Kimi en su repo. Leí sus cambios y sus salidas con `git show`. Lo que medí de la tanda, lo medí con la app de Homecoming y con guiones propios. La unión en la v8 (al final) ya trae su código: esa sí la corrí, con pruebas de Homecoming. Las versiones:
- **La base de Kimi:** `0e1dd9fe`, la v8 del 18 nov. Su `tanda4/prompt.md` (línea 21) dice que partió de ahí. Su commit `a999865`, el anterior a su unión, tiene la misma app, salvo un número de teléfono que Kimi cambió por uno de relleno.
- **La v8 de hoy:** `f368f892`, 85 commits después de la base. Desde entonces la rama solo cambió el prompt de la tanda 5.
- **La v7.116:** `6d1f6e2d`.

H9 y F4 los revisaron dos revisores en contexto nuevo, con el esfuerzo más alto, porque son matemática. Después, otro revisor leyó este informe entero; lo que encontró está corregido aquí.

## Resultado

| Parte | Qué dice Kimi | Lo que hallé |
|---|---|---|
| H9 «Partir lo que se ve» (`46f1841`) | 15 de 15, 3 mutantes mueren, regresión verde | **La cuenta está bien.** La prueba no atraparía dos errores posibles (abajo). Queda una duda que decide Wil. |
| F4 fecha quieta (`ea18bea`) | seis corridas verdes | **El arreglo sirve.** La causa escrita es en parte falsa, una cuenta del ejemplo está mal y quedan 3 archivos con el mismo problema. |
| H, quitar `achMissText` (K069) | 10 de 10 y 105 de 105 | **Bien.** Quedan 0 usos de la función y de las 7 claves en la app y en `v8/`. Las claves salen en español y en inglés. |
| I, cierre de la tanda 3 | k101 32/32 → 30/32, k106 22/22 → 0/22, Q57 24/24 | **Son mutantes que mueren, no pruebas rotas.** Pero k101 y k106 no están en ninguna rama (abajo). |
| Fallas «viejas» | t65-wi, legal, ajustes45, sinperdidas | **t65-wi y sinperdidas ya fallaban en la base de Kimi.** Legal falla por el repo de Kimi, no por la app. Ajustes45 entra con donar: no es vieja. |
| La unión en la v8 (`cfb8a11e`) | El constructor: 18 de 18 pruebas salen 0 | **La app queda igual en lo que medí.** Tres pruebas quedaron más débiles; las arregla el constructor (abajo). |

## H9: la cuenta

Lo que decidió Wil en la tarjeta de Revisión «¿Cómo partimos «Me entra más» entre el plan y vos?» (20 nov a las 11:53 p. m., hora de Costa Rica): «El plan se lleva la mitad de lo que dice «Más al mes», hacia abajo, y lo que sobra va a «Para vos».»

El código nuevo: `M = Math.round(amt)`, «Va al plan» = `Math.floor(M/2)`, «Para vos» = `M − Math.floor(M/2)`. `simulate` sigue con la mitad exacta (`amt/2`). El diff es una sola línea.

Lo que comprobó el revisor (las salidas están en `salidas/h9/`):
- **La regla de Wil, escrita aparte con enteros, contra la línea de Kimi transcrita a mano:** 10,592,209 de 10,592,209 iguales en una grilla completa: salarios con y sin céntimos, 1 a 100 %, M de 0 a 2,000,000. Al azar: 325,647 de 325,647 con la semilla 916, y lo mismo con la semilla 17. En todos, las dos partes suman M y «Para vos» es igual a «Va al plan» o uno más.
- **La comparación puede fallar:** con «M» redondeado hacia arriba, 1,843,094 de 3,998,200 casos de la grilla salen distintos; con el plan llevándose la mitad hacia arriba, 1,983,049 de 3,998,200 (`control_mutantes.txt`).
- **`money` muestra M:** `money` es `(Math.round(n)||0).toLocaleString('en-US')`. Nunca muestra céntimos y redondea el ,5 hacia arriba, igual que `Math.round`. 33,060 de 33,060 iguales.
- **En pantalla:** la regla, escrita por el revisor y puesta en la v7.116, da 50 de 50: 14 con los 7 casos de Kimi y 36 con casos del revisor, en español y en inglés.
- **El spec:** los ejemplos dan 7 de 7 y las filas de la tabla 5 de 5. Esta cifra no tiene salida guardada.

### Errores de H9

1. **Medio. La prueba `h9_mas.py` no atraparía dos errores posibles.** Sus 7 montos son enteros o terminan en ,5. El revisor armó dos mutantes: M con `Math.ceil(amt)`, y «Para vos» = `Math.ceil(amt/2)`. Los corrió con su propio arnés (`correr.cjs`), no con `h9_mas.py`. Con los 7 casos de Kimi pasan: 14 de 14. Con casos de fracción menor que ,5 fallan: 24 de 36 cada uno. Es justo el error que H9 arregla. Con salario ₡1,000,004 al 10 %, «Más al mes» dice ₡100,000 y esos mutantes muestran ₡50,000 + ₡50,001. **Arreglo:** agregar casos con fracción menor y mayor que ,5. Ejemplos: ₡1,000,004 al 10 %, ₡450,000.50 al 3 %, $1,000.12 al 10 % y ₡1,000,049 al 1 %.
2. **Bajo. «Regresión completa verde» dice más de lo que se corrió.** Según las salidas, 6 de 6 corridas verdes: mathcheck, invariantes, bu_todo, k104, bu_ysi y armar. Pero fuera de `h9_mas.py` ninguna lee «Va al plan» o «Para vos» con un monto impar. `t65-wi.py` es la única que lee las tres cajitas, y su salida de Kimi (`kimi-f/errores/d5/t65_wi_despues_h9.txt`, commit `73459785`, 20 nov a las 11:14 p. m.) es de antes del H9 final (`46f1841`, 21 nov a las 2:43 a. m.). Tampoco se corrió `v8/ysi.cjs`.
3. **Bajo. El spec, la prueba y el informe dicen «Wil y revisión independiente».** La decisión es solo de Wil. Los 10 commits los firma «Revisor independiente»: es el nombre con el que firma Kimi, así que esa revisión es del mismo autor. Falta la hora y la cita, como en el resto del spec.
4. **Bajo. El caché no sube.** `app/sw.js` sigue en `homecoming-v8.0-vista7` desde la Parte G, y H9 cambia cifras que se ven (regla 3). El nombre final lo pone quien una.

### Una duda de H9 que decide Wil

«Terminás antes» sale de la mitad exacta, y «Va al plan» muestra la mitad redondeada hacia abajo. A veces los meses cambiarían si la cuenta usara lo que se ve: en 36 de 1,888 estados al azar en dólares y en 0 de 1,903 en colones. Antes de H9 era casi igual: 29 de 1,888 en dólares. Un ejemplo en dólares: salario $50, 1 %, deuda $1,000 al 0 %, pago $10. Se ve «Más al mes $1 · Va al plan $0 · Para vos $1 · Terminás antes 2 meses». Wil no votó cambiar `simulate`, así que el código respeta lo decidido. Es regla de cálculo, así que la decide Wil. Recomiendo dejarlo para después de la beta, junto con K124 (otra fecha que se mueve en dólares). Estas cifras son del revisor y no tienen salida guardada.

## F4: el arreglo de la prueba

La capa contra el doble clic (`v8/js/26-doble-clic.js`) es la misma en los dos repos, byte a byte. Frena un toque con el mismo `data-action` (de 17 acciones que guardan) antes de 700 ms. También frena «¿Pagaste todo?» (`pay-all`) antes de 700 ms después de `pay-confirm`.

Lo que está bien:
- **Las esperas nuevas pasan el freno.** Entre dos guardados iguales hay 1070 ms como mínimo: 370 ms de margen en «Ya pagué» y 430 en el extra. Entre `pay-confirm` y `pay-all`: 950 ms, 250 de margen. El revisor midió 5 de 5 toques que pasan.
- **La confirmación puede fallar, y el revisor lo vio.** Lee `S.payments.length` antes y después, y falla si no subió 1. El revisor usó una copia fiel del ayudante nuevo de Kimi, no su archivo. La falla depende del hueco real entre dos «Ya pagué», no de la espera escrita: con huecos de 417, 494 y 646 ms falló («no guardó»); con 749 ms no falló. Con la espera de 300 ms falló una vez y otra no. Con la respuesta a «¿Pagaste todo?» a 450 ms, también falló.
- **El commit no toca `app/`, `v8/` ni el motor:** 0 de 22 archivos.
- **El caso 25 (mes por mes) contra `fechaquieta_ref.py`:** cuadran 33 de 34 cifras. El conteo no tiene salida guardada; la cuenta del ejemplo sí (`salidas/f4/caso25.txt`).

### Errores de F4

1. **Medio. La causa escrita es en parte falsa.** El punto 3 de `kimi-f/errores/f4/INFORME.md` dice: «Si el pago a medias abría «¿Pagaste todo?», no contestaba: cerraba la hoja sin guardar.» Pero cerrar esa hoja sí guarda: llama a `payCommit` con «No, me falta pagar» (spec 6t.8 A). La sonda del revisor lo confirma: de 1 a 2 pagos, con `all: 0`. La pérdida venía solo del freno de 700 ms. `pruebas-kimi.log` dice algo parecido, no lo mismo: «no respondía «No»… y guardaba o respondía antes de 700 ms».
2. **Medio. Quedan 3 archivos con el mismo problema.** `pruebas/rev761/ronda{3,4,5}/ysi_azar.py` guardan seguido en la misma página, con 150 ms entre toques, y su «Ya pagué» no comprueba nada. De los 10 archivos de `rev761` que tocan esos botones, 6 se arreglaron en F4. El décimo, `ronda2/ronda2test.py`, abre una página nueva para cada pago, así que el freno no lo toca.
3. **Medio. `depurar_guardado.py` no muestra lo que dice el informe.** Lo que se ve en su salida es la hoja «¿Pagaste todo?» abierta, no un pago perdido. Además usa otro orden que la prueba y lee `#pAmt`, que no existe.
4. **Bajo. Una cuenta del ejemplo está mal.** El informe escribe `172,000 − 5,000 + 5,010 − 17,000` y dice ₡155,160. Esa cuenta da ₡155,010. El resultado ₡155,160 sí es el correcto (el interés es ₡5,160), y el orden de los pagos está al revés: primero el normal y después el extra.
5. **Bajo. «Seis corridas verdes» son selecciones.** Cada una corre 9 o 23 de los 60 casos, no todos. Los archivos no dicen comando, commit ni código de salida. En la selección vieja de medias había 23 fallas: 19 de F4 y 4 de la regla «queda en cero». El informe no las cuenta aparte.
6. **Bajo. La confirmación solo cuenta pagos.** No ve un pago con otro monto, a otra deuda, o con «Sí» en vez de «No».

## I: k101, k106 y Q57

`kimi-f/cierre3/SALIDAS.md` trae las siete corridas completas, con su código de salida:

| Corrida | Resultado | Código |
|---|---|---|
| `k101.cjs` | 32 de 32 | 0 |
| `k101.cjs` con `MUTANTE=1` | 30 de 32 | 1 |
| `k106.cjs` | 22 de 22 | 0 |
| `k106.cjs` con `MUTANTE=1` | 0 de 22 | 1 |
| Q57 | 24 de 24 casos, 8 de 8 mutantes | 0 |
| Q57 con `SEMBRAR=1` | 23 de 24 | 1 |
| Mutantes de Q57 | cada uno lo atrapan 2 a 6 casos de 24 | 0 |

O sea: **30 de 32 y 0 de 22 son las corridas con el error sembrado.** Bajar es lo que tiene que pasar. Las pruebas normales pasan.

Lo que hay que saber para unir:
- `pruebas/v8/k101.cjs` y `k106.cjs` **no están en ninguna rama.** Busqué en las 8 ramas de `jubilant-fishstick` y en las 165 de Homecoming, leídas hoy. Existen solo como parches: `kimi-b/k101/parche.diff`, `kimi-b/k106/parche.diff` y `kimi-f/cierre3/k101.parche.diff` (este último trae el mutante que ahora sí falla). Según sus salidas, Kimi las corrió en una copia aparte de la tanda 3.
- K101 no cambia la app: Kimi dice que el arreglo ya estaba en `13-partes-enteras` y `18-camino` (`kimi-b/k101/diagnostico.md`).
- No corrí k101, k106 ni Q57. Las cifras de esta sección son las de Kimi, leídas de sus salidas.

## Las fallas que el informe llama «viejas»

Las corrí con las pruebas de Homecoming en la **base de Kimi** (`0e1dd9fe`), sin nada de la tanda. Son las mismas pruebas que tiene Kimi (mismo md5), y la app es la de su `a999865`. Pongo también la v8 de hoy, porque es con la que se va a unir.

| Prueba | Kimi (con la tanda) | Base de Kimi, `0e1dd9fe` | v8 de hoy, `f368f892` | ¿Vieja? |
|---|---|---|---|---|
| `t65-wi.py` | 899 de 1111 | **899 de 1111**; las 212 que fallan son las mismas, una por una (0 distintas) | 899 de 1111, las mismas 212 | **Sí.** Las 212 son de forma: la fila 33 de la v8 cambió cómo se ve ¿Y si…?. La salida de Kimi es de antes del H9 final. |
| `legal.cjs` | 618 de 619 | 625 de 627 (con la encuesta de `567352ea~1` sacada de Homecoming) | 627 de 627, con otra versión de la prueba | **No es de la app.** La única falla de Kimi es que su repo no tiene el commit `567352ea` y la prueba no puede leer la encuesta de antes. En la base fallan 2 por otra razón: la política aprobada cambió después del 18 nov, y la prueba la compara con los textos de hoy. |
| `ajustes45/medir.cjs` | 4562 de 4564 | **462 de 462 a 440 px**, el único ancho donde falla Kimi | 4564 de 4564 en los 9 anchos (Revisión de la Parte G) | **No.** Las 2 fallas de Kimi (958 > 956, «largo», día y noche, a 440) no están en la base: entran con la capa de donar de la Parte G. Es un hueco del spec de donar, punto b (6v8.52 en la v8; en la rama de Kimi, 6v8.43), no un error de Kimi (informe de la Parte G). |
| `sinperdidas.cjs` | 32 de 45 y 511 de 626, contra la v7.116 | Contra la v7.116, como Kimi: **21 de 45 y 439 de 626**. Contra la v7.114, la que nombra `CLAUDE.md`: 31 de 45 y 510 de 626 | 32 de 45 y 506 de 625, contra la v7.114 | **Sí, ya estaba roja.** El detalle de Kimi es de su corrida del 19 nov (app `vista6`, antes de H9 y de K069); su total de la Parte G es el mismo, pero sin detalle. Con esa corrida: las 13 hojas que pierden con Kimi pierden también en la base, con las dos referencias (13 de 13). Con la misma referencia, ninguna de sus 115 rutas con pérdida pierde algo que en la base no perdía, salvo la línea con el número de versión. La base pierde más contra la v7.116 porque todavía no tenía lo de la v7.116, que trae la tanda. La punta de la tanda la mide la fila de la unión, más abajo. |
| `igual*` | no miden | no corrí | no corrí | Kimi dice que les faltan referencias de git. No es una falla de la app. |

## Para unir (al constructor)

El constructor ya unió la tanda en la v8 (`cfb8a11e`, hoy a las 10:22 a. m.). Al final de cada punto va cómo quedó en la punta de la v8 a las 10:33 a. m. (`9027bdda`). Los puntos 1, 3, 4 y 6 ya están en el prompt de la tanda 6 de Kimi (`docs/v8/kimi/tanda6-prompt.md`, Parte 0 y Parte G).

1. Traer `pruebas/v8/k101.cjs` (de `kimi-f/cierre3/k101.parche.diff`) y `k106.cjs` (de `kimi-b/k106/parche.diff`). Correrlas en la v8 unida, normales y con `MUTANTE=1`. **En la unión: falta**; está en la tanda 6, Parte 0a.
2. Traer las versiones de Kimi de `pruebas/v765/t65-p28.py` y `pruebas/v770/t70-p8.py`. Las de la v8 todavía leen `achMissText`, y fallarían sin la función. En `t70-p8.py`, Kimi quitó el mutante m40 porque medía la tira que ya no existe. **En la unión: hecho** (0 usos de `achMissText` en la app).
3. H9: agregar a `h9_mas.py` casos con fracción menor y mayor que ,5. En el spec, cambiar «Wil y revisión independiente» por la decisión de Wil con su hora: 21 nov 05:53Z (en el spec la hora va en UTC; es el 20 nov a las 11:53 p. m. en Costa Rica), tarjeta «¿Cómo partimos «Me entra más» entre el plan y vos?», opción «Partir lo que se ve». **En la unión: falta.** Los casos están en la tanda 6, Parte 0c. El spec es del constructor: sigue diciendo «Wil y revisión independiente» (renglón 7656).
4. F4: arreglar los 3 `ysi_azar.py` igual que los otros 6. Corregir la causa en `kimi-f/errores/f4/INFORME.md` y en `pruebas-kimi.log`. **En la unión: falta** (los 3 siguen con 150 ms); está en la tanda 6, Parte 0b.
5. Subir el caché al publicar. **En la unión:** `homecoming-v8.0-vista7`, el de Kimi.
6. `t65-wi.py`: **no retirarla.** Es la única prueba que lee en pantalla las tres cajitas de «Me entra más»: de sus 899 que pasan, 126 son de eso. Las 212 que fallan son de forma. Lo que hace falta es poner al día esas 212 para la fila 33 y correrla después de `46f1841`. Que lo haga quien no construyó la fila 33. **En la unión:** la prueba sigue; falta ponerla al día (tanda 6, Parte G).
7. `app/guia.html`: quedarse con la de la v8 (`2eb455fe`, 20 nov, spec 6v8.47: la sección 6 sin PRO). La de Kimi, que viene de la v7.116, todavía dice «6. Si ves «PRO»» y «aunque la app diga «Precio en colones: por definir»». Si la unión toma la de Kimi, vuelve el PRO a la guía. **En la unión: hecho** (dice «6. Grupos y quincena»).
8. `ajustes45` (958 > 956): no tocarla en la unión. Espera la regla de Diseño y el sí de Wil, como ya dijo el constructor. **En la unión: hecho**, según el constructor.
9. `ronda2test.py`: que `numero_ysi` lea «Terminás después» (de la v8) y «Más intereses» (de Kimi). Lo pierde la unión; abajo.
10. Las 5 pruebas del caché: volver a pedir el nombre fijo del caché, además de que coincida con `APP_V`. Lo pierde la unión; abajo.
11. `politica_vs_codigo.py`, grupo 9: buscar la frase del calendario, no la primera «N días sin que». Lo trae la unión; abajo.

## La unión en la v8 (pedido del constructor)

Commit `cfb8a11e`: sus dos padres son la v8 (`c0f501e9`) y la tanda sobre su base (`39db05b5`). Miré también la punta de las 10:33 a. m. (`9027bdda`). Después de la unión agrega la política de donar (las dos páginas, el spec 6v8.52 f y 4 renglones de `politica_vs_codigo.py`) y el prompt de la tanda 6.

**Lo que se tocó de los dos lados.** Son 18 archivos. En 3, la unión es igual a juntarlos sola. En los otros 15 hubo choque, y revisé cada arreglo con la base, los dos lados y la unión:
- **Caché y versión:** `homecoming-v8.0-vista7` en `sw.js` y `APP_V`. Es el de Kimi y es más nuevo que el de la v8 (`vista6`). Bien.
- **Las 5 pruebas del caché: una pérdida.** `v7100/cache.py`, `v758test.py`, `v760b.py`, `v760test.py` y `v764/q24.py` quedaron con la versión de Kimi. Esa versión arma el nombre esperado con `'homecoming-v' + APP_V`, leído del mismo `index.html`. En la v8 las 5 pedían el nombre fijo (`vista6`). Ahora, si nadie sube ni el caché ni `APP_V`, ninguna falla: solo miden que los dos coinciden. La regla 3 (cada versión sube el caché) se quedó sin una prueba que pueda fallar. Arreglo: volver a pedir el nombre fijo (`vista7` hoy) y dejar también lo de que coinciden.
- **`t66-u6a.py`:** las claves esperadas son las de la v7.116 (con `startAt`) más `pro` y `proTour`. Bien: la tanda trae `startAt` a la app.
- **`nombre-grupo.cjs`:** queda el camino sin PRO de la v8. **`u4_contanos.py`:** quedan las dos funciones, la de la v8 y la de Kimi. Bien.
- **`politica_vs_codigo.py`:** quedan los grupos de la v8 y vuelven los grupos 9 y 10 (el calendario), que la v8 había perdido al copiar la versión del hilo de términos. Corre y dice OK, **pero el grupo 9 lee la frase equivocada.** Busca el primer «N días sin que» de la política, y desde que la política nombra el respaldo, el primero es el del respaldo («90 días sin que ningún teléfono la use»), no el del calendario («90 días sin que ningún calendario lo lea»). Pasa porque los dos dicen 90. Si cambiara el del calendario, no lo vería. Arreglo: buscar la frase del calendario.
- **Spec:** el «6v8.43» de donar de Kimi pasa a 6v8.52. No queda ninguna referencia a donar con el número viejo. **`CLAUDE.md`:** `igual7113` e `igual7111` siguen como «VIEJA EN LA V8».
- **`app/index.html`:** 2 choques, el CSS de donar y la línea de `APP_V`. La capa v8 coincide con sus fuentes (`armar_v8.py --comprobar` sale 0). Los archivos de donar solo cambian el número de la sección.
- **`ronda2test.py`: una pérdida chica.** La función que lee los números de ¿Y si…? quedó la de Kimi. Lee «Más intereses» con su signo, pero ya no lee «Terminás después» (la de la v8 sí). La app tiene ese texto (`wi_later`). Con «Terminás después 2 meses», la de la v8 da −2 y la de la unión da 0. Con «Más intereses ₡50», la de la v8 no lee nada y la de la unión da −50 (`salidas/union/numero_ysi.txt`). Si la app dijera «Terminás después» por error, la prueba no lo vería. Arreglo: que lea las dos cosas.

**La política, a las 10:33 a. m.** Los cuatro textos están letra por letra: el párrafo «Donar.» versión 4, la frase nueva del punto 3 en español, el párrafo «Donating.» y la frase del punto 3 en inglés. **4 de 4**, contra el archivo de textos que cita el spec 6v8.52 f. El orden es el que pide el spec: entre «Encuesta y «Contanos».» y «Datos técnicos.».

**Pruebas en la unión** (las tres que el constructor no corrió, y K123):

| Prueba | v8 sola | Unión | ¿Cambia? |
|---|---|---|---|
| K123, el caso de ₡440,000 | ₡407,200 | ₡407,200 | No. |
| K123, las 56 combinaciones | «Tocaba pagar» con «Ya pagué» en 25 de 56; tarjeta en 15 de 25 | 25 de 56; 15 de 25 | No. |
| `ajustes45/medir.cjs` a 440 px | 462 de 462 (`f368f892`, revisión de la Parte G) | **460 de 462**: las 2 de Kimi, 958 > 956, «largo», día y noche | Sí, y se esperaba: entran con donar. Esperan la regla de Diseño y el sí de Wil. |
| `sinperdidas.cjs` contra la v7.114 | 32 de 45 y 506 de 625 | 22 de 45 y 435 de 625 | Sí, por la referencia: las 10 hojas de más son las mismas, con las mismas cuentas, que pierde la base contra la v7.116. Es lo que cambió entre la v7.114 y la v7.116, que la unión trae. |
| `sinperdidas.cjs` contra la v7.116 | no corrida (Kimi, 19 nov: 32 de 45 y 511 de 626) | **33 de 45 y 507 de 625** | No por la unión. Ninguna de sus 118 rutas con pérdida es nueva: 114 ya perdían en la corrida de Kimi, y las otras 4 son de «Lo básico» (`shEss`) y ya perdían en la v8 sola. |
| `t65-wi.py` | 899 de 1111 | **899 de 1111**, las mismas 212 una por una (0 distintas) | No. |

## Lo que no revisé

- La Parte I de Q57 a fondo: solo leí las cifras.
- Las 504 menciones de «PRO» y las 190 de «cobr…» que cuenta Kimi. No todas son código muerto: la guía de arriba es texto que se ve. Lo que se ve en la app lo mide `sinpro.cjs` del constructor; lo que queda es de la lista de «sin PRO» del constructor.
- Los 4 errores 404 del favicon en `u4_contanos`: ya los revisé esta mañana (`revision/2026-11-21-kimi-f4/INFORME.md`). A la app no le falta el ícono.
- Las partes A a G de la tanda: A a F ya tenían revisión antes, y G está en `revision/2026-11-21-kimi-parte-g/`.
- `sinperdidas`: comparé hoja por hoja y ruta por ruta. En 38 de las 141 rutas de Kimi cambia el detalle de lo que se pierde. Miré 4: son la versión escrita en la pantalla y cosas que la prueba ya permite. Las otras 34 no las miré.
- `t65-wi`: comparé caso por caso.
- En la unión no volví a correr las 18 pruebas que el constructor dice que salen 0.

No comprobado en iPhone ni en Safari/WebKit (ni en Netlify).

## Archivos

- `salidas/viejas/`: t65-wi, legal, ajustes45 y sinperdidas en la base de Kimi y en la v8 de hoy, y la lista de las 212 de t65-wi de cada lado.
- `salidas/h9/`: la grilla, las dos semillas, los controles y `money`. `salidas/f4/caso25.txt`: la cuenta del ejemplo.
- `guiones/h9/` y `guiones/f4/`: los guiones de los dos revisores. Las rutas van como `<chrome>`, `<tmp>` y `<rev>`.
- `salidas/viejas/sinperdidas-hojas.txt`: hoja por hoja, la base y la unión con las dos referencias, la corrida de Kimi del 19 nov y la v8 sola. `guiones/viejas/hojas.py` la arma.
- `salidas/union/`: la lista de los 18 archivos de los dos lados, `numero_ysi.txt` (lo arma `guiones/union/numero_ysi.py`), K123 (`dos_veces.txt` y `rejilla.txt`, con el md5 de la app en el primer renglón; los guiones están en `revision/2026-11-21-once-filas/guiones/`), `ajustes45-440-cuenta.txt`, `t65-wi-fallan.txt` y `sinperdidas` contra la v7.114 y la v7.116.

## Skills

Usé `data:validate-data`, cargado en esta sesión: su lista de comprobaciones antes de compartir cifras. Por ella guardé las salidas que faltaban y puse controles que fallan. `backend-design:audit` no aplica: no hay servidor en la tanda. `dataviz` no aplica: no hay gráfico.

**La tanda 4 se puede quedar unida. En lo que medí, la app de la unión hace lo mismo que antes: K123 y `t65-wi` igual, `sinperdidas` sin pérdidas nuevas, y en `ajustes45` solo las 2 de donar que ya se esperaban. Pero la unión debilitó tres pruebas, y eso lo arregla el constructor: la lectura de ¿Y si…? en `ronda2test.py`, las 5 del caché (ya no fallan si nadie sube el caché) y el grupo 9 de `politica_vs_codigo.py`. A Kimi le faltan tres cosas, ya puestas en su tanda 6: k101 y k106, los 3 `ysi_azar.py` y los casos con fracción de `h9_mas.py`. `t65-wi` no se retira: se pone al día. Wil decide una cosa: la duda de H9.**

## Cómo llegué aquí

Leí los 10 commits con git y las salidas de Kimi, sin correr su código. Medí la tanda con la app de Homecoming. Mi primera versión comparó con la v8 de hoy y la llamó «sin la tanda»; el revisor me corrigió: la base de Kimi es `0e1dd9fe`, 85 commits antes. Volví a correr las cuatro pruebas ahí. La unión es distinta: es la app de la v8 con el código de Kimi adentro, y esa sí la corrí, con pruebas de Homecoming que ninguno de los dos lados cambió y con guiones míos. Lo más dudoso: las cifras del revisor que no tienen salida guardada (las digo en cada lugar), la frecuencia real de la duda de H9, que sale de estados al azar, y qué referencia vale para `sinperdidas` en la v8 (la v7.114 o la v7.116): eso lo decide el constructor.
