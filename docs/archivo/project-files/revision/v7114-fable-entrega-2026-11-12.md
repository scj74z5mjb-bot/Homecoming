# Revisión de entrega · v7.114 (eb7fd82d → 29a4c424, `proto/v7114-int`) · 12 nov 2026

Revisor: agente revisor-entrega (Fable). Este agente no puede escribir archivos de informe. App guardó su texto tal cual a las 07:00Z.

**Veredicto: no sube todavía.** Una prueba vieja (`v7101test.py`) está roja por esta versión en 4 casos. Esa prueba quedó fuera de la lista de la corrida final, junto con otras 14 `*test.py` y unas 48 pruebas de subcarpetas. Además, la corrida final no ha terminado. Es trabajo de horas. No encontré ningún error de plata.

No cambié nada: sin commits, sin `git add`, sin stash. El worktree sigue limpio en 29a4c424.

## Lo que está bien (comprobado)

- **Caché y versión:** `app/sw.js` dice `homecoming-v7.114` y `APP_V='7.114'`. La línea de FB_PHONE solo cambia en la versión. La de `WEBP` es idéntica a la v7.113 (comparadas sin imprimirlas).
- **Lookbehind:** 0 apariciones de `(?<` en `app/index.html` y `app/sw.js`.
- **Diccionario:** 1,203 claves en ES y 1,203 en EN, con las mismas variables `{…}`. Hay 23 claves nuevas, todas con texto en el spec. Solo cambia `dh_zero` (espacio que no parte, 6n.8 c). No se quitó ninguna.
- **`esc()`:** leí cada HTML nuevo (`ypHTML`, `shYp`, `dcRow`, `shDCol`, `dcarCard`, la fila de Deudas, `onbDay`). Nombres e ids pasan por `esc()`. Los `data-mes` solo llevan valores calculados.
- **Frases armadas:** `${t('pa_paid')} ${money(paid)}` de la hoja nueva tiene la misma forma que «Pagos de este mes» en la v7.113. No es nueva.
- **Datos privados:** el diff no trae `.xlsx`, apellidos, correos ni teléfonos. El spec ya usaba enlaces de claude.ai y `cmsg_` en la v7.113 (23 y 5).
- **Archivos:** fuera de `pruebas/` solo cambian `app/index.html`, `app/sw.js`, el spec y `CLAUDE.md` (4 líneas de pruebas). Ninguna rama `proto/v7114-*` tiene trabajo sin unir.
- **Pruebas que pueden fallar (muestra):** `a_tu_ahorro.py`, `agui_paso.py` y `sf_semana.py` fallan con la v7.113 y pasan con la integración.
- **`mathcheck.py`, bloque K-2 a:** `k2a_ref` sale del texto del spec y no copia `dropOnb`. Tiene pisos de cobertura (`k2a_inv>150`, `k2a_inv_cola>30`…), así que no pasa en vacío.

## Hallazgos, del más grave al menos grave

### 1. Alta · bloquea · `v7101test.py` sale roja con la v7.114 y estaba fuera de la corrida final
- `SOLO=rayas,deuda-hist,deuda-datos,total-igual python v7101test.py` sale con código 0 con la v7.113 y con código 1 con la integración. Fallan `deuda-hist`, `deuda-datos`, `rayas` y `total-igual`.
- Tres casos son la prueba vieja sin poner al día con 6bp:
  - `deuda-datos`: la hoja trae la fila nueva «Color».
  - `deuda-hist`: la barra usa el color de la deuda.
  - `total-igual`: el anillo usa `--ring-2` donde antes iba `--ring-1`.
- `rayas` mide algo que se ve. En la hoja de una deuda, «Azul ›» termina 21 px antes que los demás valores: a 390 px, 368 contra 347; a 320 px, 298 contra 277. Lo causa `.dc-row .chev{margin-right:21px}`, que se puso para calzar con v763 p08.

### 2. Alta · bloquea · la corrida final no trae todas las pruebas
- Faltan 15 `*test.py`: k063test, v7100test, v7101test, v7102test, v7103test, v7105test, v7106test, v7108test, v7109test, v7111test, v7703test, v7704test, v772test, v781test y v799test.
- También faltan las subcarpetas sin agregador: v7112, v7831, v796, v797, v798, v789, v790, v784, v787, v7811, v786, v788 y v792.

### 3. Alta · bloquea · la corrida final no había terminado (06:58Z)

### 4. Media · el spec debe decirlo antes de subir · J1 sale con la opción V
- Spec 6bq.5c dice que J1 espera la elección de Wilmer entre K y V, y que el código de hoy hace V.

### 5. Media · se dice al entregar · K-2 a cambió tres veces después del «A» de Wilmer
- Hubo spec después del código: 5cb675c4 entró 25 s antes que 993ce6a6, y 201fba2e llegó 51 min después de 5027bde7.
- «La plata extra no» no tiene una prueba que pueda fallar. En `cazamodelo.py`, `este_mes` suma también los pagos extra.
- «Terminás» puede moverse al actualizar para quien ya le pagó a «Faltan de anotar».

### 6. Media-Baja · después · «¿Ya pagaste?» vuelve con «Anotar» si al anotar el pago le pusiste una fecha anterior
- `ypState` mira `p.date>=Sd`. Caso: un pago guardado con fecha 15 oct y mes 2026-11 hace que la tarjeta vuelva el 31 oct. `ref_p006.py` l. 176 tiene el mismo supuesto.

### 7. Baja · nombre de modelo
- 5d396f62 no trae la línea de cierre de T.txt.
- Dicen «Fable» los mensajes de a0dafdce, 655a75e9, 1c700449 y f89965da, los comentarios «Fable 1.1–1.3» del código y el spec 6bp.4 punto 9.

### 8. Baja · decisiones de App que hay que contarle a Wilmer al entregar
- 6bo.7 regla 10 a–f y h.
- 6bp.4: tonos de los 6 colores viejos, «en {deuda}» y los puntos 9 y 10.
- 6bs.3 punto 5, 6bs.4, 6bs.8 y 6bs.9.
- 6bq.3, 6bq.4 y 6bq.5d.
- B2 y B3 quedaron para después.

### 9. Baja · textos viejos que contradicen lo vigente
- `app/index.html` l. 1243 y 1375 («esperan el sí»), y l. 1881 y 1887 («0 a 5»).
- Spec 6bo, bloque «Estado (11 nov)».
- `save_fail` en varias pruebas.
- `netlify.toml` l. 6 (noindex).

### 10. Baja · `CLAUDE.md` no trae las pruebas nuevas de la v7.114

### 11. Baja, dudoso · el error del «Día de pago» de la bienvenida usa `wz_err_due` («El día que toca pagar…»)

### 12. Baja · queda código muerto del carrusel (`debtsBlock`, `dmode`, `tourDL`, `hoyFirst`)

## Lo que no pude revisar
- No comprobado en iPhone, Safari ni el visor de claude.ai.
- No leí los mensajes de Wilmer, solo las citas del spec.
- No rehice la matemática de 6bo.7, 6bs ni K-2 a.
- Leí las pruebas nuevas por muestra.
- No probé volver a la v7.113 con datos de la v7.114.
- Las pruebas nuevas las escribió el mismo modelo que hizo esta revisión, así que es menos independiente.
