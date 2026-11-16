# Revisión independiente · v7.84 (proto/v784) · pruebas, textos y spec de 6aa / 6ab.1
Revisor de entrega (otro modelo que el autor), 31 oct 2026. Worktree `/tmp/claude-0/w784` (HEAD 7b16824a). Base que me dieron: proto/v7831 @ 00d7c54f. Copias: v7.83.1 en `/tmp/claude-0/s784-base2/app` (igual a `00d7c54f:app/index.html`, caché `homecoming-v7.83.1`), v7.83 en `/tmp/claude-0/s7831-base/app` (caché `homecoming-v7.83`). Chromium 1243. No toqué el worktree; lo que varié lo copié al scratchpad. Sin commits ni push. No comprobado en iPhone ni en Safari: todo es Chromium.

## Veredicto
**Se puede entregar diciendo X, con un arreglo antes de subir (hallazgo 1).** Las dos pruebas nuevas miden lo que dice el spec, pasan con la v7.84 y fallan con la v7.83.1 por el motivo correcto; las pruebas viejas adaptadas siguen el spec y pasan; los textos de 6aa son letra por letra los del spec, con paridad ES/EN; spec y código dicen lo mismo en 6aa y 6ab.1. Lo que bloquea subir tal cual: la rama **no contiene el commit 00d7c54f** de proto/v7831 (el que manda (B) en `ultimo_pago.py` y corrige el spec 6z.5/6z.7), así que en proto/v784 esa prueba sigue en su versión inestable y el spec trae el texto viejo. Además los textos de 6aa **esperan el sí de Wilmer** (lo dice el spec): nada de esto va a `beta-prueba` sin ese sí.

## Hallazgos (del más grave al menos grave)

### 1 · proto/v784 no incluye 00d7c54f: `ultimo_pago.py` queda en la versión inestable y el spec 6z.5/6z.7 en el texto viejo — **arreglar antes de subir**
- **Dónde:** rama entera. `git -C /tmp/claude-0/w784 merge-base --is-ancestor 00d7c54f HEAD` → **NO**; `git merge-base 00d7c54f HEAD` → 3f18376d (el merge 2aaf0e0f trajo proto/v7831 hasta 3f18376d, un commit antes de 00d7c54f).
- **Consecuencia:** `pruebas/v7831/ultimo_pago.py` en la rama es la versión anterior (modo (A) «tiempo real» obligatorio, el que el revisor del 31 oct vio fallar 3 de 4 corridas sin cambio en la app); `docs/HOMECOMING-v7-SPEC.md` 6z.5 dice «Efecto de más (revisor…)» y 6z.7 «8 px debajo del borde…», que 00d7c54f había quitado. `git diff 00d7c54f..HEAD` muestra esas dos cosas como si la v7.84 las revirtiera: no es un cambio de la v7.84, es que falta el commit.
- **Comprobación del arreglo:** `git merge-tree --write-tree HEAD 00d7c54f` sale 0 (sin conflictos). Basta `git merge proto/v7831` en proto/v784 y volver a correr `v7831/ultimo_pago.py`.
- **Qué pasa hoy sin el arreglo:** corrí la versión de la rama (A obligatoria) contra la app nueva: 84/84 en una corrida (`up_wt_v784.json`). No reproduje la inestabilidad en una sola corrida; el revisor anterior la vio en 3 de 4 con carga. Una corrida verde no la desmiente.

### 2 · Aviso `extra_pass_n` con céntimos: las partes mostradas no suman lo que dice {rest} — **después (decisión de Wilmer y del revisor de la matemática)**
- **Dónde:** `app/index.html:3023-3024` (`extraWarn`: `rest:money(cents(v-d.balance))` y cada parte `money(x.k)`); spec 6aa.2 («Una parte puede ser de céntimos (menos de ₡1) si eso es lo que sobra»).
- **Escenario (caso `centimos` de `pago_extra.py`, `pe_nueva.json`):** saldos 50,000 / 120,000.75 / 300,000; monto 170,001.35 desde Tarjeta BAC. Aviso: «Tarjeta BAC debe ₡50,000. Te sugiero repartir los otros **₡120,001** así: **₡120,001** a Préstamo Popular y **₡1** a Carro.» 120,001 + 1 ≠ 120,001; la parte a Carro es ₡0,60 y se anota ₡0,60, pero la persona lee «₡1». No contradice el spec (que no dice cómo se muestra una parte de céntimos), pero es raro para quien no sabe de céntimos.
- **Por qué la prueba no lo ve:** su modelo redondea igual (`plata()`), así que compara redondeo con redondeo. Dudoso pero lo digo: hace falta decidir si una parte menor a ₡1 se muestra («₡1»), se dice en céntimos, o no se ofrece.

### 3 · Pruebas viejas puestas al día en commits posteriores al que las rompió; spec y código juntos — **después (anotar en ESTADO 7b)**
- `435dd34f` (código 6aa + caché v7.84) dejó en rojo `v758test` p04, `v7662/k5-extra.py`, `v729test` `extra_over_blocked` y los tres del caché (`v760test` s-01, `v760b` t3-01, `v764/q24`); se arreglaron en `99d08a5a` (k5), `09a34f10` (p04 y caché) y `7b16824a` (v729), 2 a 9 commits después. Regla del 3 oct («la prueba se pone al día en el mismo commit»).
- `435dd34f` y `99d08a5a` cambian spec y código en el mismo commit (`99d08a5a` también `k5-extra.py`); `09a34f10` junta el CSS de 6ab.1 con pruebas de 6aa y del caché. Regla 1 y 2 de CLAUDE.md; mismo patrón que el registro del 27 oct («20745ba juntó spec y código»).
- No se reescriben; se anotan. Ojo: en proto/v784 no existen `docs/ESTADO.md` ni `docs/BITACORA.md` (solo en la rama de trabajo), así que el registro va allá.

### 4 · `ultimo_pago.py` (00d7c54f): justificación bien, dos detalles — **después**
- **Bien justificado:** el revisor del 31 oct (hallazgo 1 de `revisor-v7831-pruebas-2026-10-31.md`) vio en los cuadros guardados que (A) atribuye a cada cuadro una caja atrasada (contenido viejo hasta y≈520 con caja registrada en 456) y propuso exactamente esto: «(A) pasa a ser informativo (info_*) y la puerta queda en (B)». El commit hace eso sin tocar `MAXMAG`/`MAXPX` (no afloja el límite). (B) mide la misma geometría con animaciones pausadas, caja y foto en el mismo paso.
- **(B) sigue fallando con la v7.83 y pasando con la v7.83.1 (lo corrí):** `APP_DIR=/tmp/claude-0/s7831-base/app` → FALLA 8 de 68: las 4 combinaciones × (consejo tapa las pestañas, botón viejo fuera): peor franja 6,337 / 6,415 / 9,812 / 10,014 px, peor magenta 9,746–11,313 px (`up_00d7_v783.json`). Con la v7.83.1 → 68/68, peor franja 0 y magenta 0 (`up_00d7_v7831.json`). Los `info_*` de (A) coinciden (False con v7.83, True con v7.83.1; retraso del screencast 23–44 ms).
- **Detalle a:** el docstring (línea 52) sigue diciendo «Falla con la v7.83: … en (A) y (B)», pero (A) ya no tiene `ok_`. **Detalle b:** los controles de (A) (≥ 5 cuadros, retraso ≤ 150 ms) también pasaron a `info_*`; nadie lee los `info_*` en la suite, así que si (A) deja de grabar nada, no avisa. El del retraso sí caía con carga (162 ms); el de «≥ 5 cuadros» podría quedarse como `ok_control_`. Opcional.

### 5 · Huecos de `pago_extra.py` frente a 6aa (fuera de 6aa.4) — **después**
- No prueba que el respaldo y los archivos aceptan `grp` (6aa.3). Lo comprobé a mano en la app nueva: `uid()` da 7 caracteres, `grp = uid()+uid()` 14, y `okShared`/`okFile` con dos partes del mismo `grp` → `true` (regex `^[\w-]{1,40}$`, `index.html:3697`). Falta en la prueba, no en el código.
- En inglés solo cubre `extra_pass`, `f_extra_rest`, `confirm_extra_pass` y `pay_toast_n`; no `extra_pass_n` ni `extra_over_all` (los textos EN sí los comprobé letra por letra, hallazgo 7).
- `{parts}` con 3 o más piezas no se prueba (la prueba lo dice). A mano: `andList(['A','B','C'])` → «A, B y C» y `extra_pass_n` con tres piezas sale «…así: ₡3 a B, ₡4 a C y ₡5 a D.» (`index.html:1807`, `list_and` del diccionario).
- No prueba que «Ya pagué» no cambia (título de 6aa.1) ni el historial de la parte 1 (sí el de la parte 2). Menor.

### 6 · Mención de un modelo en el spec (viene de la v7.83.1, no de esta rama) — **después**
- `docs/HOMECOMING-v7-SPEC.md:4093` (6z.10): «pensado con Fable». Regla de Git de ESTADO 7 («nunca nombres… de modelo en… documentos»). No es línea nueva de esta rama (`git diff 3f18376d..HEAD` no la toca); la anoto porque la vi.

## Lo que comprobé y está bien
**Pruebas nuevas (punto 1 del pedido).**
- `pruebas/v784/pago_extra.py`: con la v7.84 **PASA** (151 `ok_` + 52 `ok_control_`, 0 errores de consola; `pe_nueva.json`). Con la v7.83.1 **FALLA 126 de 198**, 0 controles fallan; motivo correcto: no hay campo `#xRest`, el aviso es `extra_over` en rojo («…Anotá ₡50,000 aquí y los otros ₡1,400 en otra deuda.»), el botón sigue «Anotar el pago extra» y el pago no se anota (`pe_vieja.json`). Cubre los 10 puntos de 6aa.4: cambiar la deuda y la sugerida (con B1 en los dos sentidos), justo al saldo (con la tolerancia ₡0,50/₡0,51), ₡1,400 de más, tres partes en el orden del plan, otra en el campo (con `cero` 0,40), más que todo (`extra_over_all` en rojo y «todo + ₡0,50» sí se anota), una deuda y tres con dos en cero (`extra_over_one`), Deshacer (pregunta con el total, saldos exactos, pagos quitados), `{n}` 2 y 3, 320 px (campo, etiqueta y botón dentro del ancho, sin desborde). Además: letra normal vs rojo (comparando colores), cajitas con la suma, `grp` igual y nuevo, `extraCount` (3 extras previos + repartido = no gana `extra5`), `s_double` no, historial de la parte 2, inglés. El modelo del reparto está escrito desde 6aa.1–6aa.2 con sus propias funciones; del código toma solo ids y `wiOrder()` (6aa lo delega). Las esperas son fijas (200–900 ms), no por condición: con carga podría fallar sin motivo; hoy no pasó.
- `pruebas/v784/una_raya.py`: con la v7.84 **PASA** (12 casos: 320/390/440 × día/noche × PRO/sin PRO; 1 raya; control «dos» ve 2 y «cero» ve 0; `ur_nueva.json`). Con la v7.83.1 **FALLA 24** (`ok_*_una` y `ok_*_una_despues` en los 12 casos, con **2 rayas** en todos, p. ej. 320 día sin PRO filas 457 y 470; controles pasan; `ur_vieja.json`). Mide píxeles, no CSS; sus controles inyectan y quitan rayas. Coincide con lo que el spec 6ab.1 dice que midió.

**Pruebas viejas adaptadas (punto 2).** Ninguna se debilitó; las tres cambian el valor esperado al que dice el spec:
- `v758test.py` p04: el control «con dos deudas» espera `extra_pass` con Carro (saldo 300,000 ≥ 50,000 → dos partes, 6aa.1 punto 2). Corrida `SOLO=p04` con la app nueva: 6 `ok_` verdaderos, textos «Visa debe ₡100,000. Te sugiero pasar los otros ₡50,000 a Carro.» / «Visa owes ₡100,000. I suggest moving the other ₡50,000 to Carro.».
- `v7662/k5-extra.py`: con ₡400,000 sobre un saldo de ₡310,000 ahora espera cajitas «₡400,000» y «77 h» (6aa.1 punto 4; piso(440,000 ÷ 5,202.3) − 7 = 77) y sigue pidiendo el saldo en el aviso. Corrida: 94 `ok_`, 0 falsos.
- `v729test.py` `extra_over_blocked`: 9,999,999 → 99,999,999. Justificado: el demo base suma ₡16,220,000 (620,000 + 6,400,000 + 9,200,000), así que 9,999,999 ya no se bloquea, se reparte. Corrida completa: 96 valores, ninguno falso, `extra_over_blocked` True.
- `v760test` s-01, `v760b` t3-01, `v764/q24`: solo el nombre del caché → `homecoming-v7.84`, que es lo que dice `app/sw.js:2`.

**Textos (punto 4).** Las 9 claves (`f_extra_rest`, `confirm_extra_pass`, `extra_pass`, `extra_pass_n`, `extra_over_all`, `pay_toast_n`, y las que usan: `extra_over_one`, `wi_part`, `list_and`) son **iguales letra por letra** al spec en ES y EN (`chk_textos.py` contra `I18N` en el navegador: 0 diferencias). Paridad 1:1: 1,078 claves en ES y 1,078 en EN, ninguna solo de un lado. `{parts}` se arma con `t('wi_part')` por pieza y `andList` → `t('list_and')`: todo del diccionario (regla 7). Nombres de deudas con `esc()` en aviso y opciones (regla 6).

**Spec y código (punto 5).** 6aa.1: 1 tolerancia `v>d.balance+.5` ✓; 2 `extra_pass`/`extra_pass_n` con `{next}` = la del campo, clase `hint` en vez de `warn` (letra normal), campo `#xRestW`, B1 (`dataset.mine` + sigue en la lista), botón `confirm_extra_pass`, se esconde al dejar de pasarse ✓; 3 `extraRest` = `wiOrder()` sin la elegida y con `liveName` ✓; 4 cajitas con la suma de `P` ✓; 5 `extraParts` → `null` si sobra > ₡0,50; `extra_over_all` con más de una, `extra_over_one` con una ✓. 6aa.2: orden elegida → campo → demás en `wiOrder()`, `cents`, `extra:true`, interés 0, póliza 0, misma fecha, `cero` de 6y.2, resto ≤ ₡0,50 no se anota, parte de céntimos sí, mismo `grp` (`uid()+uid()`), horas de todas las partes (`h0` antes del bucle) ✓. 6aa.3: `pay_toast_n` con 2+, Deshacer del grupo entero (de la última parte a la primera, pregunta con el total, `ceroOf`), `extraCount` cuenta el grupo una vez, `s_double` no cuenta el grupo, historial igual, `okShared` acepta `grp` ✓. 6ab.1: `.card .doors.mv-row>.door{border-top:0;margin-top:0}` = «sin raya ni margen arriba, como `#bgCard`» (`#bgCard .doors .door{border-top:0;margin-top:0}`, `index.html:729`); la raya de la caja queda; `.card .door` tenía `margin-top:12px` (el «hueco de 12 px» del spec); `mv-row` solo se usa en «Tu mes» (`index.html:2376`) ✓.

**Reglas de CLAUDE.md.** Caché sube a `homecoming-v7.84` ✓; sin `(?<` en el diff ✓; `esc()` ✓; spec antes que código en 8c756437 → 435dd34f y d1299368 → 09a34f10 ✓ (pero ver hallazgo 3); sin nombres de modelo en los commits fuera del trailer ✓.

## Lo que no pude revisar
- iPhone y Safari: nada; solo Chromium (las dos pruebas nuevas lo dicen).
- La letra angosta (`FONTCONFIG_FILE=letra-angosta.conf`) para el «cabe a 320» de `pago_extra.py` y `una_raya.py`: no la corrí.
- La suite completa de CLAUDE.md contra la v7.84: corrí solo las nuevas, las adaptadas (p04, k5-extra, v729 entera) y `ultimo_pago`. Antes de subir toca la suite entera (regla del 27 oct).
- La corrección matemática del reparto más allá de los casos de la prueba: la mira el otro revisor. Lo que vi de paso está en el hallazgo 2.
- Si `ultimo_pago` (A) sigue inestable: una corrida no alcanza para afirmarlo ni negarlo.

## Archivos de esta revisión (scratchpad, temporales)
`/tmp/claude-0/-home-user-Homecoming/0eba196e-fdd3-5797-a57c-dd20704efd35/scratchpad/`: `pe_nueva.json`, `pe_vieja.json`, `ur_nueva.json`, `ur_vieja.json`, `up_00d7_v783.json`, `up_00d7_v7831.json`, `up_wt_v784.json`, `v758_p04.json`, `k5.json`, `v729.json`, `chk_textos.py`, `chk_demo.py`, `ultimo_pago_00d7.py` (copia de `00d7c54f:pruebas/v7831/ultimo_pago.py`), `cadena2.sh`.

Skills: ninguno aplicaba (informe en `.md` al montaje que pidió la coordinación; sin página ni gráfico).

## Cómo llegué aquí
- Supuse que la copia `s784-base2` es la v7.83.1 y `s7831-base` la v7.83: lo comprobé por `index.html` idéntico a `00d7c54f` y por el nombre del caché.
- Pesé más correr cada prueba contra las dos apps que leerla: una prueba que pasa y falla donde debe vale más que mi lectura. Lo del hallazgo 1 salió de que el diff del spec «revertía» 6z.5/6z.7, no de leer la rama.
- Dudas: si el ₡0,60 → «₡1» (hallazgo 2) le importa a Wilmer; si la inestabilidad de (A) existe en esta máquina (no la vi en una corrida).
- Sesgo posible: el revisor anterior propuso lo que 00d7c54f hizo; traté de no darlo por bueno por eso y lo verifiqué corriendo (B) contra las dos bases.
