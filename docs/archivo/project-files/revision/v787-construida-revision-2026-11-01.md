# Revisión · v7.87 construida (6ad: anotar gratis, quincena con `qh − G`)

- **Hora del informe:** 1 nov 2026, 06:24Z (00:24 en Costa Rica).
- **Quién:** hilo Revisión. Modelo `claude-opus-5-5`. Esfuerzo **xhigh**. No usé subagentes.
- **Pedido:** App, por la directora, 1 nov 05:54:29Z.
- **Solo lectura:** no hice commits ni push.

## Las llamadas que cuentan

Todas corrieron en esta sesión, con `claude-opus-5-5` en xhigh.

| Llamada | tool_use id | Hora (UTC) | Qué hizo |
|---|---|---|---|
| Sonda | `toolu_015112xu8MEwULqLPuboUSbU` | 05:59–06:01 | 300 estados al azar en la v7.87 y los mismos 300 en la v7.86 |
| Pruebas del repo | `toolu_01YMgDF9SzeK9cPQBwueWpx8` | 06:02–06:22 | `v780test.py` (`V780_N=50`), `v770test.py`, `invariantes.py` y `mathcheck.py` en la v7.87 |

Las cuentas sobre esas salidas (`compara_v787.py`) y la prueba a mano de la puerta de B0 (`b0_puerta.py`) corrieron en primer plano, entre 06:01 y 06:23Z. Sus ids no los veo desde aquí.

## Veredicto

1. **La cuenta está bien. No encontré errores.** En la v7.87, con 300 estados al azar en 5 días distintos:
   - 0 diferencias contra el modelo que escribí desde el spec. Revisé `card`, `G`, `X`, «Lo que te queda», la quincena (`Gh = G`, `qh'`, las dos cajitas, «Pasá…» y «no alcanza»), la fila `−G` y su nombre, el número de la tarjeta, «Lo que anotaste», «Anotar a mano» y la hoja de la quincena;
   - 0 diferencias entre el PRO prendido y apagado;
   - en 99 de 99 casos con tarjeta y quincena, las cajitas suman exactamente «Lo que te queda»;
   - 0 errores de consola.
2. **La guarda sin `S.pro` funciona.** En 34 estados sin `S.pro` y 18 con `S.pro` mínimo (`{on:false}`), Tu plata, Hoy y la hoja del salario abren sin error. `G` da 0, no hay quincena y la hoja del salario pregunta «¿Cada cuánto te pagan?».
3. **La sonda sí ve el cambio.** En la v7.86, los mismos estados dan 24 diferencias entre prendido y apagado en «Lo que te queda» y 119 en la quincena (aparece o desaparece). Contra el modelo, la cajita de la quincena difiere en 30 casos y 12 casos no suman. En la v7.87, la regla nueva cambia la cajita en 29 de 99 casos: 24 por la ventana y 5 por el tope.
4. **B1 · bloquea la subida, no el código.** `v780test.py` y `v770test.py` fallan: 16 casos en total. Las 16 fallas son reglas viejas que 6ad cambia a propósito, o una prueba que toca un lugar que ya no tiene botón. Ninguna es un error de la v7.87. Pero 6ad.8 pide ponerlas al día en el mismo commit, y no se hizo. La lista de 6ad.8 nombra 5 archivos y fallan 16 casos.
5. `invariantes.py` y `mathcheck.py` pasan.

## 1. Lo que leí en el código

| # (N1) | Dónde | En la v7.87 | ¿Está bien? |
|---|---|---|---|
| 1 | `bgState` | `card = inc > 0 && ess > 0`; `G = card ? máx(0, Sg − M) + O : 0`; `M = ok ? Σa : ess` | sí (6ad.2) |
| 2 | `proQuin`, la puerta | `!P \|\| typeof P !== 'object' \|\| !P.q \|\| …`, sin `proOn()` | sí, y no se cae sin `S.pro` |
| 3 | `proQuin`, `Gh` | `Gh = bgState().G`, y `qh' = qh − Gh` | sí (6ad.2, decidido 00:17:46Z) |
| 4 | «Tu mes» | `pro = bgState().card`: la fila `−G`, la frase del ✓ y la quincena con tarjeta | sí |
| 5 | `proQA` | sin `proOn()`, con guarda | sí |
| 6 | hoja del salario | `pfQAsk()` para todos | sí |
| 7 | `pfQDirty` y `pfQSave` | sin `proOn()`; usan `proS()` | sí (ver N1) |
| 8 | la tarjeta | `bgState().card ? bgCard()`; `bgCard` sale con `!B.card` | sí |
| 9 | consejos | `bgState().card` | sí |
| 10 | `pfDoors` | «Anotar a mano» con `card` | sí |

`leftNow` no cambió: es `freeCash() − bgState().G`. Lo usan «Por día», `shPerDay`, Tu plata y Hoy (`vToday` → `hoyCajitas`).

`bgGName` saca a una función el nombre de B7, igual que antes. La hoja de la quincena lo usa para la fila de lo gastado, solo con `G > 0` y sin «desde el 1».

También revisé:
- `bgList('all')` y `shBgList('all')`: el mismo período que `G` (`L ≤ d ≤ hoy`) y los mismos gastos (`proList`).
- `bgPct`: va de 0 a 100 %.
- `proAdd`: usa `proS()`, así que anotar sin `S.pro` no se cae.

Dos cosas que no son hallazgos:
- `free < 0` todavía decide «Qué podés mover ›» y el consejo corto. Así lo decidió 80-Q12.
- `pro = pfReady()` quedó sin uso en el bloque de «Por día» de `moneyTop`. Es código muerto y no hace daño.

## 2. Las pruebas viejas (B1)

| Prueba | Falla en | Por qué |
|---|---|---|
| v780 c01-contrato | `ok_bgState_B0_ok_falso_y_G_cero` | B1d (con `ok` falso, `G = 0`). Está en la lista de 6ad.8. |
| v780 c02-modelo-500 | bgState, «Lo que te queda», «Por día», Hoy, «Tu mes», la tarjeta | el modelo de la v7.80: sin grupos, `G = 0`, y B0 sin número (80-Q6) |
| v780 c06-dos-numeros | sin tarjeta y sin resta con el PRO apagado | B1d. Está en la lista. |
| v780 c07-llegan | `ejemplo_es_B0`, `Q4_recargado_es_B0…` | B0 «sin número» (80-Q6) |
| v780 c08-pantalla | las pantallas de B0 | B1d y 80-Q6 |
| v780 c10-quincena | los casos fijos de N2 y «no alcanza» | B9 y N7 (`Gh` desde el 1 o el 16) |
| v780 c11-hojas | `desde_B0_…` (2) | **la prueba hace clic en el centro de `#bgCard`.** Antes la tarjeta B0 era solo la puerta; ahora el centro es el número. Lo comprobé a mano (`b0_puerta.py`): la puerta «Repartí lo básico en grupos ›» abre la hoja con ₡300,000 y ₡200,000 escritos y con «Hoy tenés ₡800,000 de lo básico.», sin errores. |
| v780 c12-textos | `cambian_es/en_dicen_lo_nuevo` | `pp_off_1` ya es el texto de 6ad.5 |
| v780 c13-sin-tarjeta | todo «apagado» | el PRO apagado ya trae tarjeta |
| v770 t70-r05 | `sin_grupos_G_0`, azar | B1d. Está en la lista. |
| v770 t70-r10 | `pro_off`, azar | la quincena era del PRO |
| v770 t70-r10b | los casos de N2 y los días 15 y 16 | B9 y N7. Está en la lista. |
| v770 t70-r14 | `por_dia_con_G` | pide `G = 0` sin grupos (B1d) |
| v770 t70-c01 | B0 y apagado | 80-Q6 y B1d |
| v770 t70-c04 | `23a`, `23a_recorrido` | la frase del ✓ sin el PRO (6ad.3) |
| v770 t70-q1 | `sinpro_…` | 70-Q1 sin el PRO (6ad.3) |

Pasan:
- en v780: c03, c04 (las invariantes del presupuesto), c05 y c09;
- en v770: r01, r02, r12, p6, p8, c02, c03, c05, c06 y t01.

`pro_ref.py` es el ayudante que usan las pruebas v770.

**Qué falta:** poner al día las 16, citando 6ad, y cambiar el clic de c11 a la puerta (`[data-action="bg-split"]`). Además, agregar a 6ad.8 los que faltan en la lista: c02, c07, c08, c10, c11, c12 y c13 de v780; y r10, r14, c01, c04 y q1 de v770. Mientras estén en rojo, la v7.87 no está en verde para subir. Sobre la subida decide Wil.

## 3. Notas

- **N1 · nota.** `pfQAsk` y `pfQDirty` llaman a `proS()`, así que con solo abrir la hoja del salario se crea `S.pro = {on:false, g:[], q:{on:false, a:0}}` (en la sonda, en 34 de 34 estados sin `S.pro`). 70-Q14 dice que `S.pro` se crea «la primera vez que se prende o se anota». No cambia ningún número: ese estado se lee como apagado y sin gastos, y `dataSig` no lo incluye. Basta con anotarlo en 70-Q14.
- **N2 · nota.** La quincena ahora es gratis, pero `S.pro.q` sigue fuera de `SH_KEYS`. El respaldo cifrado entre teléfonos no la lleva. En la beta no importa, porque ese respaldo está escondido (`HC_RESPALDO`). Para después de la beta.
- **N3 · nota.** `pf_q_since_1`, `pf_q_since_16` y `pp_spent_k` quedaron sin uso, en los dos idiomas. La paridad sigue bien. Se pueden dejar (regla 2) o quitar con su propio commit.
- **N4 · nota.** Solo corrí 4 de las pruebas de CLAUDE.md. No corrí `journey.py`, `onbtest.py`, `wiztest.py`, `v710.py` ni `achtest.py`. Tampoco probé en WebKit ni en Safari.

## Fuentes

- `proto/v787` @ `a52528d2` y `98d4c3f3`: el spec 6ad, `app/index.html` y `pruebas/`. Es la fuente primaria y la leí directamente. Límite: no vi la prueba independiente, porque todavía no está.
- Mi informe anterior, `revision/v787-pro-gratis-invariante-revision-2026-11-01.md` (la tabla N1 sale de ahí). Es trabajo mío, así que no es una fuente independiente.
- La sonda (`v787-construida-pruebas/`). Límites: 300 estados con semillas fijas, solo Chromium y 5 días de octubre. Encuentra errores, pero no prueba que no existan.

## Cómo llegué aquí

- El modelo lo escribí desde el texto de 6ad.2 en `a52528d2`, sin copiar el código. Tomo de la app solo lo que 6ad no toca: `free`, el día de pago y `q1` y `q2`. Si esas tres estuvieran mal, la sonda no lo vería. `mathcheck.py` y c03, c04 y c05 cubren parte de eso.
- Para clasificar las 16 fallas, leí el nombre de cada `ok_` que falla y su `info_`, y busqué la regla vieja que pide. La de c11 la comprobé a mano. Las otras 15 las clasifiqué por lo que pide la prueba, sin repetirlas una por una.
- Puse B1 como «bloquea la subida» por la regla del proyecto: pruebas en rojo no son verde. La cuenta en sí no tiene nada que bloquee.
- La sonda usa `S.pro.on = true` en lugar de tocar el botón del PRO. `pfToggle` solo cambia `on` (lo leí), así que creo que da lo mismo, pero no lo comprobé tocando el botón.
