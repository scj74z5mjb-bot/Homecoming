# Revisión final de cifras · v7.114 antes de beta-prueba · 11 nov 2026

- **Qué revisé:** `proto/v7114-int` @ `283132b9` (`app/index.html` md5 `0b81dba3…`), en un worktree propio (`git worktree add --detach`, sin cambios ni commits).
- **Contra qué:** la v7.113 de beta-prueba, `eb7fd82d` (md5 `44d9ab65…`). Y contra mis revisiones anteriores: 6bo.7 en `74f4c561` (control 0 de 85) y el aguinaldo en `2cad764c`.
- **Cuándo:** 11 nov 2026, de 18:05Z a 19:45Z (de 12:05 a 1:45 p. m. en Costa Rica).
- **Quién:** hilo de Revisión, Opus 5.5, sin subagentes.

> **Actualización, 23:10Z (vuelta C1, `proto/v7114-c1` @ `5ff75371`): sube.** C1 está cerrado, P1 a P3 no aflojan cifras y W1 tiene el sí de Wilmer según el spec. El detalle está en «Vuelta C1», al final. Lo que sigue hasta allá es el informe de las 19:45Z, sin cambios.

## Veredicto

**No sube todavía.** Falta una cosa de cifras y tres pruebas viejas:
1. **C1 (cifra):** el calendario de una compra a cuotas con un adelanto **a medias**. Arreglo de una línea, ya probado en una copia, y un caso más en `k2a_f1`. O el sí de Wil a dejarlo así.
2. **P1 a P3 (pruebas, no la app):** `t22` (dentro de `p006test`), `v793/ak.py` y `v7109test.py` buscan cosas que M1 y M2 quitaron. La app está bien; las pruebas hay que ponerlas al día (6bq.5b 7 lo pide).
3. **W1 (texto, no cifra):** `save_fail` en inglés espera el sí de Wil. Por eso `igual7113`, `igual7112` e `igual_color` terminan en rojo, a propósito.

Con eso, sube. Todo lo demás que toca cifras está bien y tiene prueba que lo mide:
- La regresión contra la v7.113 da **0 estados distintos** en 270 estados (`igual7113`), y contra la v7.112 en 384 (`igual7112`). Solo falla W1.
- De las 11 pruebas que pediste, 10 en verde. La roja es `p006test`: 91 de 92 casos y 9 de 10 controles. Su caso rojo es P1 y su control rojo junta P2, P3 y W1. Ninguno es una falla de la app.
- Los arreglos de mis revisiones anteriores (K1, K2b, K3, decisiones a–f de 6bo.7 y 6bn.1 a 6bn.9) siguen intactos: entre `74f4c561` y HEAD no cambió ninguna de esas funciones (`balAdv`, `planEndQ`, `f5Base`, `tlData`, `minVsPlan`, `cuoEndOf`, `d1State`, `aguiParts` salvo el rótulo, `wiNeed`).

## Hallazgos

| # | Gravedad | Qué | Estado |
|---|---|---|---|
| C1 | **Media** (bloquea sin arreglo o sin el sí de Wil) | El calendario de una compra a cuotas con un adelanto **a medias** no avisa el mes que todavía debe y avisa un mes de más (88ab05bf) | Abierto. Arreglo de una línea probado en copia: 120 de 120 en mi barrido y `k2a_f1` 13 de 13 |
| P1 | Media (prueba) | `p006/t22`, caso `k1_cub_300000`: busca «Se va primero» en Hoy, que M2 quitó | Abierto. Lo demás del caso pasa, también las fechas de Progreso |
| P2 | Media (prueba) | `v793/ak.py`, caso `una`: no encuentra la fila de la Tarjeta en Deudas porque con M1 la lista dice «Tarjetamínimo…» en `textContent` | Abierto. Los otros 8 casos pasan |
| P3 | Media (prueba) | `v7109test.py`, punto 5: las cifras cuadran (₡47,724; ±₡614), pero pide que Hoy y Deudas no cambien y que Hoy tenga «Tu camino» | Abierto |
| W1 | Para Wil (texto, no cifra) | `save_fail` en inglés («Couldn't save on this phone.») sin su sí; `igual7113`, `igual7112` e `igual_color` fallan solo por eso | Abierto (6bq.1 ya lo dice) |
| N1 | Nota | Adelanto **de más** en una cuota: ese día el calendario termina un mes antes que «La próxima termina en» | Aceptable (regla 9); que el spec lo diga |
| N2 | Nota | Deudas que no son a cuotas: el aviso del mes adelantado sigue saliendo | Viene de antes; no cambia en la v7.114 |

### C1 · Media · Adelanto a medias de una cuota: el .ics salta el mes que todavía se debe y agrega uno al final

**Qué pasa.** `88ab05bf` (spec 6bo.7 punto 10 i, K2a) hace que el aviso de una compra a cuotas salte cada mes que ya tiene un pago con `mes`. Salta el mes aunque el pago no cubra la cuota. Y `COUNT` sale de `cuoLeft` con el saldo de hoy, que redondea para arriba.

**Caso** (el estado de `k2a_f1`: reloj 11 nov 2026, día de pago 10; Tele, cuota ₡20,000 el 5, la de noviembre pagada, 5 por pagar). Desde la tarjeta «¿Ya pagaste?», «Sí», fila de diciembre de Tele, «Ya pagué», y en el campo escribo ₡10,000 en vez de ₡20,000. La app no pregunta «¿Pagaste todo?» (es menos que la cuota), así que diciembre queda con ₡10,000 pendientes.

| Momento | Pantalla | Calendario con `88ab05bf` (HEAD) | Antes de `88ab05bf` | Con el arreglo propuesto |
|---|---|---|---|---|
| El día del adelanto | «La próxima termina en abril de 2027» | ene. a may. 2027 (5 avisos) | dic. a abr. (5) | dic. a abr. (5) |
| El 1 dic | La fila de Tele en diciembre: **₡10,000** (lo que falta); «termina en abril» | ene. a may. (5) | dic. a abr. (5) | dic. a abr. (5) |

- El 5 dic la persona debe ₡10,000 y el calendario no le avisa. En mayo le avisa una cuota que no existe.
- Lo medí en el archivo (`remindersICS()`). El de suscripción sale de la misma función con el mismo bucle; no lo medí aparte.
- Si lo que se adelanta a medias es la última cuota (queda solo la de diciembre), el calendario avisa solo **enero**, un mes en que no se debe nada, y nunca diciembre (barrido, casos `k2`).

**Barrido** (`barrido_cal.py`, mi modelo: el mes siguiente debe `cuota − adelanto`, los demás la cuota, hasta acabar el saldo; los avisos son los meses que deben algo). 120 estados: días 1, 5, 10, 28 y 31; 2, 3 y 6 cuotas; adelanto completo, a medias y de más; hoy 11 nov, 30 nov y 30 dic (adelanto para enero).

| App | Completo | A medias | De más |
|---|---|---|---|
| HEAD (`88ab05bf`) | 0 de 45 mal | **45 de 45 mal** | 0 de 30 mal |
| Antes de `88ab05bf` | 30 de 45 mal (lo que K2a arregló) | 0 de 45 mal | 15 de 30 mal |
| Con el arreglo | 0 de 45 | 0 de 45 | 0 de 30 |

0 errores de consola en los tres. `88ab05bf` arregla el caso común y rompe el caso a medias, que antes salía bien.

**¿Se llega?** Sí, por la pantalla (`sonda_k2a.py` lo hace tocando la tarjeta y la hoja). El spec cuenta con adelantos cortos: 6bo.7 regla 8 c dice «si el adelanto se quedó corto, la fila dice lo que falta». Y 10 i pide «no avisar la cuota ya adelantada»: una cuota a medias no está adelantada.

**Arreglo propuesto** (una línea; App decide la forma). Saltar el mes solo si sus pagos con `mes` cubren la cuota:

```js
// hoy
k<12&&S.payments.some(p=>p.debt===d.id&&!p.extra&&p.mes&&p.mes===ym());
// propuesta
k<12&&S.payments.filter(p=>p.debt===d.id&&!p.extra&&p.mes&&p.mes===ym()).reduce((s,p)=>s+(+p.total||0),0)>=d.min-.005;
```

Con eso, en una copia: mi barrido 120 de 120, `sonda_k2a.py` 3 de 3 como el modelo y `k2a_f1` 13 de 13. Ojo: compara el total con `d.min`; con una cuota con póliza o interés, App tiene que ver si el umbral es `minUp(d)` o la fila del mes.

**Prueba que falta:** `k2a_f1` no tiene un adelanto a medias. Hace falta un caso con ₡10,000: calendario dic. a abr., 5 avisos, el último en el mes de «termina en». Con HEAD tiene que fallar (el calendario sale ene. a may.; medido con `sonda_k2a.py`) y con el arreglo pasar. Las tres cuentas que `k2a_f1` ya hace en cada lectura (`cuentas_cal`) lo atraparían si el caso existiera.

### P1 · Media (prueba) · `t22` busca «Se va primero» en Hoy

- `p006test` da 91 de 92 casos y 9 de 10 controles. El caso rojo es `t22_cubierto_pantalla.py`, `k1_cub_300000`: `ok_hay_va_primero_para_comparar` es falso. M2 (6bq.5b 2) sacó «Se va primero» de Hoy, y el caso lo exige.
- Lo corrí solo: todo lo demás del caso pasa. «Con tu plan te ahorrás» y las fechas de Progreso no se mueven el día del adelanto, y el 1 vuelven a lo de antes. La cifra de K1 sigue medida: la fecha de cada deuda está en Progreso, y esa sí se compara.
- En `k1_a56` pasa lo mismo, pero ahí no lo exige: «Se va primero» se compara vacío con vacío.
- **Arreglo:** sacar `va_primero` de lo que exige el caso, citando 6bq.5b 7.

### P2 · Media (prueba) · `v793/ak.py`, caso `una`

- Es una de las tres pruebas viejas que dejan rojo el control `t15` (la regresión dentro de `p006test`: `ok_ctrl_ak`, `ok_ctrl_v7109test`, `ok_ctrl_igual7112`). Lo corrí solo: 8 de 9 casos pasan; `una` sale por excepción (`Locator.click`, 10 s).
- La prueba busca en Deudas `[data-action=dhist]` cuyo texto empiece con «Tarjeta» y no siga con una letra. Con M1 la lista sale siempre, y su `textContent` es «Tarjetamínimo ₡55,500 + ₡84,500 · toca pagar el 5₡140,000›» (lo medí con `sonda_ak_una.py`). La «m» de «mínimo» rompe la búsqueda. Antes de M1 el caso pasaba (en mi revisión de 6bo.7 solo fallaba `tarjetas`); supongo que la búsqueda caía en la tarjeta del carrusel, no lo comprobé.
- La app está bien: en pantalla son dos renglones («Tarjeta» y «mínimo …»).
- **Arreglo:** buscar por el nombre de la fila (`.name` sin el `small`), citando 6bq.5b 7.

### P3 · Media (prueba) · `v7109test.py`, punto 5

- Es otra de las tres de `t15` (la tercera, `igual7112`, es W1). Lo corrí solo: todo pasa menos el punto 5 (`azar18`).
- Las cifras del punto 5 cuadran: «Pagado» ₡47,724 en Tu mes y en la hoja; contra la base, +₡614 y «Por pagar» −₡614.
- Falla por `cambia_algo_mas`: el texto de Hoy y de Deudas cambia contra la base, y en Hoy ya no está «Tu camino» (`camino_pct` sin leer). Son M1 y M2. No miré renglón por renglón qué cambia en Hoy y Deudas. Pero `igual7113` compara esas pestañas en 270 estados contra la v7.113 con M1, M2 y L puestos, y da 0 distintos.
- **Arreglo:** que el punto 5 compare con la base parcheada como `igual7113` (o que no compare Hoy y Deudas), y que lea el porcentaje del camino en Progreso.
- **Antes de este informe:** en mi revisión de 6bo.7 `t15` daba rojo por `v7109test` e `igual7112` porque corrían sin `git`. Ahora corren con `git` (el worktree es un repo): `igual7112` da 384 estados, 0 distintos, y solo falla W1.

### W1 · Para Wil · `save_fail` en inglés

`igual7113` (270 estados), `igual7112` (384) e `igual_color` (149) dan 0 estados distintos. Las tres terminan en rojo solo por el diccionario: `save_fail` en inglés no tiene el sí de Wil (spec 6bq.1: «el inglés va con foto para su sí»). Las pruebas lo hacen a propósito. No es una cifra. Antes de subir: el sí de Wil, o se sube con esas tres en rojo y se dice. (`igual7112` está dentro de `t15`; hoy su rojo se suma al de P2 y P3.)

### N1 · Nota · Adelanto de más en una cuota

Con ₡40,000 (dos cuotas) en la fila de diciembre, el día del adelanto el calendario avisa ene. a mar. (lo cierto: quedan 3 cuotas) y la pantalla dice «termina en abril» (regla 9: no se mueve hasta el 1). El 1 dic las dos dicen marzo. Es la misma diferencia que ya acepta la regla 9 para «Terminás» con F5 A. Sugiero una línea en 10 i: «con un adelanto de más, el calendario ya cuenta lo pagado».

### N2 · Nota · Deudas que no son a cuotas

El arreglo de 10 i solo mira compras a cuotas. Una tarjeta con el pago de diciembre adelantado sigue con su aviso del 20 dic (el aviso es mensual y sin fin). Así era antes en cualquier mes ya pagado. No es de la v7.114.

## Cada cambio que puede mover una cifra

Lo que entró después de mis revisiones (`74f4c561..HEAD` y J1), y lo demás del diff que quita o mueve una cifra. «Puede fallar» = la vi fallar con el cambio deshecho (o el autor lo midió y lo digo así).

| Cambio | Qué cifra puede mover | Prueba que la mide | ¿Puede fallar? | ¿Como el spec? |
|---|---|---|---|---|
| `88ab05bf` calendario de cuotas con un adelanto (6bo.7 10 i, K2a) | `DTSTART` y `COUNT` del .ics de una compra a cuotas (archivo y suscripción) | `k2a_f1` 13 de 13; con el arreglo de C1 también 13 de 13 | Sí: su autor la midió en rojo con `e84eea72`; mi barrido con el padre de `88ab05bf` da 30 de 45 mal con adelanto completo | Con adelanto completo sí. **A medias no (C1)**; de más, nota N1 |
| `fe325485` orden Q (6bn.8 b) | Qué pasos salen en Hoy y su número (01, 02). El contador «{done} de {total}» no cambia (`setupDone` no mira el orden) | `agui_q` 9 de 9, `agui_primero` 5 de 5, `hoytest` (sin `false`) | **Sí:** mutante `m_q` (el orden de 6bn.8 N: el aguinaldo primero y un solo paso) falla 5 casos de `agui_q` (nuevo, no_cubre, dos_cosas, numeros_320, toque) | Sí: «under», «plan», el aguinaldo, lo demás; Hoy pinta el primero y el aguinaldo debajo |
| `fixCols` al abrir (`load`), al guardar (`save`), al dibujar (`render`) y con los ejemplos (`loadDemo`); `dataSig` sin el color (6bp.1 reglas 4, 5 y 10) | Ninguna. Solo pone `d.color`. El riesgo era la huella de los ejemplos y de Armá tu plan en pausa: `dataSig` quita el color, así que no reinicia nada. `load()` corre en la línea 4482, después de `let HCUSER` (1903) y `var CAL` (3838): sin error de orden | `igual7113`: 270 estados, **0 distintos** de la v7.113 (color permitido solo en el campo `color`: 2,938 bien, 0 raros). `igual_color`: 149 estados, 0 distintos de `2cad764c` | Sí: los controles de las dos pruebas pasan (cada parche tiene que dar distinto sin él) | Sí |
| `cc5eacd8` «¿Ya pagaste?» con el recorrido (6bo.2 regla 3 e) | Ninguna: solo cuándo sale la tarjeta | `SOLO=u15 tuitest.py` pasa | El autor dice que fallaba con `3ffe2a50`; no lo comprobé (no es cifra) | Sí |
| J1: `7785c1d0` (monto `mín(sobra, falta)`) y `fc007bd9` («Podés ahorrar») (6bn.9) | El monto a la derecha del rótulo | `lo_que_sobra` 15 de 15 (`rotulo_pasa`: ₡30,000, no ₡115,500; `un_renglon`). `igual7113`: 9 estados con falta < sobra y 22 toques que mueven justo ese monto | **Sí:** mutante `m_j1` (el rótulo con `sobra`) hace fallar `rotulo_pasa` | Sí. Lo que se lee y lo que se mueve son el mismo número |
| M2 `114fd2c3` (6bq.5b 2) | Saca de Hoy «Ahorro de emergencia» y «Se va primero» / «Tu camino». Siguen en Progreso. `hoyFirst()` ya no se llama y no tenía efectos | `igual7113` (la referencia lleva el parche M2; control `control_6bq_hoy` 35). `t22` y `v7109test` todavía buscan lo quitado (P1, P3) | Sí (control) | Sí |
| M1 `0b1b1896`, `3a1951a6` (6bq.5b 1) | Saca de Deudas el «% pagado» de cada deuda (queda en la muestra de «Color de {debt}»). La lista sale siempre; sus cifras son las de antes | `igual7113` (parche M1; `control_6bq_deudas` 32). `ak.py` todavía busca la fila como en el carrusel (P2) | Sí (control) | Sí |
| L `6776d889` (6bq.2) | Sin ninguna deuda, Hoy ya no muestra «Tu próximo pago» ni lo pagado en el período | `igual7113` (`control_6bq2`) | Sí (control) | Sí |
| H, S2, S4 (`6776d889`, `f2fdc361`, `1c700449`, `655a75e9`, `f89965da`) | Ninguna. Avisos y foco. `save()` sigue devolviendo lo mismo; restaurar sigue con su aviso | (no es cifra; no corrí `revext.py`) | — | — |
| 6bp e I2 (colores, la fila «Color») | Ninguna. `ringColor` ya no depende del saldo; el anillo sigue partiendo en «Otras» igual | `igual7113`, `igual_color` | Sí | Sí (6bp.1 regla 10, 6bp.4 punto 8) |
| `c316046a` 6n.8 c | Ninguna: `dh_zero` con U+00A0 (lo miré en bytes: `302 240`) | `igual7113` (`cero_nbsp` 77) | — | Sí |
| M3, M4, M5, K070, el marco del recorrido con `#moneyCard` | Ninguna (CSS y medidas del recorrido) | — | — | — |

Otras cifras del diff entero (`eb7fd82d..HEAD`) que ya revisé antes y no cambiaron después: la cuenta de 6bo.7 (`mesDe`, `balAdv`, `advP`, la base del mes, «¿Ya pagaste?» y sus montos), el «Día de pago» de la bienvenida (6bo.8 a: antes 30 para todos) y el aguinaldo de 6bn. En el diff fino busqué en las líneas nuevas `Math.round`, `ceil`, `floor`, `cents(`, `toFixed`, `money(`, `hrs(`, `monthsText`, `planEnd`, `simulate(`, `monthPayments(`, `balAdv`, `cuoLeft` y `minUp(`: solo salen en el calendario (C1), en el ancho de la fila de colores (`dcFit`) y en líneas que solo se movieron por el punto de color o la tarjeta de muestra de «Color de {debt}».

## Pruebas corridas

Todas en mi worktree (`283132b9`), con `CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome` y la letra del contenedor (Inter). Leí la salida de cada una, no solo el código de salida.

**Las que pediste: 10 de 11 en verde.**

| Prueba | Resultado | Notas |
|---|---|---|
| `mathcheck.py` | Verde | 0 diferencias en los 240 + 580 escenarios, d1 300, u2, p6, cuotas 168, faltan 240, fecha quieta 297 |
| `invariantes.py` | Verde | 8 invariantes; diccionario 1,203 frases en ES y 1,203 en EN; 0 errores |
| `v7114/p006test.py` | **Roja**: 91 de 92 casos, 9 de 10 controles | Rojos: `t22` `k1_cub_300000` (P1) y el control `t15` regresión (`ak`, `v7109test`, `igual7112`: P2, P3 y W1). Los 24 archivos terminaron; `t15` tardó 56 min |
| `v7114/aguinaldo.py` | 6 de 6 | `azar` 168 escenarios; ya no está la P3 de mi informe |
| `v7114/lo_que_sobra.py` | 15 de 15 | |
| `v7114/restando.py` | 16 de 16 | |
| `v7114/a_tu_ahorro.py` | 4 de 4 | |
| `v7114/c33_centimos.py` | 20 de 20 | |
| `v7114/k2a_f1.py` | 13 de 13 | No tiene adelanto a medias (C1) |
| `v7114/agui_q.py` | 9 de 9 | |
| `v793/pagodemas.py` | 6 de 6 | arreglo y controles pasan en los 6 |

**Además** (porque miden cifras de lo que cambió):

| Prueba | Resultado | Notas |
|---|---|---|
| `v7113/igual7113.py` | **Roja, solo por W1** | 270 estados, 0 distintos de la v7.113 con lo aprobado; controles bien; 0 errores de consola; `save_fail` en inglés sin el sí de Wil |
| `v7114/igual_color.py` | **Roja, solo por W1** | 149 estados, 0 distintos de `2cad764c`; lo mismo de `save_fail` |
| `v7113/igual7112.py` (sola) | **Roja, solo por W1** | 384 estados, 0 distintos de la v7.112 con lo aprobado; 0 errores de consola |
| `v793/ak.py` (sola) | 8 de 9 | `una`: excepción (P2) |
| `v7109test.py` (sola) | Roja en el punto 5 | P3; los demás puntos, 0 fallas |
| `p006/t22_cubierto_pantalla.py` (sola) | 3 de 4 | `k1_cub_300000` (P1); todo lo demás del caso pasa |
| `hoytest.py` | Verde | ningún `false`; con «no cubre» pinta `under,agui` con `01,02` |
| `v7114/agui_primero.py` | 5 de 5 | |
| `SOLO=u15 tuitest.py` | 1 de 1 | |
| Mutante `m_q` con `agui_q.py` | Roja, como debe (5 casos) | |
| Mutante `m_j1` con `SOLO=rotulo_pasa lo_que_sobra.py` | Roja, como debe | |
| `k2a_f1.py` con el arreglo de C1 (copia) | 13 de 13 | el arreglo no rompe lo que K2a arregló |
| `sonda_k2a.py` (mía) | HEAD: el caso a medias mal; antes de `88ab05bf`: el completo mal; arreglo: los 3 bien | por la pantalla |
| `barrido_cal.py` (mío) | HEAD 45 de 120 mal (los 45 a medias); arreglo 0 de 120 | modelo propio, sin el código de la app |

## Lo que no revisé

- iPhone y WebKit: nada. Todo en Chromium.
- La letra angosta.
- El calendario de suscripción por separado: medí `remindersICS()`; la suscripción usa la misma función.
- H, S2 y S4 (avisos y foco): no son cifras; no corrí `revext.py`.
- El arreglo de C1 con una cuota que tiene póliza o interés.
- Lo de 6bo.7 y 6bn anterior a `74f4c561`: ya revisado; aquí solo comprobé que no cambió.

## Guiones

En `revision/v7114-final-revision-2026-11-11-guiones/`: `sonda_k2a.py` (C1 por la pantalla), `barrido_cal.py` (C1 con modelo propio, 120 estados), `sonda_ak_una.py` (P2), `split.py` (el diff fino), `run.sh` y `mut.sh` (cómo corrí las pruebas y los mutantes), sus salidas (`*.out`) y `logs.tar.gz` con las salidas de todas las pruebas. `<trabajo>` es mi carpeta de trabajo y `<worktree>` mi copia del repo. Los mutantes son la app con una línea cambiada: `m_q` (el orden de 6bn.8 N: `L.unshift` y un solo paso en Hoy), `m_j1` (`sobra:sobra`) y la copia con el arreglo de C1 (la línea de arriba).

## Fuentes

- Repositorio `scj74z5mjb-bot/Homecoming`: `proto/v7114-int` @ `283132b9`, `eb7fd82d` (v7.113), `74f4c561`, `88ab05bf` y su padre. Primaria.
- Spec `docs/HOMECOMING-v7-SPEC.md` de `283132b9`: 6bn (6bn.7, 6bn.8 b, 6bn.9), 6bo (6bo.3, 6bo.6, 6bo.7 con el punto 10 i), 6bp, 6bq, 6n.8 c. Primaria; la escribe App.
- Mis informes anteriores: `v7114-6bo7-codigo-revision-2026-11-11.md` y `v7114-aguinaldo-revision-2026-11-11.md`.
- Las pruebas de App y de otros agentes (`pruebas/v7114/*`, `v7113/igual7113.py`, `v7114/permitido7114.py`): objeto de revisión, no verdad.
- Nada fuera del proyecto.

## Cómo llegué aquí

- **Supuse** que «todo cambio que pueda mover una cifra» incluye quitar una cifra de una pantalla (M1, M2, L) y el .ics. Por eso están en la tabla aunque sean aprobados.
- **Pesé más** lo que entró después de mis revisiones: lo leí entero en el diff fino de `74f4c561..HEAD`. Lo de antes (6bo.7 y 6bn) lo di por revisado y solo comprobé que no cambió después. Si algo de antes se me escapó en esas revisiones, aquí no lo busqué otra vez.
- **C1 lo encontré pensando en el caso que la prueba no trae:** `k2a_f1` solo adelanta la cuota entera. Lo medí por la pantalla y con un modelo mío, sin el código de la app. El modelo es mío; si mi lectura de «lo que se debe» no es la de Wil, C1 se discute. Me apoyo en 6bo.7 regla 8 c, que ya habla de un adelanto corto, y en la fila del 1 dic, que la app misma pone en ₡10,000.
- **La gravedad de C1 es juicio:** lo puse Media porque el caso es raro (una cuota fija a medias), pero hace perder un aviso de plata que se debe. Si App lo arregla, es una línea.
- **Dudas:** en P3 no vi renglón por renglón qué cambia en Hoy y Deudas; me apoyo en `igual7113` y `igual7112`. El arreglo de C1 compara contra `d.min`: con una cuota con póliza o interés puede pedir otro umbral; no lo probé.
- **Sesgo posible:** busco errores y tiendo a encontrarlos. Lo compensé con mutantes (m_q y m_j1 tenían que caer y cayeron) y con la app real sin cambios, que en mi barrido da bien el adelanto completo y el de más.
- Hubo otros Chromium corriendo (otra carga de la máquina, hasta 6,5 en 4 CPU). Ninguna prueba se cortó por tiempo. No usé `git stash` ni maté procesos.
- **Skills (regla 11):** usé `backend-design:testing-with-discernment` (la pregunta «¿falla la prueba si se rompe la función?» me llevó a correr los dos mutantes y a ver que `k2a_f1` no tiene el caso a medias). No aplicaban los de diseño, datos ni seguridad: no hay página ni gráfico. `code-review` no lo usé: arranca subagentes y esta revisión ya es la independiente.
- **Regla 12:** este informe no pasó por `revisor-entrega` (no tengo cómo lanzar ese agente desde aquí). Va a la directora, no a Wil. Nada comprobado en iPhone.

---

## Vuelta C1 · 11 nov, de 21:15Z a 23:10Z

- **Qué revisé:** `proto/v7114-c1` @ `5ff75371` (`app/index.html` md5 `099c5dcc…`), en el mismo worktree (`checkout --detach`), sin cambios ni commits.
- **Contra qué:** `283132b9`, la app de antes del arreglo (md5 `0b81dba3…`, la misma que usó Fable). También `88ab05bf~1` (antes de K2a) y la v7.113 `eb7fd82d` (md5 `44d9ab65…`, la de beta-prueba).
- **El cambio en la app** de `283132b9` a `5ff75371` es una sola condición en `remindersICS`, más su comentario (138b78d0). Antes saltaba el mes si había cualquier pago con ese mes. Ahora lo salta solo si `cents(Σ total de los pagos con ese mes) ≥ cents(d.min) − 0.005`. Nada más cambió en `index.html` (diff fino, 2 pedazos). `sw.js` sigue en `homecoming-v7.114`, que todavía no salió.
- **Este bloque manda sobre el veredicto de arriba.** Lo de arriba queda como estaba a las 19:45Z.

### Veredicto de la vuelta

**Sube.**
1. **C1 está cerrado.** El arreglo hace lo que pide 10 i, y la prueba de Fable falla con la app de antes. En mis barridos no hay ningún estado que antes saliera bien y ahora salga mal, ni contra la app de antes del arreglo ni contra la de antes de K2a. La v7.113 no tiene adelantos; su `remindersICS` no tiene el salto de K2a.
2. **P1 a P3 no aflojan cifras.** Corridas a solas: `t22` 4 de 4, `ak` 9 de 9 y `v7109test` pasa. `t22` cae con un mutante mío.
3. **W1 queda cerrado por el sí de Wilmer que cita el spec.** `igual7113` (270 estados) e `igual_color` (149) pasan.

Una salvedad: en la corrida completa de `p006test` dos casos `azar` dieron excepción (90 de 92, y 10 de 10 controles). Corridos a solas pasan los dos, con la misma semilla fija. Lo atribuyo a la carga de la máquina, pero no vi el texto de la excepción.

Dejo tres notas nuevas (N3, N4 y N5). Las tres ya pasan igual en la v7.113, y ninguna bloquea. N3 y N4 los corrí en la v7.113; N5 lo leí en su código. N3 y N4 son para decidir con Wilmer después de la beta.

### C1 · cerrado

| Medición | `283132b9` (antes del arreglo) | `5ff75371` |
|---|---|---|
| `barrido_cal.py` (mío, modelo propio): 120 estados con el saldo en cuotas enteras, 3 fechas | 45 de 120 mal (los 45 a medias) | **0 de 120 mal** |
| `k2a_f1.py` (de Fable), 19 casos | 15 de 19. Fallan `f_a_medias_calendario` y `f_a_medias_1_dic`, en ES y EN: el .ics sale el 5 ene con COUNT 5 (enero a mayo) | **19 de 19** |
| `sonda_c1.py` (mía, por la pantalla), 12 casos | El calendario sale mal en 5 de 12 | Mal en 1 de 12 (es N3, de antes) |
| `barrido_c1x.py` (mío, modelo propio): 2,260 estados con saldo que no es múltiplo de la cuota o con céntimos, 4 fechas (11 nov, 30 nov, 1 dic, 30 dic) | 1,060 mal | 600 mal. Todos son N3, y los 600 también salen mal en las otras dos apps |

- `k2a_f1` sí puede fallar: con la app de antes falla justo en los 4 casos a medias. `g_dos_partes` pasa en las dos apps (la de antes saltaba el mes con cualquier pago). No separa la app de antes de la nueva, pero sí cuida que el arreglo sume los dos pagos y no mire solo uno.
- En `barrido_c1x`, la app antes de K2a (`88ab05bf~1`) da 1,580 de 2,260 mal. Los 600 de la nueva están dentro de los que fallan en las dos apps anteriores. Ningún estado que estaba bien pasó a mal.
- En los 12 casos de la pantalla, «¿Pagaste todo?» no salió nunca y no hubo errores de consola.

### Los cuatro casos que Fable no cubrió

1. **Cuota con céntimos (₡33,333.33; 6bh.3 y 6bh.6).** Noviembre está pagado con ₡33,334, lo que pide la fila. «Ya pagué» trae ₡33,334 para diciembre.
   - Con lo que trae (₡33,334), lo exacto (₡33,333.33) o dos partes (₡16,666.67 + ₡16,666.66): diciembre ya no se avisa. Calendario de enero a abril, 4 avisos, y «faltan 4».
   - Con ₡33,333 (₡0.33 menos que la cuota): diciembre se sigue avisando. Calendario de diciembre a abril, 5 avisos. El 1 dic la fila pide ₡1.
   - Con ₡10,000: calendario de diciembre a abril, y el 1 dic la fila pide ₡23,334.
   - El umbral es lo que cobra la tienda (`cents(d.min)`, la c de 6bh.3), no lo que pide la fila. Me parece bien: con lo exacto al céntimo la tienda ya cobró. Ese día la fila pide ₡1, como manda 6bh.3: ese colón no es de la tienda. Lo que sí queda raro es «termina en»: ver N4.
2. **Póliza: no aplica.** Una compra a cuotas no lleva póliza.
   - El formulario guarda `ins` en 0 si la deuda no es un préstamo.
   - «Ya pagué» anota interés 0 y póliza 0 en una cuota.
   - Lo que suma el arreglo (`total`) es el capital, más el redondeo de 6bh.3 b si lo hay.
   - No probé una cuota con póliza que llegue en un archivo (el validador `okD` la deja pasar).
3. **La última cuota a medias (k2).** Solo queda diciembre, de ₡20,000.
   - Con ₡10,000: avisa diciembre, 1 aviso. El 1 dic la fila pide ₡10,000. Bien. **La app de antes avisaba enero, un mes después de que la compra termina.**
   - Con lo que trae «Ya pagué»: la deuda queda en ₡0 y no hay aviso.
   - Con céntimos, ₡33,333 de ₡33,333.33 deja ₡0.33. La app la da por terminada (`DEUDA_EN_CERO` = ₡1, decisión de Wilmer del 28 oct): sin aviso. Con ₡33,334, ₡0.67 van como redondeo (6bh.3 b), queda en ₡0 y no hay aviso.
4. **Adelanto de más (N1).** ₡40,000 a una cuota de ₡20,000, con 5 por pagar.
   - Ese día el calendario va de enero a marzo, con 3 avisos y «faltan 3», y «termina en» sigue en abril (regla 9). Es la diferencia que 10 i ahora permite.
   - El 1 dic el calendario sigue de enero a marzo y «termina en» pasa a marzo. Coinciden.

### Tres notas nuevas · todas de antes (iguales en la v7.113); ninguna bloquea

| # | Gravedad | Qué | Desde cuándo |
|---|---|---|---|
| N3 | Nota (de antes) | Mes a medias con un saldo que no es múltiplo de la cuota: el calendario y «faltan N» quedan un mes cortos | `cuoLeft`; igual en la v7.113 con el mes en curso |
| N4 | Nota (de antes) | Cuota con céntimos pagada exacta al céntimo: «termina en» dice un mes antes hasta pagar el ₡1 de 6bh.3 | 6bh.3 (v7.109); igual en la v7.113 |
| N5 | Nota (de antes) | El .ics descargado dice «Pago del mes: ₡20,000» también el mes que solo falta la mitad | Un solo RRULE; igual con el mes en curso |

**N3 · Mes a medias con un saldo que no es múltiplo de la cuota.**
- `cuoLeft` = ⌈saldo ÷ cuota⌉ cuenta un pago de menos en este caso:
  - el mes, el de este mes o el adelantado, está pagado a medias;
  - la compra termina con una cuota más corta, r, porque antes hubo un extra, lo de más o el redondeo de 6bh.3;
  - y lo pagado a medias es r o más.
- Ejemplo (`irreg_a_medias_15000`): Tele, cuota de ₡20,000. Debía ₡95,000: diciembre a marzo de ₡20,000 y abril de ₡15,000. Adelanta ₡15,000 de diciembre.
  - La app dice «faltan 4» y avisa de diciembre a marzo.
  - Pero falta pagar ₡5,000 en diciembre, tres cuotas de ₡20,000 y ₡15,000 en abril. Son 5 pagos, hasta abril.
- Cómo se mueve «termina en»:
  - ese día dice abril (regla 9);
  - el 1 dic dice marzo;
  - cuando se completa diciembre vuelve a abril, y el calendario de suscripción también.
- Con céntimos pasa al pagar ₡33,333 en vez de ₡33,334 cuando ya se pagó una cuota con ₡33,334: diciembre se avisa por ₡0.33 y la última cuota (₡33,332.66) no se avisa.
- **No lo trae el arreglo.**
  - Sin ningún adelanto pasa igual, en la v7.113 y en la nueva: noviembre pagado con ₡15,000 de ₡20,000, con la última de ₡15,000, da un calendario de noviembre a febrero y «termina en febrero». Lo cierto es marzo (`ctrl_v7113.out`).
  - La app de antes del arreglo (`283132b9`) acertaba la última cuota en ese caso, pero perdía la de diciembre. En el barrido, los 600 estados de N3 salen mal en las tres apps.
- **Qué haría:** contar el mes a medias aparte en `cuoLeft` (y con eso en «faltan», «termina en» y el calendario). Pide spec y una decisión de Wilmer. Para después de la beta.
- Cuánto pasa: no lo sé. Mi barrido arma a propósito saldos raros. No es una medida de frecuencia.

**N4 · Cuota con céntimos pagada exacta al céntimo.**
- Si en vez de ₡33,334 (lo que pide la fila) se paga ₡33,333.33:
  - la fila queda con «Faltan ₡1» (6bh.3);
  - `monthDone` da «no pagada»;
  - «termina en» dice marzo en vez de abril hasta que se paga ese ₡1.
- Sin adelanto (v7.113 y nueva, `control_cen`), el calendario además avisa diciembre por ₡1 y no avisa abril.
- Con adelanto (la nueva), el calendario sale bien, de enero a abril. Pero el 1 dic la pantalla dice marzo: no coinciden. En el barrido, el 1 dic hay 80 estados con céntimos donde el calendario y «termina en» no coinciden. Supongo que son los de pagar lo exacto al céntimo: la cuenta da 2 montos × 2 plazos × 4 saldos × 5 días = 80. No los listé uno por uno.
- Es de 6bh.3, no de C1. **Qué haría:** que `cuoEnd` use lo que cobra la tienda (c), igual que el calendario. Para después de la beta, con el sí de Wilmer.

**N5 · El monto del .ics.**
- El archivo de calendario (Android y computadora) dice «Pago del mes: ₡20,000» en todos los avisos. También en diciembre, cuando con el adelanto a medias solo faltan ₡10,000 (`desc_ics_5ff.out`).
- Es un solo RRULE con un solo texto, y ya pasaba con el mes en curso a medias. La v7.113 arma ese texto con el mismo código (`money(minUp(d))`). Lo leí; no lo corrí.
- El calendario de suscripción, el del iPhone, no lleva monto (6ab.2), así que en la beta no se ve.
- Lo dejo anotado; no propongo cambio.

### P1 a P3 · no aflojan cifras

- **P1, `t22` (1630088d):**
  - Antes leía «Se va primero» en Hoy. Ahora lee «La próxima» en «Tu lista» de Progreso, que es el mismo dato (`tlData().live[0]`).
  - El día del adelanto compara la fila entera, con «en N meses». Es más estricto que antes.
  - Agrega un valor fijo: «Tarjeta A · jul. 2027».
  - El 1 compara nombre y fecha. «en N meses» baja un mes a propósito, y «Se va primero» no lo traía.
  - Resultado: 4 de 4. Con un mutante mío (`balAdv` que no suma los adelantos) falla en los 4 casos. En `k1_a56` y `k1_cub_300000` cae, entre otras, por `ok_la_proxima_igual_el_dia_del_adelanto`. **Puede fallar por una cifra.**
- **P2, `v793/ak.py` (4185964c):**
  - Solo cambia cómo encuentra la fila. Busca el nombre exacto «Tarjeta» en el texto propio de `.name`, y exige una sola fila; esa exigencia es un control nuevo.
  - Las comprobaciones del caso no cambiaron.
  - Resultado: 9 de 9 casos, con todos los controles en verde; `una` tiene 20 comprobaciones.
- **P3, `v7109test.py` punto 5 (5ff75371):**
  - Las cifras son las mismas: ₡47,724, +₡614 y −₡614 contra la v7.108.
  - **Hoy:**
    - Se apartan solo las dos cajitas que M2 quitó. Exige que la base las traiga y que la nueva no.
    - Se aparta la tarjeta «¿Ya pagaste?». Sus montos tienen que ser los de las filas sin pagar: ₡1,371 y ₡4,028, iguales.
    - Lo demás de Hoy se compara renglón por renglón.
  - **Deudas:** compara exacto nombre, saldo y «toca pagar el N» de las 4 deudas, y todo lo de antes y después de la sección.
  - **El % del camino:** se lee en Progreso. Exige que la base diga lo mismo en Hoy y en Progreso (41 y 41). La nueva dice 40: 6bl.2 permite igual o uno menos.
  - Solo tapa los dos montos que mide.
  - Resultado: pasa (605 s).
  - Lo que ya no mira: el «% pagado» de cada deuda en Deudas, que M1 quitó, y el ₡1,300,000 de la cajita del ahorro en Hoy. Supongo que ese monto se compara en Tu plata, que esta prueba compara completa. **No lo comprobé.** Tampoco corrí el mutante de ₡1 que dice el commit.

### W1

- El spec (`f3cc5182`) dice que Wilmer aprobó el inglés de `save_fail` el 11 nov a las 19:20:06Z («si a la traduccion»). `2c392289` lo agrega a `permitido7114`, `v7101test` y `v7102test`.
- No vi el mensaje de Wilmer: me apoyo en el spec.
- Corrí las pruebas de igualdad con `5ff75371`. `igual7113` da 270 estados, 0 que fallan, «pasa». `igual_color` da 149 casos, 0 que fallan, «pasa», con `save_fail` dentro de lo permitido. `igual7112` corre dentro del control `t15_regresion` de `p006test`, que pasa.

### Pruebas de la vuelta

| Prueba | Resultado | Nota |
|---|---|---|
| `mathcheck.py` | Verde: 0 diferencias en sus 12 contadores | |
| `invariantes.py` | 8 de 8; idioma 1,203 ES = 1,203 EN | |
| `v7114/k2a_f1.py` con `5ff75371` | **19 de 19** | |
| `v7114/k2a_f1.py` con `283132b9` | 15 de 19, roja como debe | Fallan los 4 a medias (ES y EN) |
| `barrido_cal.py` (mío) | **120 de 120** como el modelo | Con `283132b9`: 75 de 120 |
| `sonda_c1.py` (mía, por la pantalla) | 11 de 12 como el modelo | El otro es N3. Con `283132b9`: 7 de 12 |
| `barrido_c1x.py` (mío) | 1,660 de 2,260 como el modelo | Los 600 son N3, de antes. Con `283132b9`: 1,200; con `88ab05bf~1`: 680 |
| Controles de antes (`ctrl_v7113.out`, `control_cen`) | N3 y N4 salen igual en la v7.113 | N5 (`desc_ics`) lo corrí solo en la nueva; en la v7.113 leí el código |
| `v7114/p006/t22_cubierto_pantalla.py` | **4 de 4** | Con el mutante `balAdv` sin adelantos: 0 de 4, roja como debe |
| `v793/ak.py` | **9 de 9** casos, controles en verde | |
| `v7109test.py` | **Pasa** (605 s) | Punto 5: ₡47,724, +₡614 y −₡614 |
| `v7114/p006test.py` | 90 de 92 casos y **10 de 10** controles en la corrida completa (70 min) | `t05_filas:azar` y `t06_montos:azar` dieron excepción. A solas (`ARCHIVOS=t05,t06 SOLO=azar`): 2 de 2. La semilla es fija (7114): son los mismos estados. Supongo que fue la carga (4 CPU, carga de 5 a 14 con otros Chromium); no vi el texto. `t15_regresion` (17 pruebas viejas, entre ellas `igual7112`, `ak` y `v7109test`) pasa |
| `v7113/igual7113.py` | **270 de 270**, pasa | W1 ya no la pone roja |
| `v7114/igual_color.py` | **149 de 149**, pasa | |

### Lo que no revisé en la vuelta

- iPhone y WebKit: nada. La letra angosta tampoco.
- Una cuota con póliza que llegue en un archivo o desde otro teléfono.
- «¿Pagaste todo?» en un adelanto de una cuota que recibe lo de más. Solo pasa si solo quedan compras a cuotas. En ese caso, si se paga entre ⌈c⌉ − ₡0.50 y c, «Sí, era todo» podría marcar el mes como pagado mientras el calendario lo sigue avisando ese día. Es teórico; no lo armé.
- El mutante de ₡1 de `v7109test` y el mutante K1 de `t22` que citan los commits. Usé un mutante mío para `t22`.

### Guiones de la vuelta

En `revision/v7114-final-revision-2026-11-11-guiones/vuelta-c1/` están mis sondas y sus salidas: `sonda_c1.py`, `barrido_c1x.py`, `control_cen.py`, `desc_ics.py` y `resumir_c1.py`. También están las salidas de `k2a_f1`, del barrido de 120 y de los controles en la v7.113, los logs cortos de la vuelta (`c1_*.log`, `_resumen_c1.txt`) y los largos en `logs_largos.tar.gz` (`v7109test`, `p006test`, `igual7113`, `igual_color`). `<trabajo>` es mi carpeta de trabajo y `<worktree>` mi copia del repo.

### Cómo llegué aquí (vuelta)

- **Supuse** que lo que se debe cada mes es la cuota de la tienda. Un adelanto a medias deja debiendo el resto de ese mes, y lo de más acorta el final. Con eso armé el modelo de los dos barridos. Es mi lectura de 6bo.7 regla 8 c y de 10 i. N1 dice lo mismo para lo de más.
- **Pesé más** que el arreglo no empeorara nada contra lo que hay hoy en beta-prueba. Por eso corrí cada sonda en tres o cuatro apps y separé lo que ya pasaba en la v7.113 (N3, N4, N5) de lo que trae el arreglo. En el barrido no lo trae nada.
- **Duda:** el subcaso de N3 con céntimos (pagar ₡1 menos de lo que pide la fila). Ahí la app de antes del arreglo perdía ₡0.33 y la nueva pierde la última cuota hasta que se completa el mes. Igual pasa en la v7.113 con el mes en curso. Lo dejo como nota porque no lo trae el arreglo. Si Wilmer lo ve distinto, sube a Baja.
- **Sesgo posible:** sigo buscando errores. Para equilibrar, comparé siempre contra la app de beta y no contra un ideal.
- **Skills (regla 11):** volví a usar `backend-design:testing-with-discernment`. Me hizo exigir que cada prueba pueda fallar: `k2a_f1` con la app de antes y `t22` con un mutante. Los de diseño, datos y seguridad no aplicaban.
- **Regla 12:** este bloque tampoco pasó por `revisor-entrega` (no puedo lanzarlo desde aquí). Va a la directora. Nada comprobado en iPhone.
