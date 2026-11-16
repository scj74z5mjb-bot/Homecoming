# Inventario del arte · 7.114 y maqueta final

Tanda 2, carpeta `tanda2/arte/`. Inicio 22:17:34Z (12 nov). Todo lo de esta tabla sale de correr la app: `inventario.js` (datos en `datos/inventario.json`), `medir.js` (las hojas, `datos/medir.json`) y la lectura de `idx-nowebp.html` (dónde llama `art()`). 440 × 956, de día (de noche se corrió igual: mismos lugares, la imagen de noche).
«Renglones» = renglones `dibujo:` de `textos-lib.js` en la zona del lugar. «Final» = la configuración de `piezas-sueltas.js`.

## Se ve hoy en la 7.114 (21 lugares)

| # | Pantalla u hoja | Nombre que ve la persona | Clave | Cómo se llega (toques) | Tamaño a 440 (px) | 7.114 | Final hoy |
|---|---|---|---|---|---|---|---|
| 1 | Bienvenida | la casa tica (escena) | `houseBase` + piezas (`house_bush/agave/chair`, cielo) | abrir la app la primera vez | escena de 643 × 480 (se sale de la pantalla a propósito); 16 piezas de día, 19 de noche | sí (16 renglones) | sí (16) |
| 2 | Pregunta de horas | «¿Cuántas horas…?» | `hourglass` | Empezar › Saltar › 3 preguntas › Siguiente | 132 × 99 | sí | sí |
| 3 | Revelación | tus horas de deuda | `door` | … › elegir horas › «Ver mis horas» | 260 × 195 | sí | sí |
| 4 | Deudas sin plan | tarjeta «Armá tu plan» | `cards` | estado vacío › pestaña Deudas (no está en Hoy: es `#wizBanner` de Deudas) | 96 × 72 | sí | **no** (ver nota 1) |
| 5 | Armá tu plan, primer paso | «Armá tu plan» | `cards` | Deudas › «Revisar mi plan paso a paso» | 340 × 255 | sí | sí |
| 6 | Hoy después de pagar | consejo «Un consejo, ya que hay espacio» (taza) | `mug` | Hoy › «Ya pagué» › «Anotar el pago» | 96 × 72 | sí | **no** (nota 1) |
| 7 | Aviso «Logro nuevo» | el tarrito chico | `jarL1` + `jarLid` | sale solo al ganar un logro | 26 × 37 (tapa 26 × 9) | sí (2 renglones) | sí |
| 8 | Tu álbum | los stickers ganados | `stk_<id>` | Progreso › «Tus logros ›» | 104–112 × 80–90 (8 con el ejemplo «base») | sí (8) | sí (8) |
| 9 | Un sticker de cerca | el sticker grande | imagen de `app/stk/` | álbum › tocar un sticker | 320 × 320 | sí | sí |
| 10 | Ajustes | la llave | `key` | el engranaje de arriba | 96 × 72 | sí | sí |
| 11 | hoja | «Anotar un pago extra» | `wings` | Hoy › «Anotar un pago extra ›» | 96 × 72 | sí | no |
| 12 | hoja | «Por día» | `wallet_mini` | Tu plata › «Por día ›» | 96 × 72 | sí | no |
| 13 | hoja | «Qué podés mover» | `coins_move` | Tu plata › «Qué podés mover ›» (sale solo cuando no alcanza; ejemplo «tight») | 96 × 72 | sí | no |
| 14 | hoja | «¿Querés ahorrar? Acá te ayudo» | `piggy` | Progreso › «¿Querés ahorrar? Acá te ayudo ›» | 96 × 72 | sí | no |
| 15 | hoja | «Siguiente paso: tres meses» (`shSavNext`) | `piggy` | Progreso › «Siguiente paso ›» | 96 × 72 | sí | no |
| 16 | hoja | «Cuánto del camino llevás» | `lamp` | Progreso › «Cuánto del camino llevás ›» | 96 × 72 | sí | no |
| 17 | hoja | «¿Cuál me conviene?» | `calc` | Deudas › «¿Cuál me conviene? ›» (sale cuando los dos órdenes dan distinto; ejemplo «tight») | 96 × 72 | sí | no |
| 18 | hoja | «Lo básico» | `wallet_mini` | Tu plata › «Lo básico ›» | 96 × 72 | sí | no |
| 19 | hoja | un gasto del año («Marchamo») | `receipt` | Tu plata › «Ver los 3 gastos del año ›» › Marchamo | 96 × 72 | sí | sí (aprobado, fila 12) |
| 20 | hoja | «¿De cuál {mes} es este pago?» | `receipt` | … › Marchamo › Cambiar › Mes: Octubre › Guardar › «Ya lo pagué» | 96 × 72 | sí | sí |
| 21 | hoja | «Ya anotaste el de {mes} {año}… ¿Es otro pago?» | `receipt` | dato: Marchamo con un pago del 10 dic 2025 (puesto en `S`, no por toques) › … › Marchamo › «Ya lo pagué» | 96 × 72 | sí | sí |

Hojas que suben desde abajo con dibujo: **11**, no 12. La lista del pedido suma 11 (el gasto del año cuenta 3). No hallé una doce: busqué todas las llamadas a `art()` dentro de `openSheet` y abrí las 36 acciones que abren algo en las 4 pestañas con el ejemplo «base» (`explorar2.js`).

## En el código, pero la 7.114 no lo pinta (0 renglones, comprobado corriendo salvo donde se dice)

| Dónde | Clave | Por qué no se ve |
|---|---|---|
| «Pagos de este mes» | `calendar` | pantalla completa: `#sheet.full .card-art{display:none}` (spec 6af) |
| «Pagos hasta el {fecha}» (`shYp`) | `calendar` | igual. **No la abrí** (no hallé el toque); leído en el código |
| «Tus cuotas» (ejemplo «cuotas») | `cards` | igual (captura `datos/inv-full-cuotas-app-dia.png`) |
| «Lo que debés, deuda por deuda» | `tendedero` | igual. Ojo: el anillo es un `<svg>` de 394 × 348 y `textos-lib.js` lo cuenta como «dibujo: svg»; es la gráfica, no arte |
| «Entradas y salidas» | `piggy` | igual |
| Una deuda y su historial | `envelope` | igual |
| «¿Y si…?» | `umbrella` | igual |
| Ajustes como hoja (`shSettings`) | `key` | igual. **No la abrí**: el engranaje abre la pantalla de Ajustes (fila 10), que sí muestra la llave |
| Franja de Hoy, de Deudas y de Tu plata | `sunrise`, `deudas`, `wallet` | CSS de la 7.114 (K082 M5, spec 6bq.5b) |
| Tarjeta de gastos del año (Tu plata) y del ahorro (Progreso) | `receipt`, `piggy` | igual |
| Tarrito grande de Progreso | `coinjar` | quitado del marcado en la v7.111 (spec 6cb Y); solo queda el chico del aviso de logro |
| Recorrido | — | `tourArt` se vacía en cada paso: no lleva dibujo |

Sin dibujo, comprobado: las 4 pestañas con el ejemplo «base», Hoy en estado vacío, las 3 preguntas y la de tu nombre, el recorrido, «Ya pagué», «Cuánto pago al mes» y las demás hojas que abren esas 36 acciones.

## Notas

1. **La maqueta final esconde dos dibujos que Wil dejó** (11 nov 06:38:26Z, «dejalos me parece»): la tarjeta «Armá tu plan» y la taza. Lo hace `corredor.css` línea 88, `#view .cr-hoja .card-art{display:none}`, que esconde todo `.card-art` dentro de las pestañas. No toqué `corredor.css`. Para comparar escribí `arte-se-queda.css` (los vuelve a mostrar como la 7.114) y saqué capturas `final-con-dibujo`. Decide el hilo de diseño si eso entra.
2. La tarjeta «Armá tu plan» vive en **Deudas**, no en Hoy (`vDebts`, `#wizBanner`). Hoy sin plan no tiene dibujo.
3. El tarrito ya no está en Progreso (v7.111). «Tarrito» y «aviso de logro» son el mismo lugar.

## Cuántos dibujos ve una persona

Recorrido normal del primer día (lo definí yo; es un supuesto): bienvenida › nombre › 3 preguntas › horas › revelación › Hoy › Deudas (sin plan) › Armá tu plan › … › Hoy › «Ya pagué» › Hoy (consejo y aviso de logro) › Progreso › «Tus logros» › un sticker.

| | 7.114 | Final hoy | Con la regla propuesta |
|---|---|---|---|
| Lugares con dibujo en ese recorrido | **9** (escena, reloj, puerta, tarjeta «Armá tu plan», primer paso, taza, aviso, álbum, sticker) | **7** (sin tarjeta ni taza, nota 1) | **9** (ninguno es una hoja que sube con un número o un campo) |
| Imágenes en ese recorrido (escena = 1; álbum = 8 stickers del ejemplo) | 16 | 14 | 16 |
| Si además abre una vez cada una de las 11 hojas | 9 + 11 = **20** lugares | 7 + 3 = **10** | 9 + 0 = **9**; o 9 + 3 = **12** si el recibo del gasto del año se queda como se aprobó (fila 12) |

Lo que la regla no resuelve sola (no lo decido):
- **Choca con lo aprobado**: la hoja de un gasto del año es una hoja que sube y tiene un número (el monto 28/700), y Wil aprobó el recibo al lado del título (21:54:41Z). Con la regla al pie de la letra, sale.
- **Reloj de arena** (pregunta con botones para elegir horas) y **puerta** (la pantalla que revela un número): son bienvenida, pero son pantallas de elegir o de leer un número.
- **Ajustes (llave)**: pantalla de filas; la regla no la nombra.
- **Primer paso de Armá tu plan** (340 × 255): no es hoja que sube; no tiene campo.
