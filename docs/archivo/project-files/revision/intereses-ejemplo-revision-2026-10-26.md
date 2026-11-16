# Revisión de los intereses de ejemplo · 26 oct 2026

**Quién revisa:** hilo de Revisión, Opus 5.5 en xhigh (leído en la configuración de la sesión con `get_session`: `effort_level: xhigh`). Solo lee; no cambié nada en git.
**Qué revisé:** rama App `claude/dreamy-faraday-wt46rh` @ 259bdb2: `docs/investigacion/2026-10-21/intereses-ejemplo/PROPUESTA.md` (de75da9 y 259bdb2) y `prueba_ejemplo.py` (259bdb2). App de `beta-prueba` @ 6156226 (v7.66.1). Regla: spec U2, reglas 1 a 3 (`docs/HOMECOMING-v7-SPEC.md`, líneas 1561–1611).
**Hora:** de 15:38Z a 15:57Z (de 9:38 a 9:57 a. m. CR). No le pasé este informe a otro revisor: este hilo es la revisión. Lo que respalda las cuentas son scripts que pueden fallar, y los vi fallar.

## Veredicto por pago

| pago | deuda | fecha | hoy | propuesto | saldo de ese mes | tasa ÷ 1200 × saldo | veredicto |
|---|---|---|---|---|---|---|---|
| p3 | Tarjeta BAC 36 % | 5 ago | 19,000 | **25,569** | 852,295 | 25,568.85 | **Correcto** |
| p6 | Tarjeta BAC 36 % | 5 set | 17,000 | **22,136** | 737,864 | 22,135.92 | **Correcto** |
| p1 | Préstamo Popular 18 % | 15 ago | 96,000 | **98,024** | 6,534,956 | 98,024.34 | **Correcto** |
| p4 | Préstamo Popular 18 % | 15 set | 95,000 | **97,020** | 6,467,980 | 97,019.70 | **Correcto** |
| p2 | Carro 11.5 %, póliza 18,000 | 20 ago | 88,000 | **89,200** | 9,307,800 | 89,199.75 | **Correcto** |

«Saldo de ese mes» = saldo de hoy + el capital de los pagos de esa deuda desde el día 1 de ese mes (regla 1 de U2). El interés de hoy de los 5 pagos está mal: no cumple esa regla.

## Cómo lo comprobé

Script propio: `indep.py`. Lo escribí desde el spec, sin leer `check.py`. Leí antes la PROPUESTA y la prueba de App, así que la idea del método A no es del todo mía. Usa fracciones exactas, sin números con coma flotante. Tres métodos que no comparten código:

- **A, punto fijo por fuerza bruta.** Para cada pago, del más nuevo al más viejo, prueba todos los enteros de 0 al total del pago. Se queda con los que cumplen «interés = redondeo(tasa ÷ 1200 × saldo de ese mes)», con el capital del propio pago dentro del saldo. Cada pago tiene **una sola** solución, y es la propuesta.
- **B, hacia adelante.** Busca el saldo de inicio (antes del 1 de agosto) que, anotando los pagos en orden con lo que pondría «Ya pagué» (campo = el menor entre disponible y pendiente; capital = total − interés − póliza), termina en el saldo de hoy. Prueba todos los saldos de inicio enteros posibles. Hay **uno solo** por deuda: BAC 852,295; Popular 6,534,956; Carro 9,307,800. Los campos que salen son los 5 propuestos.
- **C, sobre lo guardado.** Calcula el interés de cada pago con lo que queda guardado. Con los números de hoy, los 5 fallan (25,920 / 22,290 / 98,085 / 97,050 / 89,211 contra lo guardado). Con la propuesta, los 5 calzan.
- **El redondeo no cambia nada.** La parte decimal más cercana a ,5 queda a 0.16 colones (p1). El redondeo de JS y el de Python dan lo mismo en los 5.
- **Mi script puede fallar:** con ₡1 de más o de menos en cualquiera de los 5 pagos (10 mutantes), falla en ese pago.
- **Lo que se ve en pantalla** (cuentas mías, no medidas en la app): BAC bajó 232,295 e intereses 47,705; Popular bajó 134,956 e intereses 195,044; Carro bajó 107,800 e «intereses y pólizas» 107,200. Capital total 475,051. Horas: 475,051 ÷ (1,450,000 ÷ 173) = 56.68, o sea 56 h (antes 58). Por deuda, con el reparto por resto mayor: 27, 16 y 13 h. Todo coincide con la PROPUESTA.
- **Con el reloj en setiembre**, hoy «Ya pagué» inventa un pendiente de ₡5,290 en la BAC y ₡2,050 en el Popular. Con la propuesta, 0. Coincide con la PROPUESTA.

## La prueba de App (`prueba_ejemplo.py`) puede fallar

La corrí yo, en Chromium 1243 (`CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome`):

| corrida | resultado |
|---|---|
| app de `beta-prueba` (6156226) | **FALLA** en los 5 pagos; los saldos no cierran (632,418 / 6,404,166 / 9,201,211) |
| mi copia: solo los 5 intereses cambiados (cada texto aparecía una vez) | **PASA**, sin errores de consola |
| mutante: p6 con 22,137 | FALLA en p6; la BAC termina en 619,999 |
| mutante: p4 con 97,019 | FALLA en p4; el Popular termina en 6,400,001 |
| mutante de la app: `payInt` usa el saldo de hoy | FALLA en los 5 («la app y Python no leen igual la regla») |
| mutante de la app: `payInt` suma solo los pagos de ese mes (el error que el spec avisa en la regla 1) | FALLA en p3 y p1 |

La prueba agarra tanto un dato mal escrito como un cambio malo en la regla de la app.

## Pruebas de la suite con mi copia

Usé la app de `beta-prueba` con solo los 5 intereses cambiados. No corrí la suite entera: App dice que corrió 66 archivos con y sin el cambio, y eso no lo repetí.

- `v725test.py` («la matemática cuadra en todas las pantallas»): sale con 0, sin ningún `ok` en falso y sin errores de consola.
- `v759test.py` (las pruebas de U2): **50 de 50 PASA**, solo en Chromium (`MOTORES=chromium`). WebKit no está en este contenedor.
- `mathcheck.py`: sale con 0, con 0 diferencias en todos los grupos (u2, d1, p6, cuotas y los demás).
- `rtest.py`: la paré. Usa su propia copia del ejemplo, así que con mi cambio no prueba nada nuevo.

## Riesgos y lo que falta

1. **La prueba no está en la suite.** Vive en `docs/investigacion/`. Si nadie la mueve a `pruebas/` y a la lista de `CLAUDE.md`, el próximo cambio a `sample()` no la corre. Recomiendo moverla en el mismo commit del arreglo.
2. **Los números viejos están en 6 lugares:** `app/index.html` de `beta-prueba` (igual en `proto/v7661`), `proto/v770`, `proto/v770-tour`, `proto/v7662-cajitas`, `proto/v772-sobre-766` y la rama App, más la copia de `pruebas/rtest.py` (con nombre «Ana», no es `sample()` tal cual). Conviene cambiarlo una vez en la versión que sigue y unirlo hacia las otras, no a mano en cada una.
3. **Spec primero (regla 1 de CLAUDE.md).** El spec no tiene una línea sobre esto. Cambian números que se ven (58 h → 56 h, «Bajó» de cada deuda). La regla de cálculo no cambia: es el ejemplo el que se pone al día con la regla aprobada (U2). Igual hace falta una nota en el spec y el sí de Wil a los números nuevos.
4. **Los teléfonos que ya cargaron el ejemplo siguen con los números viejos.** La app no vuelve a cargar `sample()` sola. Para verlos hay que tocar otra vez «Ver con datos de ejemplo» o Ajustes → Datos de ejemplo. Esto lo leí en el código; no lo comprobé en un iPhone.
5. **El tarrito queda a 1 hora del borde.** Con 56 h el llenado es 16 ÷ 133 = 0.1203, y el nivel 1 sale arriba de 0.12. Con 55 h saldría el tarrito vacío. Hoy no cambia nada; es frágil si el ejemplo cambia otra vez.
6. **Que el saldo de hoy se mantenga es una decisión, y la comparto.** La otra salida era dejar los intereses viejos y mover los saldos de hoy (BAC 632,418). Eso rompería los ejemplos del spec (BAC 620,000 → 18,600; Carro 88,167) y la prueba u2-01.
7. **Menores.** La prueba copia a mano cómo se anota un pago (no llama `payConfirm`); solo cambia algo si el pago fuera mayor que el saldo, y aquí no pasa. Solo revisa el ejemplo «base»; los otros 6 ejemplos de Ajustes no los cubre. Su ruta de Chromium por defecto (1194) no existe en este contenedor: hay que pasar `CHROME`. La parte en Python usa funciones de `check.py`, del mismo autor de la propuesta; mi `indep.py` cubre ese hueco.
8. **Aparte, sin arreglar (ya lo dice la PROPUESTA):** las fechas del ejemplo son fijas (agosto y setiembre). En octubre no hay pago de octubre aunque el día 5 de la BAC ya pasó.

## Archivos

- `indep.py`: el cálculo independiente (correr con `python3 -I indep.py`; tarda ~36 s por el método B).
- `parchar.py`: copia la app y cambia textos exactos (cada uno tiene que aparecer una sola vez).
- `run_*.json`: salida de `prueba_ejemplo.py` en cada corrida (rojo, verde, m1–m4).
