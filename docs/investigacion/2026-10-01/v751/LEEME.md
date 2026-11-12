# v7.51 · cierre, revisión de código y verificación de v7.50

2026-10-01. Rama `claude/dreamy-faraday-wt46rh`. Nada de esto está en `main`.

## Qué hay

| Archivo | Qué es |
|---|---|
| `CIERRE.md` | El integrador: 39 arreglos (uno por commit), A4 saltado, la suite leída valor por valor, lo que cambia algo visible. |
| `verificacion-v750/` | Tres verificadores adversariales de v7.50 (uso normal, romper campos, respaldo y fusión). De ahí salieron V750-1 a V750-9. |
| `revision-codigo/F1.md` … `F10.md` | `/code-review` en nivel alto sobre los 42 commits dio 10 hallazgos. Un verificador por hallazgo los reprodujo en Chromium y los comparó con v7.50: los 10 son reales. |
| `revision-codigo/CRITICO.md` | Lo que la revisión no miró: pruebas viejas ajustadas, los 21 commits hechos a mano, el service worker, la matemática. Un bloqueante (C1). |
| `palabras-ticas.md` | A5: cómo le dice la gente en Costa Rica a «mínimo», «cuota», «saldo», «tasa». |

El plan de pruebas con personas al día (A5b) está en `docs/investigacion/PLAN-PRUEBAS-BETA.md`.

## Resultado de la revisión

| Hallazgo | ¿De v7.51? | Qué se hizo |
|---|---|---|
| F1 · historial con «NaN de undefined» si la fecha vieja no es año-mes-día | sí | arreglado (d6ae5c8) |
| F2 · con teclado, el foco se pierde al guardar una hoja | no (v7.50) | arreglado (488e5d4) |
| F3 · un reloj de 30 s por cada vuelta a la app en la bienvenida | sí | arreglado (bdc8fe4) |
| F4 · el cambio de día borra lo que estás escribiendo en el aguinaldo | sí | arreglado (bdc8fe4) |
| F5 · las horas vuelven a rodar en cada render después de pagar | no | arreglado (fc2ee6f) |
| F6 · «Ya lo pagué» y plata extra de algo que el otro teléfono quitó no responden | no | arreglado (40e81c8) |
| F7 · al volver a una hoja madre, abre arriba y no donde estabas | no | **espera a Wilmer** (cambia lo que se ve) |
| F8 · la recarga sola corta el aviso de «Ya pagué» | sí | arreglado (2b2c90b) |
| C1 · la recarga sola borra el recorrido de la primera vez | sí | arreglado con F8 (comprobado con la sonda del crítico) |
| F9 · pegar un IBAN en el pago no hace nada y no avisa | no | **espera a Wilmer** (texto nuevo, lista b) |
| F10 · los stickers de código se vuelven a medir en cada vista | sí | arreglado (1c4a091) |

Suite completa sobre `bdc8fe4`, una prueba a la vez: las 24 salen con 0. Cada `false` leído es uno de los esperados (rechazos de `okShared`, pólizas que solo van en préstamos, «No la sé» apagado). Ninguna lista de errores con contenido. `mathcheck`: 240 + 400 escenarios, 0 diferencias. `v751test`: 38 de 38.

## Espera decisión de Wilmer (regla 1)

1. Lo visible que entró en la tanda: R7-06 (la hoja se oscurece con una confirmación), R2-04 («vence el 30» en setiembre), R2-08 (el paso del aguinaldo vuelve cada año), R2-09 (historial con «15 de septiembre de 2026»; choca con «setiembre o septiembre», 6e5 D), EN-05-T3 (letra más chica en stickers angostos), R6-08 (descripción en español al instalar en Android), R9-01 (la app se recarga sola al volver si hay versión nueva; al terminar Armá tu plan caés en Hoy y no en Deudas: C2 del crítico).
2. F7 y F9.
3. V750-8 (los pagos viejos con null pasan a 0) y V750-2 (salario 0 vuelve a entrar): corrigen a3 de v7.50.
4. R6-01: dos textos que solo se oyen con el lector de pantalla.
5. MATH-REDONDEO quedó fuera: su adversario encontró «101 % del camino» en dólares. La sugerencia de arreglo está en `scratchpad/v751/MATH-REDONDEO/`.
6. R7-02 y R7-05 (lista 2b) no entraron en esta tanda.
