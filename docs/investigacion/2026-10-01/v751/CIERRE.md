# Cierre de v7.51

Rama `claude/dreamy-faraday-wt46rh`, repo `/home/user/Homecoming`. Sin push.

## Resumen

- Están los 39 ids de la lista, cada uno en su commit: 38 arreglos de código y A5b, que es solo documento. Ninguno se revirtió: ninguna prueba falló por un arreglo.
- A4 quedó fuera. Ya estaba resuelto por 792bd49 (más abajo).
- `pruebas/v751test.py` es nueva. Corre las 38 pruebas de `pruebas/v751/`; pasaron 38 de 38. También las corrí contra v7.50 y fallaron las 38, todas por el defecto que dicen arreglar (AssertionError, ningún error de ruta ni de import).
- Corrí la suite completa de CLAUDE.md (24 scripts). Pasan las 24. Una sola falló, `stktest`, y no por v7.51: fallaba igual con v7.50. Es una prueba que depende de la fecha y la arreglé en un commit aparte (ver «Commits míos»).
- El caché ya estaba en `homecoming-v7.51`. Lo subió el commit 7120610 (R2-09), así que no hubo que tocar `app/sw.js`.
- `grep -c '(?<' app/*.html`: 0 en los 4 archivos (y 0 en `sw.js`).
- Idioma: 784 = 784 (eran 779 en v7.50; las 5 claves nuevas son `date_wdm`, `date_my_plain`, `per_mo_amt`, `aria_theme`, `aria_settings`).
- Motor: 240 + 400 escenarios, 0 diferencias. Presupuesto: 512 escenarios, 41 948 comparaciones, `fallas: {}`.

## Arreglos integrados

| Id | Commit | Qué arregla | ¿Se ve? |
|---|---|---|---|
| R4-03 | 2109ddd | Guardar o quitar algo que el otro teléfono ya borró cierra la hoja, sin error | No |
| R4-01 | b0219c3 | «Deshacer» del ahorro quita solo el movimiento elegido | No |
| R4-02 | a67512d | Rotar la clave trae lo que el otro teléfono ya respaldó | No |
| R1-02 | 30bcd8e | Un respaldo sin salario, lo básico, el pago o el ahorro se rechaza con el texto de siempre | No |
| R7-04 | d16c6e7 | Recargar en la bienvenida retoma paso, respuestas e idioma | No |
| R7-01 | 31130fe | Recargar editando una deuda en Armá tu plan no vacía el formulario | No |
| R7-03 | a427feb | Atrás en la bienvenida cierra «Ya uso Homecoming en otro teléfono» | No |
| R7-06 | e7abf47 | Con la confirmación abierta, la hoja de abajo no responde | **Sí**: la hoja se oscurece |
| R2-04 | 09c8b81 | «vence el 31» en setiembre dice «vence el 30» | **Sí**: el número del día |
| R2-03 | 302f676 | Si cambia el día con la app abierta, Hoy se pone al día | No |
| R2-08 | 9b34ec4 | El paso «Tu aguinaldo» vuelve cada año | **Sí**; spec 6f espera aprobación |
| R2-09 | 7120610 | El historial de Progreso dice «15 de septiembre de 2026»; sube el caché | **Sí**: formato de fecha |
| R2-10 (y R6-06) | ce72e76 | Tres frases armadas por pedazos salen del diccionario, con el mismo texto | No |
| R6-01 (y R10-05) | 31526db | Tema y Ajustes con nombre en el idioma de la app para el lector | Se oye: 2 claves nuevas |
| R10-03 | 00ac013 | El aviso de abajo se anuncia y al irse sale del lector | No |
| R10-04 | fa196e8 | Hojas, confirmación y recorrido con nombre para el lector | No |
| R10-06 | 1d41170 | El lector dice qué pestaña y qué opción quedaron elegidas | No |
| R10-08 | 843136b | Con «reducir movimiento», los accesos a una tarjeta saltan sin deslizarse | No |
| R7-08 | f31bfc5 | Con teclado, la hoja guarda el foco, Escape cierra y el foco vuelve | No |
| R6-09 | 30a8906 | Las horas del CSV salen enteras y cuadran con la app | En el CSV |
| R6-08 | 3bc1417 | El manifiesto describe la app en español | **Sí**, al instalar en Android |
| R9-01 | 2be34bb | Al volver a la app llega la versión nueva sin perder lo abierto | **Se nota**: recarga sola |
| R9-02 | 4fa0ef1 | Con señal mala abre desde la copia a los 3 s | No |
| R9-05 | 462cc8e | El service worker no reescribe 5,3 MB en cada apertura | No |
| EN-03-T1 | d076565 | Después de «Ya pagué», «Lo que sigue» vuelve sin recargar | Vuelve lo que ya existía |
| EN-10-T1 | d727a8f | Una hoja abre arriba, no con el scroll de la anterior | No |
| EN-01-T4 | 4de17a8 | Tocar el tema no borra el aviso en pantalla | No |
| EN-05-T3 | b6862a3 | La etiqueta de los stickers de código ya no se sale de la forma | **Sí**: letra más chica en formas angostas; la forma 5 se achica 6 % |
| EN-06-T6 | 42aae1f | El día de cobro abre el teclado de números | No |
| V750-1 | e809796 | Los emojis compuestos no se parten (nombres, .ics, CSV, presupuesto) | No |
| V750-2 | de1ab6f | Un teléfono con salario 0 se puede restaurar y conectar | No |
| V750-3 | ab64826 | Un invisible pegado junto a un monto no lo divide entre mil | No |
| V750-4 | 2eeadc3 | Los campos que se llenan solos no escriben «1e+21» | No |
| V750-5 | 1c5bb36 | Un pago de 20 dígitos o un IBAN pegado no se guarda | No |
| V750-6 | 0c23849 | Mes, día de pago y día de deuda rotos se redondean y acotan | No |
| V750-7 | d40bbc1 | Pago, deuda o gasto del año sin un campo no entra | No |
| V750-8 | 8875f2e | Un pago viejo con null pasa a 0 y no traba respaldo, clave ni archivo | No; corrige a3, espera visto bueno |
| V750-9 | 28817d9 | «Todas mis deudas» de v7.49 no se borra en Armá tu plan | No |
| A5b | c5713c4 | Plan de pruebas con personas al día (solo documento) | No aplica |

## Commits míos en este cierre

| Commit | Qué |
|---|---|
| eb91fe0 | `stktest.py` con reloj fijo. Del 1 al 4 de cada mes el primer pago también gana «Madrugador» (`s_early`: pagaste antes del 5), caen 4 stickers en vez de 3 y `drop_ok` sale false. Hoy es 1 de octubre. Lo probé: falla igual con v7.50 (`drop: img,img,svg,svg`) y pasa con v7.51 si el reloj está en el 30 de setiembre. Solo toca la prueba. |
| ccc52cf | Quité `scroll3.err`, `scroll3.out`, `scroll4.err` y `scroll4.out` de la raíz. Entraron por error en 1d41170 (R10-06). Solo dicen que no encontraron `scroll3.py` y `scroll4.py`. |
| 67d7f8b | «Versión v7.51: prueba v751test, nota del spec y CLAUDE.md al día». Trae `pruebas/v751test.py`, la línea de la prueba en CLAUDE.md, el Estado de CLAUDE.md y la nota v7.51 del spec. |

## Lo que quedó fuera

- **A4.** Era una espera calculada antes de cada descarga del CSV en `presupuestocheck.py`. Ya estaba resuelto: el commit 792bd49 pone una espera fija de 250 ms en la misma línea, y por eso el parche no aplica. `presupuestocheck` pasa (código 0, 512 escenarios). Cambiar esa espera sería sobreescribir algo que funciona (regla 2) para ganar unos 5 s por corrida. Si Wilmer lo quiere, es una sola función.

## Resultado de cada prueba

Todas con `CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome`, en tres carriles en paralelo. Leí cada valor. Los `false` que quedan son los esperados: «se rechazó», «no se desborda», pólizas que solo salen en préstamos, la bandera de «No la sé» y estados de control. Ninguna lista de errores tiene contenido y ningún stderr trae errores (solo un DeprecationWarning de Pillow en v729test).

| Prueba | Código | s | Lo que miré |
|---|---|---|---|
| invariantes | 0 | 14 | 8 invariantes true; idioma 784 = 784; deshacer, confirmar y recorrido ok; `errors: []` |
| mathcheck | 0 | 2 | 240 escenarios, 0 diferencias; 400 nuevos, `new_mismatches: {}`; `split_sum_bad: 0` |
| journey | 0 | 18 | todo true; `toggle_failures: []`, `errors: []`; .ics con 3 eventos, líneas ≤ 73 octetos |
| onbtest | 0 | 12 | todo true; `after.onb: false` es lo esperado (ya salió de la bienvenida) |
| wiztest | 0 | 25 | todo true; el `false` en las deudas es «No la sé» apagado; `banner: false` después del plan |
| v710 | 0 | 23 | póliza solo en préstamos (los `false` son tarjetas y otras hojas); `layout_problems: []` |
| achtest | 0 | 14 | `after_pay_earned` trae `s_early`: hoy es día 1 y es lo correcto |
| stktest | 1 → 0 | 80 | falló por la fecha (arriba); con reloj fijo, 0 `false` y `drop_ok: true` |
| nametest | 0 | 24 | todo true; `layout: []` |
| hoytest | 0 | 30 | todo true; `reels: 0` es lo esperado (el carrete vuelve a texto) |
| v725test | 0 | 112 | horas 132 en las 5 vistas; `inv1_ok` |
| v727test | 0 | 73 | todo true |
| v729test | 0 | 73 | todo true |
| v734test | 0 | 22 | todo true |
| synctest | 0 | 43 | todo true; `errors: []` |
| v740test | 0 | 7 | casa: diferencia 5,7 contra 5,41 (igual que siempre); `recompose_ok` |
| presupuestocheck | 0 | 12 | 512 escenarios, `fallas: {}`; `split.monto` 0,5 dentro de la tolerancia; D2, D7 y D9 aparte, como siempre |
| presupuestotest | 0 | 10 | todo true |
| syncfix | 0 | 92 | todo true |
| seguridadtest | 0 | 75 | los `false` son datos malos que no se conectan; `13_validador_ok`; `errores_de_pagina: []` |
| botonestest | 0 | 75 | sin `fuera` ni `cortado`; solo las dos columnas permitidas |
| margenestest | 0 | 92 | margen 22/22 en todas; sin `fuera`, `anchos` ni `dos` |
| campostest | 0 | 78 | los `false` son rechazos (`okShared`), «malo: false» y a11 sin pagos |
| v751test (primera corrida) | 0 | 940 | 38 de 38 |
| v751test (final, con el lector de JSON arreglado) | 0 | 925 | 38 de 38; los 38 JSON se leen (R10-08 con «OK r10-08» en `otras_lineas`); los mismos 424 `false` esperados que en la primera corrida; ninguna lista de errores con contenido |
| v751test contra v7.50 | 1 | | fallan las 38, cada una por su defecto (AssertionError con el síntoma) |

Ajusté `v751test.py` después de la primera corrida: R10-08 imprime «OK r10-08» después de su JSON, y el lector solo guardaba el texto. Ahora toma el primer JSON y deja lo demás en `otras_lineas`. No cambia qué pasa ni qué falla.

## Hallazgos que necesitan decisión de Wilmer

1. **Lo que se ve, aunque arregla un defecto.** Hace falta su visto bueno:
   - R7-06: la hoja se oscurece mientras está abierta la confirmación.
   - R2-04: «vence el 30» en setiembre y «vence el 28» en febrero (línea nueva en 6e7 E).
   - R2-09: el historial dice «15 de septiembre de 2026». Choca con una decisión pendiente (6e5 D): ¿«setiembre» o «septiembre»? Hoy `fmtLong` dice «septiembre».
   - EN-05-T3: en los stickers de código de forma angosta, la letra queda más chica, y la forma 5 se encoge 6 %. Mirarlo en el iPhone.
   - R6-08: al instalar en Android, la descripción sale en español también para quien usa la app en inglés.
2. **R2-08, aguinaldo cada año.** La línea del spec 6f dice «falta que Wilmer lo apruebe». Si prefiere que se confirme a propósito, hace falta un texto nuevo.
3. **R9-01, recarga sola.** Si llegó una versión nueva, la app se recarga sola al volver, solo cuando no hay nada abierto ni escrito. Es un comportamiento nuevo que la persona puede notar.
4. **R6-01, dos textos que solo se oyen.** «Tema: {state}» («Tema: Claro» / «Theme: Dark») y «Ajustes». Con el tema en Auto, el lector dice el tema que se ve, no «Auto».
5. **Correcciones de a3 (v7.50).** V750-8 pasa a 0 los pagos viejos con null, en vez de rechazarlos. El spec dice «Espera el visto bueno de Wilmer». V750-2 deja entrar el salario 0, como decía el plan.
6. **A5b.** El plan de pruebas espera las 6 decisiones de su encabezado (`docs/investigacion/PLAN-PRUEBAS-BETA.md`).
7. **A4.** Si quiere la espera calculada (unos 5 s menos por corrida).
8. **R7-02 y R7-05 no entraron en esta tanda**, aunque la síntesis los pone en la lista 2b (sin cambio visible):
   - R7-02: tocar Tema, Idioma o Moneda en Ajustes borra lo escrito en la misma hoja.
   - R7-05: una hoja abierta desde Ajustes no vuelve a Ajustes.
   No verifiqué si siguen pasando en HEAD. Quedan para la próxima tanda.

## Para la revisión que sigue

- Los arreglos tocaron cuatro pruebas viejas:
  - 00ac013 (R10-03) cambió `v727test.py` y `synctest.py`: leían con `innerText` el aviso que ya se había ido, justo lo que se arregla.
  - de1ab6f (V750-2) y 8875f2e (V750-8) cambiaron `campostest.py` (a3).
  - Vale mirarlas en `/code-review`: una prueba ajustada puede tapar una regresión.
- 21 de los 38 commits dicen «hecho a mano» o «merge a mano», porque el parche no aplicaba sobre lo ya integrado: 31130fe, 302f676, 9b34ec4, 31526db, fa196e8, 1d41170, 843136b, f31bfc5, 30a8906, 2be34bb, 462cc8e, d076565, d727a8f, e809796, de1ab6f, ab64826, 2eeadc3, 1c5bb36, 0c23849, d40bbc1 y 8875f2e. Son los que más conviene revisar con lupa.

## Skills

No cargué ninguno:
- **docs:** no aplicaba, porque el orquestador pidió este informe como archivo local.
- **code-review:** es el paso que sigue, en la sesión principal.
- Los demás (artifact-design, dataviz, etc.) no aplicaban a un cierre de versión.

## Cómo llegué aquí

- **Supuse** que «en orden» era orden natural por nombre (r2 antes que r10). También que el SOLO de `v751test` no debe pasar a cada prueba: 18 de ellas usan su propio SOLO para casos sueltos, y si se pasara no correrían.
- **Pesé más** dos cosas: que las 38 pruebas fallen con v7.50 (lo verifiqué corriéndolas contra un árbol de v7.50) y leer cada `false` de la suite.
- **Arreglé stktest** porque la falla se repite con v7.50 y solo depende del día del mes. Lo dejé en un commit aparte para que se pueda revertir solo.
- **Dudas:**
  - Corrí la suite en tres carriles en paralelo. Las pruebas con tiempos (R9-02, journey) pasaron igual, pero con otra carga podrían comportarse distinto.
  - No probé en un iPhone real ni en Netlify.
  - «Se ve» lo marqué leyendo los commits y las pruebas, no mirando capturas.
- **Sesgo posible:** confiar en los mensajes de commit de quien integró para la columna «¿Se ve?». Lo compensé con las pruebas contra v7.50, pero esas miden el defecto, no cuánto cambia la pantalla.
