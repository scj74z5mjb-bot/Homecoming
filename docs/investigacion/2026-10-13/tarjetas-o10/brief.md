# Encargo · tarjetas del kanban para O10 y «¿Ya pagaste?» (13 oct)

Lo escribe la coordinación del chat de diseño. Wilmer buscó O10 y «¿Ya pagaste?» en el tablero y no las vio: no eran tarjetas, vivían en el libro y en una página vieja. Van como tarjetas (libro KB: «Todo en el kanban»). Vos armás las tarjetas en un archivo; la coordinación las revisa, sube las fotos y las escribe en la base. **No escribas en la base, no subas fotos, no hagas commits.**

## 0. Antes de empezar
- Leé `CLAUDE.md`, el formato de las tarjetas (`git show origin/claude/tablero:docs/tablero/kanban/FORMATO.md`, entero), y para el estilo dos tarjetas ya contestadas: `/tmp/claude-0/-home-user-Homecoming/ed0c53c7-7d6f-58e0-9b01-b1c432a76c92/scratchpad/kb/tarjetas/dis-pro-pf4b.json` y `dis-pro-pf1b.json`.
- Fuentes (leélas enteras): `docs/investigacion/2026-10-05/finerd/maquetas/O/NOTAS.md` §10 («Dudas para Wilmer» y la tabla de textos `px_day_*`), `docs/DECISIONES.md` filas O10, N58-5, S1, BETA-YAPAGASTE y O2, los pasos del mapa (`git show origin/claude/tablero:.scratch/rediseno-a-beta/issues/12-o10-cierre-de-o.md`, `03-ya-pagaste-que-dia.md`, `27-pantallas-sin-maqueta.md`), y `docs/ESTADO.md` (busca «opción 1 es la que sí vamos a usar»).
- Repo `/home/user/Homecoming`. Escribí solo en `docs/investigacion/2026-10-13/tarjetas-o10/`.

## 1. Reglas de las tarjetas
- Le hablan de vos, voseo, frases cortas, voz activa, sin «Wilmer», sin nombres de modelos, sin códigos que no conoce sin explicar (no «W50», «T6», «S1b» sueltos; el `codigo` de la tarjeta sí va).
- Cada tarjeta: `contexto` con sus palabras entre comillas cuando las hay (**completas, sin recortarlas ni estirarlas**: error del 12 oct), una `pregunta`, de 2 a 4 `opciones` con la recomendada primero (`recomendada: true` y `porque`). Contexto hasta 1,200 caracteres.
- Montos siempre con coma de miles (₡1,300). Fechas reales con día de la semana si ponés alguna.
- Si una opción cambia la matemática, la tarjeta lo dice con el número.
- `chat: "Diseño"`, `columna: "te-toca"`, `orden` desde 32, `codigo` y `version` (lo que frena, del paso del mapa), `fecha`: dejá `"FECHA"` (la pone la coordinación con el reloj).
- `fotos`: solo capturas que ya existen en `docs/investigacion/2026-10-05/finerd/imagenes/` (por ejemplo `o4-s1b-hoja-despues-dia.jpg`, `o4-s1b-cajita-despues-dia.jpg`, `o4-o3c-despues-dia.jpg`, `o4-n585-despues-dia.jpg`). Miralas antes de elegirlas (con Read) y que el pie diga lo que se ve. En `src` poné `"PENDIENTE:<nombre del archivo>"`.

## 2. Las tarjetas (ids fijos)
1. `dis-o10-pordia-numero`: «Por día» muestra «unos ₡1,300» (redondeado hacia abajo a la centena) y la cuenta da ₡1,376; si vuelve el recibo de «Hasta que te paguen», ¿qué número muestra? Juntá aquí la duda 13: «Redondeado» ¿hacia abajo (nunca promete más de lo que hay) o el redondeo común (₡1,400)? Recomendada: un solo número en todas partes, hacia abajo.
2. `dis-o10-30-19`: la hoja dice «Entre 30 días, de un pago al siguiente» y la cajita de al lado «19 días». Opciones claras; la recomendada no cambia la matemática (cambiar a «los días que faltan» es lo que se pausó el 9 oct, O2c: decilo con el ejemplo de NOTAS).
3. `dis-o10-ingles-dia`: los textos en inglés nuevos de «Por día» (`px_day_days`, `px_day_per`, `px_day_round`, `px_day_close`) y los dos consejos que cambian (`ct_mn1_b`, `ct_mn1n_b`, español e inglés). Poné cada texto en `ejemplos` (`escribis` = español, `queda` = inglés, `nota` = la clave). Opciones: aprobarlos todos / cambiar alguno (que lo escriba en la nota).
4. `dis-o10-36`: quedan 14 textos en español con espacio antes de «%» (lista en NOTAS §10 duda 10; ojo: un aviso de App dice que en la v7.60 son 13 y que 3 usan un espacio duro). Él ya dijo «36% es lo que habíamos decidido, no sé por que el porcentaje tiene ese espacio» (N58-5). Recomendada: sin espacio en todos.
5. `dis-o10-sticker`: el cuarto sticker del carrusel asoma 10 px. Opciones: dejarlo / achicar el espacio entre stickers / achicar los stickers (lo que no quiso). Decí que se cruza con PM15.
6. `dis-yapagaste-dia`: «¿Ya pagaste?»: ¿pregunta el día que te pagan o el día que vence cada deuda? Sus palabras del 6 oct («la opción 1 es la que sí vamos a usar porque no cuesta nada y solo es de programar para que el día de pago le pregunte a las personas si ya pagaste») y su pregunta del 13 oct («debería de preguntar cuando te pagan?»). Recomendada: **el día que te pagan**. Porque: en la app «día de pago» ya es ese día; es una sola pregunta por pago, no una por deuda; calza con la lista «El día de pago, en este orden» con ✓; y los vencimientos ya tienen recordatorio de calendario. Costo que hay que decir: si le pagan por día o sin fecha fija (el barbero), depende de otra cosa que todavía no está (`payday:30`, mapa paso 03). Otra opción: el día que vence cada deuda (no depende de eso y se podría adelantar; más preguntas). Sin app instalada con avisos ni servidor, la pregunta sale **al abrir la app** ese día o después, no como notificación: decilo.

F3 (pólizas y comisiones) **no** va aquí: se pregunta una vez en el paso 11.

## 3. Entrega
- `tarjetas.json`: una lista con las 6 tarjetas, JSON válido, campos del formato.
- `NOTAS.md`: de dónde sale cada dato (archivo y sección), qué fotos miraste y por qué las elegiste, y dudas.
- Comprobá con un guion corto que cada tarjeta tiene los campos obligatorios, ids únicos con prefijo `dis-`, letras sin repetir, una sola recomendada, largos dentro del tope, y ninguna palabra «Wilmer» ni nombre de modelo. Mostrá que el guion falla con una tarjeta rota a propósito.
