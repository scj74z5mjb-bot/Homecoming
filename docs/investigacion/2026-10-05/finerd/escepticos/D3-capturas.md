# Escéptico · D3, sección «Con capturas (7 oct 2026)»

Fecha: 7 oct 2026 (UTC, según el encargo). Reviso la sección «Con capturas» de `D3-europa-internacional.md` y lo que tocó en el resto del informe (sin commit todavía). No cambié el original.
Marcas: [V] fuente primaria leída por mí hoy · [V cap] captura de la tienda vista por mí hoy · [R] solo resumen del buscador · [I] inferencia mía · [I medición] medición mía en píxeles · [NV] no verificado.

## En corto

1. **Lo grande aguanta.** Las 51 capturas existen y son las que dice (27 de la App Store, 24 de Play, 3 por app). Bajé otra vez las 14 URL de los 13 recortes: todas responden 200 y el contenido calza. Conteos de palabras y cifras, tonos citados, claro u oscuro, barras de abajo, ilustración y los «$4,0000» de YNAB: todo se ve como lo dice. [V cap]
2. **Monzo sí usa «número grande con rótulo chico».** Medí el alto de los dígitos a resolución completa. El saldo de Monzo mide 2,4 veces la letra de la lista (1,6 veces los montos) y lleva «Balance» chico debajo. N26, que el informe pone en «sí», da 1,7. Copilot, también en «sí», da 1,5, y su título «Copilot» es más grande que la cifra. El corte «sí / no» no es parejo. [V cap · I medición]
3. **La lista con logo, subtítulo gris y monto a la derecha no está en las nueve.** Copilot no la muestra en ninguna de sus 6 primeras capturas: usa nombre, etiqueta de categoría con emoji y monto. Fintonic, a medias en las 6 vistas: logo del banco y monto, sin subtítulo. [V cap]
4. **«Monzo y Monarch pasan justo con 4,6:1» vale solo para el gris sobre blanco.** En Monzo, los montos verdes sobre blanco miden 2,2:1 y «Balance» sobre rojo 2,8:1. En Monarch, el gris sobre crema baja a 4,2:1. También se quedaron fuera: Emma celeste 2,1:1 y verde azulado 2,3:1, Copilot pestañas sin elegir 2,3:1, Revolut «House deposit» sobre la foto 3,1:1. [I medición]
5. **Emma en Play: lo de «dólares» y «Budgeting» sale de pedir la ficha en inglés genérico (`hl=en`).** Con inglés británico (`hl=en_GB`, Reino Unido) sale en libras, con la barra Feed, Save, Invest, Credit. Esa barra tampoco tiene «Budgeting» y refuerza la queja de la reseña. [V cap]
6. **finerd: el set cambia con el idioma de la ficha, no con el país.** La App Store de Costa Rica en inglés muestra el mismo set que Australia y Reino Unido, el que vio Wilmer. En español muestra otro, con marcas mexicanas (BBVA, Soriana, OXXO Gas, Rappi, DiDi). El informe no lo vio. [V cap]
7. **Tabla final:** son 14 celdas y no se borró nada. Tres notas no tienen prueba suficiente: Revolut Accesibilidad 5 (hay texto chico sobre la foto a 3,1:1), Copilot Jerarquía 4 (no calza con Monzo 3) y finerd «2–3», que es un rango y no una nota.
8. **Lo de antes sigue ahí, pero confunde.** La primera viñeta de «Lo esencial» sigue abriendo con «**No pude ver las capturas de las tiendas.**» y «Lo que no sé» con «no vi una sola captura de ellas». Hay una nota del 7 oct debajo, pero quien lee rápido entiende lo contrario. Falta marcarlas como del 5–6 oct.
9. Imágenes: las 13 miden ≤420 px de ancho, pesan 25–48 KB, son JPG de calidad 80 y tienen URL de origen. [V]

## Tabla: afirmación por afirmación

| # | Afirmación del informe | Veredicto | Evidencia |
|---|---|---|---|
| 1 | 51 capturas: 27 de la App Store (3 por app, 9 apps) y 24 de Play (8 apps; Copilot no está) | confirmada | Saqué las listas otra vez del JSON `serialized-server-data` → `shelfMapping.product_media_phone_` de cada ficha y de las imágenes `alt="Screenshot image"` de Play. El orden calza: Revolut `Screen_2` = captura 2; YNAB `USD_2` y `USD_3`; Emma `s1`, `s2`, `s3`; Fintonic `2A`, `3A`. [V] |
| 2 | Las URL de los 13 recortes son las de origen | confirmada | Las 14 URL dan 200 hoy (`image/jpeg`, o PNG la de N26) y el contenido es el del recorte. [V cap] |
| 3 | «Número grande con rótulo chico» sí en Revolut, N26, YNAB («Edit Plan»), Copilot y FinScore de Fintonic; **no en Monzo**, Emma ni Monarch | **refutada en parte** | Alto de dígito de la cifra ÷ alto de la letra de la lista, a 1242–1290 px: Revolut 2,4; **Monzo 2,4 (1,6 contra los montos)**; Fintonic 2,5; finerd EE. UU. 2,0; N26 1,7; **Copilot 1,5** (el título mide 65 px y la cifra 37); Monarch 1,3; Emma ~1. Monzo queda con N26, no con Monarch. Emma no lo usa en la App Store, pero en Play (`hl=en_GB`) muestra «615» grande con «Good» chico: es un puntaje, como el de Fintonic. [V cap · I medición] |
| 4 | Lista con logo o ícono, subtítulo gris y monto a la derecha «en las nueve» | **refutada en parte** | Copilot, capturas 1–6: «Terre Pasta · RESTAURANTS · $37.55», sin logo ni subtítulo; la lista de presupuestos va con emoji y monto. Fintonic, capturas 1–3 y Play 1–3: «ING · 10.344,02 €», sin subtítulo (en Notificaciones el monto va abajo, no a la derecha). Sí aparece completa en su captura 5 («Otras compras · 2 movimientos · 19,50€»), que el informe no vio. Las otras siete: sí. [V cap] |
| 5 | Oscuras solo Revolut, Copilot y finerd; claras Monzo, N26, Emma, Fintonic y Monarch; YNAB mezcla | confirmada | Revolut: las 6 en negro. Copilot: las 3 en azul marino. finerd (EE. UU. y Play): las 6 oscuras. Monzo: app clara; oscura solo la tarjeta «Business». N26, Fintonic y Monarch: claras. YNAB: Home claro, «Edit Plan» oscuro, plan claro. Que se vea claro no prueba que no haya oscuro: el informe lo dice. [V cap] |
| 6 | Emma 2,2–2,4:1; Copilot «View all» 3,1:1; finerd EE. UU. 1,8:1; Monzo verde sobre verde 1,5:1 | confirmada | Mis números con el mismo método: Emma rosado 2,39, pestañas 2,13–2,16; Copilot «View all» 3,11, «out of…» 4,76; finerd subtítulos 1,81–1,91; Monzo «+1,992.03» 1,47. [I medición] |
| 7 | «Monzo y Monarch pasan justo, con 4,6:1» | **refutada en parte** | Solo el gris sobre blanco: Monzo 4,60–4,78 y Monarch 4,60. Pero Monzo: montos verdes sobre blanco («+12.00», «+8.40») 2,20; «Balance» sobre rojo 2,78; saldo blanco sobre rojo 3,58 (pasa solo como letra grande). Monarch: gris sobre crema («CASH», «1 month») 4,22; verde «+$32,483.59» 4,33. [I medición] |
| 8 | Fintonic: «548» verde #0DC057 a 2,42:1 y fecha gris a 3,9:1 dentro de la app; 2 de 3 capturas de iPhone venden financiación | confirmada, con matiz | Medí #0DC057 a 2,42 y «Actualizado 05/09/25» a 3,87. Las capturas 1 y 3 dicen «Consigue las mejores opciones de financiación». Matiz: es la captura de la app dentro de un afiche de venta. La tabla final dice «dentro de la app» a secas. Además, el azul de «+ Información» mide 3,90 (falla en letra chica). [V cap · I medición] |
| 9 | Emma: barra de la App Store UK Feed, Save, Pay, Invest, Credit; «calza con la reseña» | confirmada | Se lee en la captura 2. Lo de la reseña es [I] y está marcado. [V cap] |
| 10 | Emma en Play «pedida como Reino Unido» sale en dólares; «En Play la barra es otra y sí trae Budgeting» | **refutada en parte** | Se repite con `hl=en&gl=gb`: dólares y la barra Feed, Networth, Budgeting, Recurring, Groups. Con `hl=en_GB&gl=gb`: libras («Get £30»), la barra **Feed, Save, Invest, Credit** y una pantalla de puntaje de crédito. Revolut y Monzo dan el mismo set con los dos idiomas. Lo decide el idioma, no el país. [V cap] |
| 11 | N26: botones y pestañas solo con ícono | confirmada | También en el inicio de la captura 1 del iPhone (ver fila 17). [V cap] |
| 12 | YNAB es la única con dibujo propio (billetes que vuelan); ninguna cuenta una historia | confirmada | Billetes verdes y trazos en las 6. Monzo tiene chispitas dibujadas y Copilot píldoras flotando, pero no son ilustración. Monarch no tiene dibujo: el sello de laurel del WSJ es un sello. «Ninguna cuenta una historia» es [I] razonable. [V cap] |
| 13 | finerd: el set de la App Store de EE. UU. trae «$4,620» grande y gris 1,8:1; el de Wilmer, rótulo y cifra iguales y gris 5,2–5,5:1; Play en ucraniano con «Від розробників Saldo Finance» | confirmada | «$4,620» mide 84 px, contra 48 de «$1,340». En Play, pantallas en ucraniano (₴) con ese sello. El set de Wilmer es el de las fichas de Australia y Reino Unido (mismas 8 imágenes, «The most automated money tracker», Coles, CommBank). [V cap] |
| 14 | (Implícito) los sets cambian «según la tienda» | **incompleta** | App Store de Costa Rica (`/cr/`): en español sale un set propio («El control de gastos más automático», BBVA, Soriana, OXXO Gas, «Critica mis gastos sin filtro»); con `?l=en-GB` sale el set de Australia y Reino Unido, el de Wilmer. Cambia con el idioma de la ficha [V cap]. Que el iPhone de Wilmer esté en inglés es [I]. |
| 15 | Conteos: Revolut 25/7, Monzo 37/15, N26 12/3, Emma 26/11, Fintonic 16/10, YNAB 26/6, Copilot 27/5, Monarch 25/18, finerd 10/16 | confirmada | Conté yo: Revolut 25/7, Monzo 37/15, N26 12/3, Emma 25–26/11, Fintonic 16/10, YNAB ~26/6 (teléfono inclinado), Copilot 27/5, Monarch 25/18, finerd 10/16. La regla de puntaje y las sumas de la nota en cursiva cuadran. [V cap] |
| 16 | Tonos citados (Revolut, Monzo, N26, Emma, Fintonic, YNAB, Copilot, Monarch, finerd) | confirmada | Cada frase sale en la captura indicada. «Change the way you money» es solo de la App Store; en Play la 1 dice «Banking & Beyond». [V cap] |
| 17 | N26: «en las de iPhone el teléfono sale chico o torcido»; por eso contó la captura 3 de Play (cuenta de ahorro) | **refutada a resolución completa** | La captura 1 del iPhone a 1290 px se lee. Es el inicio: «DEIN KONTOSTAND» chico sobre «8.873,26 €» grande, lista «Finanzen» (Hauptkonto, Aktien und ETFs, Tagesgeldkonto), 2 botones y 5 pestañas solo con ícono. Son 8 palabras y 5 cifras: Texto daría 5 igual. Las conclusiones se mantienen y ya no hace falta el «ojo: es la cuenta de ahorro». [V cap] |
| 18 | Revolut, N26 y YNAB medidos en copias de 600–720 px que «dan de menos», por eso con «≥» | confirmada; faltó lo completo | La App Store sirve las tres a 1242–1290 px (`{w}x{h}bb.png`) y Play a 1284 px (`=w1440-h3200`). A tamaño completo: Revolut grises 5,89–7,19 (≥5,4 aguanta), N26 texto oscuro 12,9–16,3 (≥11,9 aguanta), YNAB grises 8,86–9,00 (≥6,9 aguanta). [I medición] |
| 19 | Fintonic: barra de abajo «No hay: menú de tres rayas arriba» | **no se puede afirmar** | En las 6 primeras capturas de la App Store y en las 3 de Play el teléfono se corta antes del borde de abajo. Se ve el menú de tres rayas; que no haya barra no se ve. Lo justo es «No se ve». [V cap] |
| 20 | YNAB: una captura de Play dice «$4,0000» | confirmada | Captura 2 de Play, «Edit Plan». [V cap] |
| 21 | Copilot sigue sin ficha en Play | confirmada | Búsqueda en Play «copilot money budget» (`hl=en&gl=us`): no sale. Sale `de.finanzfluss.copilot`, que es otra app alemana. [V] |
| 22 | Tabla final: 14 celdas «?» puntuadas como «antes → ahora [V cap]» | confirmada en forma; tres sin prueba suficiente | Son 14: Revolut 3, Monzo 1, N26 2, Emma 1, Copilot 5, Monarch 1, finerd 1. Sin prueba suficiente: **Revolut Accesibilidad 5** (en la captura hay «House deposit» blanco sobre la foto a 3,1:1 y letra legal diminuta; con eso no da la nota máxima); **Copilot Jerarquía 4** (su cifra es relativamente más chica que la de Monzo, que se queda en 3); **finerd «2–3»** (es un rango). Las demás tienen prueba. [V cap · I] |
| 23 | Lo visto va con [V cap] y no se confunde venta con app | confirmada en general | El aviso «Son capturas de venta» está, y casi todo dice «captura de la app». Se escapa «dentro de la app» en la fila de Fintonic de la tabla final y en «Qué cambia» 1. [V] |
| 24 | «Lo que no sé» ya no dice que no hay capturas | **refutada en parte** | Las notas del 7 oct están, pero la viñeta sigue abriendo con «no vi una sola captura de ellas». En «Lo esencial» pasa lo mismo con la primera viñeta. «Cómo llegué aquí» también conserva «hace falta ver capturas reales… con un host que sí deje pasar las imágenes» sin marca. [V] |
| 25 | No se borró nada de antes | confirmada | `git diff`: 19 líneas quitadas. Las 19 siguen enteras dentro de las nuevas (las filas de la tabla final, celda por celda: el valor viejo queda antes de la «→»). [V] |
| 26 | Imágenes ≤400 KB, ≤420 px, JPG 80, con URL | confirmada | 13 de 13: 376–420 px de ancho, 25–48 KB, calidad 80 (estimada por la tabla de cuantización). Ojo: las 13 ya están en git desde el commit `7b93ad2`, pero sus URL solo viven en este D3 sin commit. [V] |

### Mis mediciones (para quien quiera repetirlas)

Mismo método que el informe: texto = mediana del 5 % de píxeles más alejados del fondo; fondo = mediana del recuadro. Lo repetí con código mío y recuadros elegidos por mí, sobre las imágenes completas de la tienda. Es una repetición, no un método distinto [I medición]. Alto = filas del recuadro donde el glifo pasa la mitad del contraste. En los teléfonos inclinados (Emma, finerd, YNAB) el alto sale inflado.

| App (imagen) | Texto | Contraste | Alto (px) |
|---|---|---|---|
| Monzo (App Store 1, 1284 px) | «£1,234.56» blanco sobre rojo · «Balance» · «+8.40» sobre blanco · «+1,992.03» sobre verde pálido · subtítulos grises · «26.00» · «Uber» | 3,58 · 2,78 · 2,20 · 1,47 · 4,60–4,78 · 18,2 · 18,2 | 59 · 18 · 35 · 43 · 18–23 · 36 · 25 |
| N26 (Play 3, 1284 px) | «8.873,26 €» · «DEIN KONTOSTAND» · «Verdiente Zinsen» · grises | 13,4 · 6,7 · 16,3 · 4,9–7,4 | 62 · 24 · 36 · 30–35 |
| Revolut (App Store 2, 1242 px) | «£5,120» sobre la foto · «House deposit» sobre la foto · «Est. daily interest» · grises | 3,71 · 3,12 · 9,90 · 5,89–7,19 | 90 · 33 · 38 · 26–31 |
| Copilot (App Store 1, 1284 px) | «$477 left» · título «Copilot» · «Terre Pasta» · «out of $4,120 budgeted» · «View all», «Categories» · pestaña «Investments» | 14,3 · 19,5 · 15,0 · 4,76 · 3,11 · 2,26 | 37 · 65 · 24 · 26 · 27–28 · 25 |
| Monarch (App Store 1, 1242 px) | «$748,606» · «Melanie's Checking» · gris sobre blanco · gris sobre crema · verde del cambio | 15,0 · 16,3 · 4,60 · 4,22 · 4,33 | 36 · 28 · 20 · 16–19 · 24 |
| Fintonic (App Store 2, 1284 px) | «548» · «/900» y «Actualizado» · «últimos 30 días» · «+ Información» · «ING» | 2,42 · 3,87 · 6,93 · 3,90 · 11,2 | 75 · 26–32 · 21 · 28 · 30 |
| Emma (App Store 2, 1242 px) | celeste · rosado · verde azulado · morado · pestañas · «16 Nov 10:16 am» | 2,14 · 2,39 · 2,25 · 6,01 · 2,13–2,16 · 4,36 | 36–38 · — · — · — · 22 · — |
| finerd EE. UU. (App Store 1 y 2, 1284 px) | «$4,620» · «$1,340» · subtítulos · «29%» · fecha | 12,1 · 10,9 · 1,81–1,91 · 1,77 · 3,69 | 84 · 48 · — · — · — |
| YNAB (App Store 3, 1290 px) | «Funded», «Fully Spent» · «$0.00» gris sobre beige | 8,86–9,00 · 4,78 | — |

## Lo que faltó

- **Medir el tamaño en vez de juzgarlo a ojo.** «Mediano» y «grande» salieron de mirar. Con el alto de dígito, Monzo pasa de «no» a «sí» y Copilot queda a medias.
- **Usar las imágenes completas.** Estaban disponibles para las nueve (App Store a 1242–1290 px y Play a 1284 px). Con ellas se lee el inicio de N26 en el iPhone y se quitan los «≥».
- **Revisar el idioma de la ficha (`hl`, `?l=`)** antes de decir «la tienda muestra otro set». Explica Emma en Play y los sets de finerd.
- **El set de finerd en la App Store de Costa Rica en español** (marcas mexicanas). Es el que vería un tico con el iPhone en español, el público de Homecoming. Eso pesa más que el de EE. UU.
- **Fallas de contraste a la vista que no se anotaron:** Monzo verde sobre blanco 2,2:1 y «Balance» 2,8:1; Emma celeste 2,1:1 y verde azulado 2,3:1; Copilot pestañas sin elegir 2,3:1; Monarch gris sobre crema 4,2:1; Revolut texto sobre la foto 3,1:1; Fintonic enlace azul 3,9:1.
- **N26, «Verdiente Zinsen» (intereses ganados) con «–50,96 €»** en una píldora verde: el signo no calza con la palabra. Parece un error de la venta, como el «$4,0000» de YNAB. [V cap · I]
- **Emma también muestra un puntaje grande** («615», «Good») en su set de Play del Reino Unido, igual que el FinScore de Fintonic.
- No volví a probar los otros hosts bloqueados (el informe tampoco). Los dos de imágenes respondieron 200 hoy; no hubo nada que rodear.

## Correcciones concretas

Cada texto de la izquierda aparece **una sola vez** en `D3-europa-internacional.md` (lo comprobé con un script). Lo del 5–6 oct no se borra: se marca.

1. «Lo esencial», viñeta del patrón de inicio.
   - Cambiar: `*7 oct, con las capturas de las tiendas: sí aparece en Revolut, N26, YNAB, Copilot y el FinScore de Fintonic; no en Monzo, Emma ni Monarch [V cap].*`
   - Por: `*7 oct, con las capturas de las tiendas: sí aparece en Revolut, Monzo, N26, YNAB («Edit Plan») y el FinScore de Fintonic; Copilot y Monarch, a medias (la cifra mide 1,3–1,5 veces la letra de la lista); Emma no en la App Store, sí en el puntaje de crédito de su set de Play del Reino Unido [V cap · I medición del alto de dígito, escéptico D3-capturas].*`
2. «Lo que se ve», fila de Monzo.
   - Cambiar: `No hay número grande: «£1,234.56» mediano a la derecha de la tarjeta y «Balance» chico debajo.`
   - Por: `Sí: «£1,234.56» es lo más grande del inicio (alto de dígito ≈2,4 veces el de los nombres de la lista y 1,6 veces el de los montos), con «Balance» chico debajo [I medición].`
3. «Lo que se ve», fila de Copilot.
   - Cambiar: `Sí, mediano: «$477 left» con «out of $4,120 budgeted» chico debajo.`
   - Por: `A medias: «$477 left» con «out of $4,120 budgeted» chico debajo, pero la cifra mide ≈1,5 veces la letra de la lista y el título «Copilot» es más grande que ella [I medición].`
4. «Lo que se ve», fila de Fintonic, columna Barra.
   - Cambiar: `No hay: menú de tres rayas arriba.`
   - Por: `No se ve (el teléfono se corta abajo en todas sus capturas); menú de tres rayas arriba.`
5. «Lo que se ve», fila de Emma, columna Barra.
   - Cambiar: `En Play, otra: Feed, Networth, Budgeting, Recurring, Groups.`
   - Por: `En Play con inglés genérico (hl=en), otra: Feed, Networth, Budgeting, Recurring, Groups; con inglés británico (hl=en_GB), Feed, Save, Invest, Credit.`
6. «Lo que se ve», fila de N26.
   - Cambiar: `Monto en píldora verde a la derecha.`
   - Por: `Monto en píldora verde a la derecha («–50,96 €» con signo menos bajo «Verdiente Zinsen»: parece un error de la venta) [V cap · I].`
7. Bloque «Ojo antes de leer las tablas», N26.
   - Cambiar: `en N26 el teléfono sale chico y torcido. Conté la primera pantalla que se puede leer.`
   - Por: `en N26 el teléfono sale chico y torcido. Conté la primera pantalla que se puede leer. (Escéptico: a 1290 px la captura 1 del iPhone sí se lee y es el inicio: «DEIN KONTOSTAND» sobre «8.873,26 €» grande, lista «Finanzen», 2 botones y 5 pestañas solo con ícono; 8 palabras y 5 cifras.)`
8. Bloque «Ojo», Emma en Play.
   - Cambiar: `Dos excepciones: Emma en Play (pedida como Reino Unido) sale en dólares y con otra barra de abajo;`
   - Por: `Dos excepciones: Emma en Play sale en dólares y con otra barra de abajo si se pide con inglés genérico (hl=en), aunque el país sea Reino Unido; con inglés británico (hl=en_GB) sale en libras y con la barra Feed, Save, Invest, Credit;`
9. Bloque «Ojo», contraste reducido.
   - Cambiar: `Revolut, N26 y YNAB, en copias de 600–720 px, que dan de menos (en Monzo la copia chica dio 2,9:1 y la grande 4,6:1); por eso van con «≥».`
   - Por: `Revolut, N26 y YNAB, en copias de 600–720 px, que dan de menos (en Monzo la copia chica dio 2,9:1 y la grande 4,6:1); por eso van con «≥». A tamaño completo (la tienda las sirve a 1242–1290 px) los «≥» aguantan: Revolut 5,9–7,2:1, N26 12,9–16,3:1 en texto oscuro, YNAB 8,9–9,0:1 [I medición, escéptico].`
10. Tabla «Tono, accesibilidad…», Revolut.
    - Cambiar: `Subtítulos grises ≥5,4:1 sobre gris oscuro (pasa); botones con nombre; la letra legal del afiche, diminuta.`
    - Por: `Subtítulos grises ≥5,4:1 sobre gris oscuro (pasa); botones con nombre; pero «House deposit», blanco sobre la foto, mide 3,1:1 (falla en letra chica); la letra legal del afiche, diminuta.`
11. Misma tabla, Monzo.
    - Cambiar: `Subtítulos grises 4,6:1 (pasa justo) y muy chicos; el «+1,992.03» verde sobre fondo verde pálido mide 1,5:1.`
    - Por: `Subtítulos grises 4,6:1 (pasa justo) y muy chicos; el «+1,992.03» verde sobre fondo verde pálido mide 1,5:1; los montos verdes sobre blanco («+12.00», «+8.40»), 2,2:1; «Balance» sobre la tarjeta roja, 2,8:1.`
12. Misma tabla, Emma.
    - Cambiar: `Monto rosado 2,4:1; nombres de las pestañas 2,2:1.`
    - Por: `Montos de colores sobre blanco: celeste 2,1:1, verde azulado 2,3:1 y rosado 2,4:1 (solo el morado pasa, 6,0:1); nombres de las pestañas 2,2:1.`
13. Misma tabla, Copilot.
    - Cambiar: `«out of $4,120 budgeted» 4,8:1 (pasa); «View all» 3,1:1 (falla); rótulos en mayúscula diminutos.`
    - Por: `«out of $4,120 budgeted» 4,8:1 (pasa); «View all» y «Categories» 3,1:1 (fallan); pestañas sin elegir («Investments») 2,3:1; rótulos en mayúscula diminutos.`
14. Misma tabla, Monarch.
    - Cambiar: `Grises 4,6:1 (pasa); etiquetas del diagrama de flujo diminutas; barras con palabra («spent», «remaining»).`
    - Por: `Grises 4,6:1 sobre blanco (pasa) y 4,2:1 sobre crema («CASH», «1 month»: falla); verde del cambio 4,3:1; etiquetas del diagrama de flujo diminutas; barras con palabra («spent», «remaining»).`
15. «Qué cambia», punto 1.
    - Cambiar: `Ahora: sí en Revolut, N26, YNAB («Edit Plan»), Copilot y el FinScore de Fintonic dentro de la app [V cap]. Monzo no: su saldo es mediano.`
    - Por: `Ahora: sí en Revolut, Monzo, N26, YNAB («Edit Plan») y el FinScore de Fintonic, dentro de la captura de la app [V cap]; Copilot y Monarch, a medias (cifra ≈1,3–1,5 veces la letra de la lista) [I medición].`
16. «Qué cambia», punto 2.
    - Cambiar: `2. **Lista con logo o ícono, subtítulo gris y monto a la derecha:** en las nueve [V cap]. Antes era [R] salvo finerd.`
    - Por: `2. **Lista con logo o ícono, subtítulo gris y monto a la derecha:** en siete de las nueve [V cap]. Copilot no la muestra: su lista es nombre, etiqueta de categoría con emoji y monto. Fintonic, a medias en las capturas vistas: logo y monto, sin subtítulo. Antes era [R] salvo finerd.`
17. «Qué cambia», punto 4.
    - Cambiar: `En Play la barra es otra y sí trae «Budgeting».`
    - Por: `En Play, la ficha en inglés británico trae Feed, Save, Invest, Credit (tampoco «Budgeting»); la barra con «Budgeting» es la de la ficha en inglés genérico [V cap].`
18. «Qué cambia», punto 6.
    - Cambiar: `6. **Contraste:** Monzo y Monarch pasan con lo justo (4,6:1).`
    - Por: `6. **Contraste:** los grises de Monzo y Monarch sobre blanco pasan con lo justo (4,6:1), pero no todo pasa: en Monzo, los montos verdes sobre blanco miden 2,2:1 y «Balance» sobre rojo 2,8:1; en Monarch, el gris sobre crema baja a 4,2:1 [I medición].`
19. «Qué cambia», punto 6, final.
    - Cambiar: `Antes no había medición de ninguna, salvo Fintonic y finerd en la web.`
    - Por: `Antes no había medición de ninguna, salvo Fintonic (web) y finerd (web y capturas de Wilmer, ≈5,3:1).`
20. «Qué cambia», punto 8.
    - Cambiar: `Lo que se diga de la jerarquía de finerd depende del set.`
    - Por: `Lo que se diga de la jerarquía de finerd depende del set. El set cambia con el idioma de la ficha: la App Store de Costa Rica en inglés muestra el de Australia y Reino Unido (el que vio Wilmer); en español muestra otro, con marcas mexicanas (BBVA, Soriana, OXXO Gas) [V cap, escéptico].`
21. «Lo que estas apps tienen en común», punto 1.
    - Cambiar: `*7 oct [V cap]: sí lo usan Revolut, N26, YNAB («Edit Plan»), Copilot y el FinScore de Fintonic; no Monzo, Emma ni Monarch.`
    - Por: `*7 oct [V cap]: sí lo usan Revolut, Monzo, N26, YNAB («Edit Plan») y el FinScore de Fintonic; Copilot y Monarch, a medias; Emma no en la App Store (sí en el puntaje de crédito de su set de Play del Reino Unido).`
22. «Lo que estas apps tienen en común», punto 3.
    - Cambiar: `*7 oct: visto en las nueve [V cap].*`
    - Por: `*7 oct: visto en siete de las nueve [V cap]; Copilot usa nombre, etiqueta con emoji y monto, y Fintonic, logo y monto sin subtítulo.*`
23. Tabla final, fila de Revolut (Accesibilidad).
    - Cambiar: `| 3 | 5? → 5 [V cap] | 5? → 5 [V cap] | 2 |`
    - Por: `| 3 | 5? → 4 [V cap] | 5? → 5 [V cap] | 2 |` y agregar en su evidencia: «"House deposit" sobre la foto 3,1:1».
24. Tabla final, fila de Copilot (Jerarquía). Hay que elegir: bajar Copilot o subir Monzo. Propongo bajar Copilot, porque es la nota nueva.
    - Cambiar: `| 4? → 4 [V cap] | 4? → 3 [V cap] | 4? → 4 [V cap] | 5? |`
    - Por: `| 4? → 4 [V cap] | 4? → 3 [V cap] | 4? → 3 [V cap] | 5? |`
25. Tabla final, fila de finerd.
    - Cambiar: `3? → 2–3 [V cap]`
    - Por: `3? → 2 [V cap] (set de EE. UU.; con el de Wilmer sería 3)`
26. Tabla final, fila de Fintonic.
    - Cambiar: `el «548» verde mide 2,42:1 dentro de la app y la fecha gris 3,9:1`
    - Por: `el «548» verde mide 2,42:1 dentro de la captura de la app y la fecha gris 3,9:1`
27. Nota en cursiva bajo la tabla final.
    - Cambiar: `N26 5 (hoy 3; ojo: es la cuenta de ahorro, no el inicio)`
    - Por: `N26 5 (hoy 3; la cuenta de ahorro da 15 y el inicio, leído a 1290 px en la captura 1 del iPhone, 13)`
28. Fuentes evaluadas, fila de Play.
    - Cambiar: `Play puede mostrar otro set que el del país pedido (Emma salió en dólares)`
    - Por: `el set lo decide el idioma pedido (hl), no solo el país: Emma con hl=en salió en dólares y con hl=en_GB, en libras`
29. «Lo esencial», primera viñeta (marcar, no borrar).
    - Cambiar: `- **No pude ver las capturas de las tiendas.**`
    - Por: `- *(5–6 oct; superado el 7 oct, ver la nota al final de esta viñeta)* **No pude ver las capturas de las tiendas.**`
30. «Lo que no sé», primera viñeta (marcar, no borrar).
    - Cambiar: `- Cómo se ven de verdad Revolut, Monzo, N26, Emma, YNAB, Copilot y Monarch hoy: no vi una sola captura de ellas.`
    - Por: `- *(5–6 oct; superado el 7 oct, ver abajo)* Cómo se ven de verdad Revolut, Monzo, N26, Emma, YNAB, Copilot y Monarch hoy: no vi una sola captura de ellas.`
31. «Lo que no sé», última viñeta (agregar respuesta parcial).
    - Cambiar: `- *(7 oct)* Por qué finerd muestra sets distintos según la tienda (EE. UU., el que vio Wilmer, Play en ucraniano) y cuál se parece más a la app de hoy.`
    - Por: `- *(7 oct)* Por qué finerd muestra sets distintos según la tienda (EE. UU., el que vio Wilmer, Play en ucraniano) y cuál se parece más a la app de hoy. *Respuesta parcial del escéptico: cambia con el idioma de la ficha (Costa Rica en inglés = set de Australia y Reino Unido; Costa Rica en español = set con marcas mexicanas). Cuál se parece más a la app de hoy sigue sin saberse.*`

Si se aplican 1, 15 y 21, conviene revisar que `SINTESIS.md`, `para-wilmer.md` y `D-veredicto.md` no repitan «no en Monzo» ni «en las nueve» (no los revisé: fuera del encargo).

## Fuentes que bajé hoy

| Qué | URL o patrón | Para qué |
|---|---|---|
| Las 14 URL de los 13 recortes | Las de la tabla «Imágenes nuevas» del informe | Comprobar que existen y calzan |
| Fichas de la App Store (9) | `apps.apple.com/{gb,de,es,us}/app/{id}` con los id del informe | Orden de las capturas y tamaños originales |
| Capturas completas de la App Store | La misma plantilla con `1242x2688bb.png`, `1284x2778bb.png` o `1290x2796bb.png` | Medir contraste y alto de dígito |
| Fichas de Play (8) | `play.google.com/store/apps/details?id=…&hl=en&gl=…`; N26 con `hl=de`, Fintonic con `hl=es` | Repetir los sets de Play |
| Emma en Play, inglés británico | `…?id=com.emmaprod&hl=en_GB&gl=gb`; capturas `https://play-lh.googleusercontent.com/kiWnJPT3eTc3CJbW-am2q2ChUh0LZmG7h6a0_D02PYWDY5s-CIYTtK90Vdp4YNcLXwlcpVWoo_OpMev8ods2=w720-h1600`, `…XrSjhmBfC-dk5RTm3tg5ZAAXvIxQVipMTiPYIs317MK95H15kELSKmSUre5kiBN_mZk75HBHSj2GRcD7ny0YSlk=w720-h1600` | Libras, barra Feed, Save, Invest, Credit y «615» |
| N26 en Play, captura 3, completa | `https://play-lh.googleusercontent.com/w-Gpc2zf6VgUKa0iUf31m4MzxB-o8TvQ4suPzOPfdE7H8eGdIkAwhpmk32qyY4bzP2HiadOeaKFDi1HLxnkj_g=w1440-h3200` | Medir a 1284 px |
| N26, App Store captura 1, completa | `https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/ee/56/d5/ee56d5f1-6e4f-98e2-7cf8-15d38866757b/CRST-18128_PulseSoft__U005bOrganic_U005d_AS_DE_01.png/1290x2796bb.png` | Leer el inicio |
| Copilot, App Store capturas 4–6 | `…/8f112af7-…/4.4.jpg/…`, `…/fc1552d9-…/4.5.jpg/…`, `…/34881e58-…/4.6.jpg/…` (plantillas del JSON de la ficha) | Buscar la lista con logo |
| Fintonic, App Store capturas 4–6 | `…/aa45215a-…/4A.png/…`, `…/e11f286f-…/5A.png/…`, `…/fe5c82cb-…/6A.png/…` | Barra de abajo y lista |
| finerd, App Store de Costa Rica (español) | `https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/b2/76/2d/b2762d1c-9ae8-e954-ef7f-6328f91d7c1f/01.jpg/600x0w.jpg` (y `02`–`04` de la misma ficha) | Set con marcas mexicanas |
| finerd, App Store de Australia (= Reino Unido = Costa Rica con `?l=en-GB`) | `https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/15/f7/87/15f787bc-8b06-fe46-318a-413dcc15b756/01.jpg/600x0w.jpg` (y `02`–`04`) | Compararlo con las 4 capturas de Wilmer |
| Búsqueda en Play | `play.google.com/store/search?q=copilot%20money%20budget&c=apps&hl=en&gl=us` | Copilot no está |

Todas son imágenes de venta de cada empresa [V cap]: datos de ejemplo, no la app en un teléfono. Las guardé solo en el scratchpad de la sesión, no en git. No agregué imágenes al repositorio porque el encargo no me dio nombres de archivo.

## Hosts bloqueados

Ninguno en esta revisión. `is1-ssl.mzstatic.com`, `apps.apple.com`, `play.google.com` y `play-lh.googleusercontent.com` respondieron 200. No probé los otros de la lista del informe.

## Cómo llegué aquí

- **Supuestos.** Que la plantilla `{w}x{h}bb.png` con el tamaño del JSON da la imagen original sin agrandar; los tamaños calzan con los nombres de archivo («1284x2778», «1242x2208»). Que medir con el mismo método del informe sirve para comprobar sus números, aunque no para validar el método. Que el alto de dígito sirve para decidir «número grande»: es mi regla, no un estándar.
- **Lo que pesé más.** Lo que se puede repetir con una URL y un recuadro: conteos, contraste y alto. Por eso lo de Monzo, Copilot y la lista de Copilot pesa más que los juicios de claridad.
- **Dudas.** Los recuadros los elegí a ojo sobre una cuadrícula; mover un recuadro cambia una décima. En los teléfonos inclinados el alto sale inflado. La regla del alto (2,4 contra 1,5) no dice dónde está el corte entre «sí» y «a medias»; lo que sí muestra es que Monzo no puede quedar fuera si N26 y Copilot están dentro. Que Wilmer vea el set en inglés porque su iPhone está en inglés es inferencia [I]. No comprobado en un iPhone real: todo es imagen de venta.
- **Sesgos.** Como escéptico busqué fallas, y eso pudo llevarme a pedir precisión de más (por ejemplo, en «No hay» → «No se ve»). Repetí el método de contraste del informe, así que comparto sus límites (compresión, antialias). Pesé el set de finerd de Costa Rica porque Homecoming es para Costa Rica; para comparar con Europa importa menos.
- **Fecha.** El encargo dice 7 oct 2026 (UTC); el reloj del contenedor decía 6 oct. Usé la del encargo.
- **Skills.** Revisé la lista: ninguno aplicaba a un informe en Markdown dentro del repo (no es página publicada, documento compartido, gráfico ni hoja de cálculo). No pasé esto por `revisor-entrega`: es una revisión intermedia del flujo y el que arma el entregable lo hace.
- No abrí ningún .xlsx, no toqué `app/`, `pruebas/`, `servidor/` ni el spec, no copié nada de otras apps a Homecoming y no hice commit.
