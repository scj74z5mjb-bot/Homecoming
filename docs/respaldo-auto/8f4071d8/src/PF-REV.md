# Revisión independiente de las opciones del PRO (12 oct, noche; `revisor-entrega`)

Lo subió el chat viejo de diseño después del pase. Commits revisados: 732f6d5 y e2fdda3. Copias del revisor en el scratchpad del contenedor viejo (`rev-pro/work/`, no persisten).

**Veredicto: arreglar antes (solo pies y textos de las tarjetas; matemática y capturas están bien).**

## Lo que comprobó (rehecho)
- **Base:** v7.57 sin WEBP `fab0cd3a` → O cerrada `cbee521a` → P `1179a92a` → `index.html.patch` da `8fb70f06` (igual a `maq-PF`). `ed_pf.py` regenera `8fb70f06`. Las 37 capturas regeneradas salen iguales.
- **PF6:** `estInterest` y `payInt` idénticas a `origin/proto/v760`; `payIntText` también (con un comentario al final). `pf6-mate` 36 de 36 iguales a la v7.60; con `/1200` → `/1100` fallan 59; con `tch=y6` → `tch=false` también falla. Las 10 h de la captura salen igual en la v7.60.
- **Medidas con su sabotaje visto fallar:** `pf-montos` 132/132 (297 distintas con sabotaje); `pf-func` 29/29; `pf-igual` 520/520 y 44/44; `pf-humo` 2,700 estados limpios; `pf-alto` 3,767 / 2,916 / 2,725 / 1,909 (igual a NOTAS); `pf-desbordes` 396/396 (su `--romper` no se esperó).
- **Cuentas a mano:** quincena 305,000 + 215,000 = 520,000 de deudas, sA 719,354, sB 689,354; pegar ₡6,450 en Comida: «Esta semana» ₡18,450 y lo básico ₡41,450; pasarlo a Gustitos: «por semana» ₡5,000; un comercio nuevo de ₡1,500: ₡4,000; barra 12,000; cuadre 150,000 − 78,000 = 72,000 y 55,000 con detalle. `esc()` con `<b>` en el comercio, bien.
- **Reglas:** 0 `(?<`; sin cambios en `app/`, `pruebas/` ni spec; sin `.xlsx`, apellidos ni nombres de modelos; paridad ES/EN y voseo bien; ninguna `pf_` dice «every two weeks».

## Hallazgos (del más grave al menos)
1. **PF4, «Contra hoy» engaña.** A («solo sale el consejo») muestra −851 px (−23 %), pero el consejo solo son 197 px (3,767 → 3,570). Los otros 654 px vienen de cambiar «Gasto de hoy» (635 px) y la tabla de quincena (407 px) por PF2·1 y PF3·A. Poner la columna «P sin consejo 3,570» o decir de dónde sale cada ahorro. «Sale solo «¿Sabías que…?»» se lee como «aparece»: mejor «Se quita».
2. **PF2c, ruta 1 dice «¿Entra en la beta? Sí, hoy» y «funciona hoy» sin comprobarlo.** El research (§4a) avisa que no hay SMS reales de bancos ticos [NV] y que si el texto no se entiende la app pide el monto. El aviso de la maqueta lo inventó el constructor con el formato que su lector entiende (esa prueba no puede fallar); un texto sin monto se ignora en silencio (`pfTake('Hola sin monto')`); copiar una notificación push en iPhone no está comprobado.
3. **PF2b·2, la captura es el peor caso:** barra al 100 % y «Te quedan unos ₡0 de ₡12,000» junto a «unos ₡7,000» (por usar un lunes). Con las tres 2b en lunes, «Esta semana anotaste ₡12,000» deja fuera 2 de los 3 gastos; la regla «lunes a hoy» solo está en NOTAS. Ponerlo en el pie o usar un miércoles.
4. **«Anotá lo que gastás»** (rótulo de la fila y primera línea de la hoja del PRO, `pp_off_1`) es el hábito diario que Wilmer dijo que nadie va a tener, mientras PF2 cambia a «Pegar lo del banco». Avisarle.
5. **Atribución estirada:** «dijiste que Tu plata «vamos bien»» para recomendar B. Su frase: «no sé si hay que rediseñar tu plata la verdad. vamos bien pero esto de hoy me perdió un poco». Quitarlo o ponerlo como pregunta (patrón del 7 oct, ESTADO §7b).
6. **Base y receta:** NOTAS §0 dice que `maquetas/O/index.html.patch` da `cbee521a`; hoy da `ffa287ee` (la O con la hoja A); `cbee521a` sale de `3b6f36d`. PF no trae la hoja A, y la bienvenida en inglés de la maqueta PF conserva «Paid every two weeks» (`px_ob_h3note`; no sale en capturas, sí si una tarjeta enlaza la maqueta). `build.py` y `probar.py` tienen la ruta del scratchpad escrita a mano.
7. **Menores:** PF6 sale de la v7.57 («₡100000» sin comas, hoja distinta a la v7.60; «Este pago no alcanza…» dentro de un `details` cerrado, duda 11); PF3·C con la barra de la primera quincena llena aunque «queda −₡19,354»; «Te quedan unos ₡0»; los códigos «W50» y «T6» no le dicen nada a Wilmer en una tarjeta.

## No comprobado en
iPhone, Safari de iOS, visor de claude.ai (todo Chromium a 390); el formato real de las tarjetas del kanban; el validador de `dataviz`; `probar.py` y la página; el `--romper` de `pf-desbordes`; qué modelo construyó y si la matemática nueva de barra y cuadre pasó por el grande; pegar un aviso real.
