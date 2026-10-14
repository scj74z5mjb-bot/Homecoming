# Revisión independiente de la maqueta Q · 13 oct 2026

Revisó un agente aparte (modelo grande, con el texto íntegro de `.claude/agents/revisor-entrega.md`; solo leyó e informó). La Q la había armado el modelo rápido. Hora de Costa Rica: 3:11 a. m. al empezar el hilo.

**Veredicto del revisor: «se puede entregar diciendo X».** Sin hallazgos graves en la app. Los md5 cuadran, las 8 medidas dan lo mismo que NOTAS (normal y con `--romper`) y no se perdió ninguna clave del diccionario en el merge (1 115 = 1 115; la única nueva es `pf_seal_alt`).
**No comprobado en: iPhone, Safari de iOS, WebKit, visor de claude.ai.** El revisor tampoco corrió `preparar_base.sh` desde cero ni probó `syncJoin` con un servidor real (lo hice yo después con `preparar_base.sh`: cuadra).

## Hallazgos y qué se hizo (commits nuevos en esta rama; no se reescribió nada)
| # | Gravedad | Hallazgo | Qué se hizo |
|---|---|---|---|
| 1 | media | NOTAS decía «comas en la hoja del ingreso con la quincena» y no se medía: la medida abría la hoja con `ingEdit=true;shIng()`, que vuelve a poner `ingEdit=false` (error 4 de NOTAS §3) y la lista de campos salía vacía | Corregido en `q-func.py` (clic real en `#ingChg`; exige `pQa=700,000`). El sueldo «1450000» sin coma al abrir es la duda 6 (viene de la O) y la medida lo deja pasar nombrándolo |
| 2 | media | `syncJoin`/`applyShared` no tocan `S.pro` (no está en `SH_KEYS`): al conectar con otro teléfono, los gastos del PRO de este se quedan, también los de ejemplo | **Necesita decisión de Wil** → tarjeta `dis-q-otro-telefono` (tanda 2). No se toca la maqueta: no tiene conexión real |
| 3 | media | La duda 4 (consejo dos veces) contradice PF4 B del libro (en Tu plata «el sabías que, sobra») | **Decisión de Wil** → tarjeta `dis-q-consejo` (tanda 1), presentada como choque con lo que ya eligió |
| 4 | media-menor | Sabotajes propios del revisor: S3 (quitar la coma de la póliza de «Ya pagué») no lo atrapaba ninguna medida; S2 (quitar `esc()` del título de `shPfItem`) lo atrapaba solo por casualidad | Medidas nuevas `comas-poliza-yp3` y `pf2a-escapa-el-comercio-en-la-hoja-del-gasto` (el comercio pegado se mide como texto literal, con entidades numéricas para que no dependa de las mayúsculas). Cada una **vista fallar** con su sabotaje y pasar sin él |
| 5 | menor | Tres comprobaciones de `q-func.py` que no comprobaban nada (`if …: pass`; `!= […] and len(a) != 4`; `h not in (None, …)`) | Arregladas: `src-ejemplo` (y `src-ejemplo-no-se-ve`, con sabotaje que sí la hace fallar), hoja A (lista exacta) y bienvenida en inglés (ahora llega al paso 4 y exige la frase). Las dos últimas estaban mal escritas de verdad y fallaron al volverlas estrictas; se corrigieron con lo que la Q hace de verdad |
| 6 | menor | Los sabotajes del autor son muy amplios (letra de 11 px en todo, PRO entero encendido…): prueban que la medida corre, no que atrape un retroceso puntual | No se cambió. Queda dicho: «cada una vista fallar» es cierto en lo literal; la cobertura fina es la de los sabotajes nuevos de arriba |
| 7 | menor | `q-humo.py` solo corría de día y sin «La O, tal cual» | Ahora: día y noche × `pro`, `sin` y `o` × es y en (`?q=fila` solo con el PRO): 964 estados, 0 con algo malo, 0 errores; con `--romper` falla en la primera variante |
| 8 | menor | Hoja del PRO a 320 con el PRO encendido: «Apagar el PRO» mide 76 px (dos renglones) y «Ahora no» 52 | Corregido en la Q (`#sheet .pp-pair{align-items:stretch}` en `ed_q.py`; **Q nueva `4632d553` sin WEBP, `87bcd233` con WEBP**; parche `index.html.patch` rehecho y comprobado con `patch`). Medida nueva `pf1c-hoja-botones-misma-altura-320` (día y noche, es y en): **falla con la Q vieja** (`[76, 52]` en los cuatro) y pasa con la nueva; con su sabotaje falla |
| 9 | menor | NOTAS l.3 dice «nada commiteado» (está en `9209d51`); el handoff dice «7 dudas» y NOTAS tiene 10; el handoff dice «5,5 MB» y `armar_pub.py` da 6,03 MiB; `q-hojaA.py` l.12 pide `ref-O9/oing9.html` que ya no se usa | Dicho aquí. Valen estos números: **10 dudas en NOTAS §4** (las 7 del handoff + 3), **6,03 MiB** para publicar. No toqué el handoff (es historia) ni la cabecera de `q-hojaA.py` |
| 10 | dudoso | La puerta 11b de «Lo básico» sigue, aunque PF1 C dice «solo la fila en Tu plata» | **No es pregunta nueva:** la puerta 11b la aprobó Wil el 9 oct (libro L32, LENGUAJE 11 «b») y PF1 C habla de la fila al final de Tu plata, no de las hojas. Queda como está; lo digo por si él la cuenta como otra entrada |

## Números de después de los arreglos (todo sobre la Q `4632d553`; salidas en `salidas/tras-revision/`)
- `q-func`: **47 comprobaciones** (las 43 de antes + `src-ejemplo-no-se-ve`, `comas-poliza-yp3`, `pf2a-escapa-el-comercio-en-la-hoja-del-gasto` + la de los botones a 320). Corrida de 46: 0 con falla y 46 de 46 fallan con su sabotaje; la 47 (`pf1c-hoja-botones-misma-altura-320`) se corrió aparte: pasa sobre la nueva y falla sobre la vieja y con su sabotaje.
- `q-igual`: 520 de 520 y 56 de 56 iguales (sabotaje: 288 y 4 distintas). `q-montos`: 44 de 44 (sabotaje: 99). `q-pf6-mate`: 36 de 36 (sabotaje: 64). `q-hojaA`: 9 de 9 (sabotaje: 9 de 9 fallan). `q-desbordes`: 312 de 312 sin falla (sabotaje: 312 de 312 fallan). `q-alto`: Tu plata con el PRO 3 767 · 2 786 · 2 940 · 2 807 px, Hoy 1 207 → 1 404 px (igual que antes). `q-humo`: 964 estados, 0 malos.
- `pub/probar_Q.py` sobre la página nueva (la que no corrió el revisor): **91 de 91**, 6,03 MiB.
- **Sigue sin comprobarse:** iPhone, Safari de iOS, WebKit (no hay en este contenedor), visor de claude.ai, `syncJoin` con un servidor real.

## Qué espera a Wil (de esta revisión)
Tanda 1, en el kanban («Te toca»): `dis-q-consejo`, `dis-q-quincena`, `dis-q-anota-pega`, `dis-q-pro-dos-veces`. Tanda 2 (ver «Revisión 2»): `dis-o10-menos-texto` y `dis-q-comas-al-escribir`. No se pregunta `pf_seal_alt` (el inglés de la caja de paso): se va con el sello.

---

# Revisión 2 · 13 oct, tarde (consejo fuera de Tu plata, medidas, libro, tarjetas)

Revisor independiente: modelo grande, esfuerzo high (escrito en la llamada, regla T037). Revisó el cambio de `ee4ada7e` (sin WEBP) / `fc7c6cb7` (con WEBP), las medidas tocadas, el libro, `.claude/settings.json` y la tanda 2. **Veredicto: se puede entregar diciendo lo que sigue.** Sin comprobar en iPhone, Safari de iOS, WebKit ni el visor de claude.ai (solo Chromium); no pudo leer las respuestas del kanban (no tiene esa herramienta).

Lo que dio bien: el consejo sale de Tu plata con el PRO prendido y queda uno solo en Hoy (4 ejemplos × 4 pestañas × es y en; 0 dentro de las 5 hojas); `q-func` 47 de 47 y su check nuevo falla también con el sabotaje contrario (`pfNoTip=()=>true`); `q-igual` detecta dos diferencias reales inventadas en copias (consejo movido al final de Tu plata: 140 distintas; botón «Usar» del ahorro quitado: 140 distintas), o sea que la normalización no esconde lo que importa; `preparar_base.sh` desde cero da los md5 nuevos.

| # | Gravedad | Hallazgo | Qué se hizo |
|---|---|---|---|
| 1 | media | El aviso D019 que el libro cita no existía | Escrito (para App y Tablero) en `docs/avisos.md` |
| 2 | media | La tarjeta Q7 decía que la Q muestra comas al abrir; el sueldo de la hoja del ingreso sale sin coma ya al abrir (viene de la O) | Tarjeta corregida |
| 3 | menor | Tarjeta «menos texto»: la frase de arriba tiene 17 palabras, no 15; «es el que aprobaste» sin fuente | Corregido: 17, y «es el texto de la maqueta O con tu hoja A» |
| 4 | menor | Q5 (arranque) y Q6 (otro teléfono) no las pidió Wilmer; Q6 está fuera de la beta | Sacadas de la tanda 2. Q5 sigue como propuesta (arranca apagado); Q6 va en D019 como «fuera de la beta» |
| 5 | menor | `ARRANQUE-CHAT-NUEVO.md` paso 6 seguía diciendo que el esfuerzo sale por `effortLevel` | Corregido |
| 6 | menor | En «La O, tal cual» el consejo sale en Hoy y en Tu plata el mismo día; el nombre del modo engaña | No se cambia: está dicho en Q1. Va a Wilmer en la respuesta del hilo |
| 7 | menor | El commit `d405337` decía «medidas al día» con `q-igual` en rojo (arreglado en `4d407c5`); las salidas de `ee4ada7e` solo estaban en el scratchpad | Salidas en `salidas/tras-consejo/`; error en ESTADO punto 29 |
| 8 | menor | Referencias viejas: md5 en NOTAS, REVISION, ESTADO y MEMORIA-CORTA; «otras 3» tarjetas; D018 decía que O10 no tenía respuesta | Actualizadas |
| 9 | dudoso | O10 dice «se le preguntó en el hilo» y no se le había preguntado | Libro corregido; se le pregunta en la respuesta del hilo |

Números sobre la Q `ee4ada7e` (salidas en `salidas/tras-consejo/`): `q-func` 47 de 47 (sabotaje: 47 de 47 fallan); `q-igual` 520 de 520 y 56 de 56 iguales (sabotaje: 288 y 4 distintas); `q-montos` 44 de 44 (sabotaje falla); `q-pf6-mate` 36 de 36 (sabotaje falla); `q-hojaA` 9 de 9 (sabotaje: 9 de 9 fallan); `q-desbordes` 312 de 312 (sabotaje: 312 de 312 fallan); `q-alto` igual que antes; `q-humo` 964 estados, 0 malo; `pub/probar_Q.py` **91 de 91**, 6,03 MiB.
Nota del revisor, sin cambio: `.claude/agents/revisor-entrega.md` sigue con `model: sonnet`; la llamada lo pasa por encima (regla T037).

Llamada del revisor (Revisión 2): agente `revisor-entrega`, modelo grande (`opus`), esfuerzo `high`, escritos en la llamada; lanzada 2026-10-13 19:44:19Z, terminó ~20:03Z; tool_use id `toolu_012xT71RESr3eYF6cAmj63SJ`. Regla (coordinación, 13 oct): todo informe de revisión lleva hora UTC, id de la llamada, modelo y esfuerzo.

---

# Revisión 3 · 13 oct, tarde (la hoja «Por día» sin la frase de arriba; Q `d6b9b3e6` / `5636fe10`)

Revisor independiente: modelo grande (`opus`), esfuerzo `high`, escritos en la llamada. Llamada lanzada 2026-10-13 21:58:57Z, terminó ~22:24Z; tool_use id `toolu_01K378p82zeZFEp76UnJFcdP`. Veredicto: **se puede entregar diciendo X** (solo Chromium: no comprobado en iPhone, WebKit ni visor de claude.ai; no pudo leer el kanban, así que «A y A, sin nota» de Wilmer lo da el autor). Sin hallazgos graves.

Lo que dio bien: armó la Q desde git y dio los dos md5 (`d6b9b3e6` / `5636fe10`); el parche rehecho da `d6b9b3e6`; `shWeek` solo difiere en el párrafo quitado; 0 restos de `px_day_sheet` o de la frase; paridad es/en 1114 y 1114; la hoja a 320/360/390, día y noche, es y en (24 casos) quedó con cajita doble, 3 filas y cierre, 10 px entre la cajita y las filas, 0 fuera de pantalla; `q-igual` detecta dos diferencias inventadas en la hoja (texto de una fila: 56 distintas; hueco vacío: 56 distintas).

| # | Gravedad | Hallazgo | Qué se hizo |
|---|---|---|---|
| 1 | menor | D020 decía «sale `px_day_sheet` en `shWeek`» y la v7.60 no tiene ni uno ni otro (llega con P34) | Aviso D021 que lo corrige; nota en `O/NOTAS.md` sobre la fila `px_day_sheet` |
| 2 | menor | D020: «solo P25 toca Armá tu plan» era corto (también P31 y P35) | D021 |
| 3 | menor | El check de `q-func` es estrecho (dos palabras; no ve otra redacción, un hueco, un cierre cambiado) | Dicho en NOTAS; lo cubre `q-igual`. No se amplió |
| 4 | menor | Fila O10 decía 3:27 p. m. y el resto 3:26 p. m. | Corregido a 3:26. La A de `dis-o10-pordia-numero` sigue siendo un supuesto (su nota «poner 1376 no?» sin aclarar) |
| 5 | menor | `400daf3` junta varios cambios (Q, libro de Q7, A024 en D020, avisos vistos) | Aceptado, no se reescribe la historia; desde ahora un commit por cambio |
| 6 | menor | MEMORIA-CORTA decía «con revisiones» sin anotar esta | Esta sección |

Salidas de las medidas sobre esta Q: `salidas/tras-por-dia/` (`q-func` 48 de 48, `q-igual` 520/56/56 y 288/4 con sabotaje, `probar_Q.py` 91 de 91). El revisor no las volvió a correr; las leyó.


---

# Revisión 4 · 13 oct, noche (la etiqueta «PRO» hecha en código; Q `3db83818` / `0260bc57`, commit `0d7d41c`)

Revisor independiente: modelo grande (`opus`), esfuerzo `high`, escritos en la llamada. Llamada lanzada 2026-10-14 03:58:10Z (13 oct, 9:58 p. m. CR), terminó 04:30:39Z; tool_use id `toolu_01CuMnjw4Gou22E9KmJEp6ou`. Veredicto: **se puede entregar diciendo X** (solo Chromium: no comprobado en iPhone, Safari de iOS, WebKit ni visor de claude.ai; no pudo verificar las palabras de Wilmer ni volver a correr las medidas distintas de `q-func`).

Lo que comprobó: armó la Q desde git y dio los mismos md5; el parche da `3db83818` sobre PF `8fb70f06`; `:root` y los tokens iguales a PF; ningún color escrito a mano, ningún `(?<`; `pf_seal_alt` ya no existe; contraste de la letra 7,79:1 en los dos temas; la letra mide 32,2 px y queda a 3,9 px del aro en la de 44. Puso sabotajes propios contra `q-func`: 9 los atrapó la medida, 6 no, y 1 solo por casualidad.

| # | Gravedad | Hallazgo | Qué se hizo |
|---|---|---|---|
| 1 | media (diseño) | Con el PRO prendido «PRO» sale dos veces: en la fila (etiqueta + «Presupuesto PRO · Activo»; a 320 px el título pasa a dos renglones) y en la hoja (etiqueta de 72 px encima de «Presupuesto PRO», con y sin el PRO) | No se cambia solo: va a Wilmer como pregunta, con captura |
| 2 | media-menor | El comentario decía que la etiqueta va `aria-hidden` porque la fila ya lo dice con texto; desde Q4, sin el PRO ya no lo dice (el lector de pantalla no anunciaba «PRO») | La etiqueta de la fila lleva `aria-hidden` solo con el PRO prendido; comentario corregido; medida nueva |
| 3 | media-menor | ESTADO l.35 y MEMORIA-CORTA l.10 seguían con la Q vieja; `salidas/tras-sello/` no decía sobre qué md5 se corrió | Actualizados; las salidas de esta vuelta dicen su md5 |
| 4 | menor | Seis sabotajes no atrapados: «PRO» puesto con CSS (s06), etiqueta en Ajustes sin el PRO (s08), etiqueta de 30 px a 320 (s10), sin aro (s11), hoja con opacidad .15 (s12), esquinas rectas (s15); y la etiqueta quitada de la fila con el PRO prendido (s14) solo por casualidad | Medidas nuevas en `q-func` (ver NOTAS, nota de arriba) |
| 5 | menor | Libro Q5 citaba esta revisión y un «§ sello» que no existen; capturas puestas como fuente | Corregido |
| 6 | menor | Hora de NOTAS (12:5x a. m. UTC) y de Q4 (8:5x p. m. CR) no cuadraban con el commit (03:57Z = 9:57 p. m. CR) | Corregidas |
| 7 | menor | Un «ChatGPT» en un comentario de Python de `ed_q.py`; el HTML trae 4 nombres heredados de la v7.57 (2 «ChatGPT», 2 «Astra») que ya están en `app/index.html` | Comentario de Python corregido; los 4 heredados no son de la Q y se dejan (cambiarlos es tocar `app/`) |
| 8 | menor | `.pf-seal` usa `font-weight:800` y tamaños sueltos fuera de la escala de la app; en iPhone el 800 de SF puede salir más ancho | Se deja y se dice: pregunta de diseño para Wilmer / App; no comprobado en iPhone |
