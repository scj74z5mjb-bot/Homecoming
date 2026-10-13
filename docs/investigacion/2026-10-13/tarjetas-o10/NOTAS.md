# Tarjetas de O10 y «¿Ya pagaste?» (13 oct)

Encargo: `brief.md` (esta carpeta). Salida: `tarjetas.json` (6 tarjetas, `orden` 32 a 37) y `validar.py`. No se escribió en la base, no se subieron fotos, no se hizo commit. La línea `const WEBP=` no se imprimió; no se abrió ningún `.xlsx`.

## De dónde sale cada dato

| Tarjeta | Dato | Fuente |
|---|---|---|
| todas | formato de la tarjeta, topes (título 200, contexto 1,500; el encargo pide 1,200) | `git show origin/claude/tablero:docs/tablero/kanban/FORMATO.md` (entero) |
| todas | estilo | `kb/tarjetas/dis-pro-pf4b.json` y `dis-pro-pf1b.json` (scratchpad) |
| 1 | ₡41,292 «lo que te queda», ₡1,376 por día, «unos ₡1,300», «Entre 30 días…», «Redondeado» | foto `o4-s1b-hoja-despues-dia.jpg` y `maquetas/O/NOTAS.md` §10 (fila S1b, dudas 1 y 13) |
| 1 | el recibo del spec dice «unos ₡1,376 por día» | `NOTAS.md` §10 duda 1 (cita el spec 6e8; no abrí el spec) |
| 1 | cita «Lo de hacia abajo a la centena, apesta…redondeado.» | `LENGUAJE.md` punto 34 y `docs/DECISIONES.md` fila S1. Es la primera frase de su mensaje; la que sigue («Con lo del texto pensá que el app va a ir nativa…») no se cita |
| 1 | cuentas de las opciones (calculadas por mí): 30 × ₡1,300 = ₡39,000, sobran ₡2,292; 30 × ₡1,400 = ₡42,000, ₡708 de más; ₡1,376 − ₡1,300 = ₡76 | aritmética, corrida con Python |
| 2 | «19 días · hasta el 24», 30 contra 19, la pausa de O2c | foto `o4-s1b-cajita-despues-dia.jpg`; `NOTAS.md` §10 duda 3; `LENGUAJE.md` puntos 33 y 34; `DECISIONES.md` fila O2 |
| 2 | cita «ok entonces no la caguemos con la 02c… pensemos en opciones…» | `ESTADO.md` línea 132, `LENGUAJE.md` 33 y `DECISIONES.md`. **Los «…» están en todas las fuentes; no encontré el mensaje original** para saber si son suyos o de quien lo copió. La cita va igual que en las fuentes |
| 2 | ₡41,292 ÷ 19 = ₡2,173 y ₡41,292 ÷ 30 = ₡1,376 (₡797 de diferencia) | aritmética (₡2,173,26 y ₡1,376,4) |
| 2 | el 9 oct eligió dividir con los días que faltan | `LENGUAJE.md` 33 (parafraseado, sin comillas: es un renglón de una lista de letras) |
| 3 | los 4 `px_day_*` y los 2 consejos, español e inglés | `maquetas/O/index.html.patch` (`px_day_*`: líneas 482 en español y 637 en inglés; los dos consejos con «por día»: líneas 451 en español y 606 en inglés) y la tabla de `NOTAS.md` §10 |
| 3 | «La app no ve lo que gastás» se quitó porque lo pidió | `NOTAS.md` §10, fila `px_day_close` |
| 4 | lista de textos con «%» y las dos cuentas (14 y 13) | `NOTAS.md` §10 duda 10; `DECISIONES.md` fila O10 (aviso de App sobre la v7.60) |
| 4 | cita «36% es lo que habíamos decidido…» | `DECISIONES.md` fila N58-5 (sin la letra «b — » del principio, que era su elección de opción) |
| 5 | 10 px = 22 − 12; stickers de 93,3 px (v7.57) y 87 px (achicados) a 390 | `NOTAS.md` §10 fila O3c y duda 5; `NOTAS.md` §5 duda 1 |
| 5 | PM15: el cuarto no asoma en la app | `.scratch/.../27-pantallas-sin-maqueta.md` (contexto y «se cruza con O10») |
| 6 | citas del 6 y 13 oct | `ESTADO.md` línea 137 (6 oct); el 13 oct, solo en `brief.md` |
| 6 | «¿Ya pagaste?» es una tarjeta de Hoy, sin banco ni permisos; el informe decía «el día que vence» | `docs/investigacion/2026-10-05/finerd/servidor/SINTESIS-servidor.md` (líneas 9, 22 y 59) |
| 6 | hoy la app pone el 30 de día de pago | `docs/respaldo-auto/a1578a43/campos/g1-bienvenida/1-ataque.md` línea 14 y paso 03 del mapa («`payday:30`, hoy queda para después de la beta») |
| 6 | viernes 30 de octubre de 2026 | `date -d 2026-10-30` |
| códigos | `version`: O10 frena v7.65 (los «36 %») y v7.66 (Tu mes); PM15 frena v7.64; «¿Ya pagaste?» frena v7.68 | pasos del mapa 12, 27 y 03 |

## Fotos elegidas (las miré una por una con Read)

Todas de `docs/investigacion/2026-10-05/finerd/imagenes/`, día, 390 px, maqueta O.

- `o4-s1b-hoja-despues-dia.jpg` (tarjetas 1, 2 y 3): la hoja de «Por día». Se ve «Lo que te queda ₡41,292», «Por día unos ₡1,300», la fila «Entre 30 días, de un pago al siguiente · ₡1,376 por día», «Redondeado · unos ₡1,300» y el cierre con «gastás más». Muestra juntos los dos números de la tarjeta 1 y los 30 días de la 2. Sirve para el español de la 3.
- `o4-s1b-cajita-despues-dia.jpg` (tarjeta 2): las dos cajitas, «Por día · unos ₡1,300 · del mes, parejo» y «Hasta que te paguen · 19 días · hasta el 24».
- `o4-n585-despues-dia.jpg` (tarjeta 4): paso 4 de Armá tu plan con «(36% al año)» sin espacio.
- `o4-o3c-despues-dia.jpg` (tarjeta 5): la tira de logros, tres stickers y el cuarto cortado a la derecha («Tu…», «Ya…»).
- Tarjeta 6 sin foto: no hay captura de la tarjeta «¿Ya pagaste?» (no existe todavía) y no quise poner una que no dijera lo que la pregunta trata.

No miré las de noche. En la foto del sticker la cajita 1 dice «Una semana de trabajo» con su sticker y las otras dos son cajitas vacías «No. 12» y «No. 17»; no tiene que ver con la pregunta.

## Dudas y cosas que no comprobé

1. **La cita «ok entonces no la caguemos con la 02c… pensemos…»** lleva «…» en todas las fuentes. Si el recorte lo hizo otra persona, la tarjeta cita un recorte. La coordinación tiene el mensaje original si quiere comprobarlo.
2. **«Debería de preguntar cuando te pagan?»** (13 oct) solo está en el encargo; no encontré el mensaje. La cité tal cual está en el encargo.
3. **Los «unos 14» textos con «%»:** en esta rama la app es la v7.51 y no tiene la v7.60 (`origin/proto/l-cambiar` es la v7.57). No pude contar los 13 de App. La tarjeta dice «unos 14» y que la cifra exacta sale al buscarlos. Los ejemplos de textos de la tarjeta 4 son los de `NOTAS.md` §10 duda 10, con 36 % puesto en lugar de `{rate}`.
4. **«Hoy la app pone el 30»** (tarjeta 6): sale de una revisión de campos hecha sobre v7.51 y del paso 03 del mapa. No lo comprobé en la v7.60.
5. **Tarjeta 5, opción B** (espacio de 12 a 8 px: asoman 14 px, stickers +3 px): es cálculo mío con la regla `(100% − 24px)/3` de `NOTAS.md`; no se midió en ninguna maqueta. La tarjeta lo dice. Tampoco comprobado en iPhone ni en Safari.
6. **Tarjeta 5:** la recomendada es dejarlo en 10 px. Tengo confianza media: en la foto ya se nota que hay más, pero con una foto de Chromium no puedo saber cómo se siente en el iPhone.
7. **Tarjeta 2:** recomendé dejarlo (A) y no la frase aclaratoria (B). La duda es real (30 y 19 juntos pueden confundir) pero no hay prueba con personas, y él ya dijo que ve «demasiado texto» en otras hojas. Si prefiere B, hay que escribir el texto en español e inglés.
8. **Tarjeta 1, opción A:** con «un solo número» la hoja sigue mostrando ₡1,376 como paso de la cuenta (no es un segundo resultado: es la cuenta antes de redondear). Lo escribí así en la opción. Si él quiere que ₡1,376 no aparezca en ninguna parte, es otra opción y no está.
9. **Palabras de la tarjeta 3:** en `ejemplos` el campo `escribis` lleva el español y `queda` el inglés, como pidió el encargo; la página los rotula «escribís → queda», así que los rótulos no calzan con lo que significan. Si se ve raro en la página, avisar a Tablero.
10. **No comprobado en la página del tablero** (cómo se ven las tarjetas, ni el límite de largo de `ejemplos`).
11. **Revisión independiente (`revisor-entrega`):** no la corrí; me la pidieron aparte y la coordinación revisa.

## La prueba del guion (`validar.py`)

`python3 validar.py` sobre `tarjetas.json`: **6 tarjetas, 0 fallas**. Comprueba: campos obligatorios, `chat: Diseño`, `columna: te-toca`, ids únicos con `dis-`, `orden` desde 32 sin repetir, `fecha: "FECHA"`, de 2 a 4 opciones con letras A, B, C… sin repetir y en orden, una sola recomendada con `porque` y primera, títulos, contextos (tope 1,200) y preguntas dentro del tope, fotos con `PENDIENTE:` y archivo que existe, ninguna palabra «Wilmer» ni nombre de modelo, códigos sueltos (S1b, W50…), tuteo, montos de ₡4 cifras o más sin coma, y que cada cita de sus palabras esté completa en la tarjeta y tal cual en las fuentes.

Falla con tarjetas rotas a propósito (15 de 15 fallaron, cada una con su error): sin pregunta, id repetido, prefijo `app-`, letra repetida, dos recomendadas, ninguna recomendada, contexto de 1,300, «Wilmer», «ChatGPT», «₡1300», cita recortada, foto que no existe, foto sin `PENDIENTE:`, código suelto «S1b», columna `hecho`. Una cita que no estaba en la fuente hizo fallar al guion la primera vez (cita con el punto de cierre dentro de las comillas): lo arreglé en el guion, no en la cita.

Límites del guion: el tuteo y los códigos son heurísticas; no revisa ortografía, ni que el pie diga lo que se ve (eso lo miré yo).

## Skills (regla 11)

No cargué ninguno: no hubo página, gráfico ni documento, solo un JSON y notas. `artifact-design` no aplicaba (no se publica).
