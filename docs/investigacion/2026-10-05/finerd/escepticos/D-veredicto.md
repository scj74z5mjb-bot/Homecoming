# Escéptico · D, veredicto «¿Está Homecoming al nivel?»

Fecha: 2026-10-06. Reviso `D-veredicto.md` tal como está en la rama `claude/investigacion-finerd` (commit fe61031). No cambié el original ni ningún otro archivo.
Marcas: [V] lo leí yo en la fuente o en el código · [R] solo resumen del buscador · [I] inferencia mía · [NV] no verificado.
Fuentes que crucé: D1, D2, D3, D4, `capturas-wilmer/D-interfaz.md`, `capturas-wilmer/contraste.md`, `capturas-wilmer/B-funciones.md`, `capturas-wilmer/esceptico.md`, `vanguardia/1` a `4`, `B-funciones.md`, los escépticos de D2, D3 y D4, `E-direcciones.md`, el spec y la copia v7.55 de `index.html` (sin abrir la línea de imágenes). Las referencias «l. N» son líneas del veredicto, salvo que diga otro archivo.
**No comprobado en iPhone:** todo lo que digo del código lo leí en la copia; no lo vi en Safari.

---

## Veredicto en tres líneas

1. **Lo medido aguanta; lo que dice «ninguna otra» no.** Palabras, píxeles, contraste y etiquetas de accesibilidad calzan con sus informes. Pero «Lo esencial 1» dice que Homecoming hace lo que ninguna otra hace, y las fuentes (y el mismo veredicto, más abajo) traen apps con horas (HourSpend), plan de deudas (Tabs, Desdeuda, QuitaAí, Ditch), voseo (BN, Promerica, Tabs) y sin cuenta (Tabs, Parker, tambo., grug). Lo único que nadie más tiene es el arte tico.
2. **Se inclina a favor del producto en los «por encima»:** tono, modo oscuro y jerarquía salen «por encima» sin la prueba que el mismo informe exige («mejor que la mayoría, con prueba concreta»), y «Lo esencial 2» los pone «a la par». Al revés, dos «por debajo» comparan cosas distintas (la barra de gasto de finerd no es avance de deuda; media pantalla de venta contra una pantalla entera).
3. **Hay que corregir sí o sí:** «Lo esencial 1» y el «27», la contradicción entre «Lo esencial 2» y la tabla, «en el banco el número grande es el saldo» (D2 dice lo contrario), el Colchón de Nequi (ya descartado), «rachas que no se rompen» (el código tiene una que se rompe) y las seis marcas [V] que en su fuente son [I] o [R].

---

## Errores que hay que corregir

19 errores. Los marcados **(lógica)** son contradicciones o comparaciones que no se sostienen (6).

| # | Dónde dice | Qué dice | Qué debería decir | Prueba |
|---|---|---|---|---|
| 1 | Lo esencial 1 (l. 13) **(lógica)** | Homecoming está «por encima en lo que ninguna otra hace»: horas, plan como pantalla principal, arte tico, voseo, sin cuenta ni banco [V fichas] | «Lo único que no vimos en ninguna es el arte propio tico. Horas (HourSpend), planes de deudas (Tabs, Desdeuda, QuitaAí, Ditch; Cleo "Debt Reset"), voseo (BN, Promerica, Tabs, tambo.) y sin cuenta (Tabs, Parker, Spent, tambo., grug, Diquis) existen por separado. Las cinco juntas no las vimos [I; Tabs y Desdeuda sin ver por dentro]» | D3 l. 18 y §«Lo que ninguna hace» 1 (HourSpend [V]); D4 l. 117 y escéptico D4 punto 1 (Desdeuda, QuitaAí); V3 l. 16, 307, 317, 327 (Tabs, tambo., Ditch, «No se recopilan datos»); V4 §5 (Cleo); V1 §4.6 (grug). El mismo veredicto lo contradice en la fila Tono (los bancos vosean) y en l. 64 (planes de deudas sí hay). |
| 2 | Lo esencial 1 y Veredicto honesto (l. 13, 101) **(lógica)** | «27 apps» | «26 apps distintas: Fintonic está en D3 y en D4. 25 con interfaz propia: D4 deja a RappiCard "casi fuera". Y si se suma vanguardia 3, como dice l. 13, son muchas más» | D2: 8 · D3: 9 (l. 5) · D4: 10 (tabla «Las apps», l. 43 sobre Rappi). La tabla del veredicto (l. 29) lista 9 nombres para D4 y después usa «1 de 10». V3 leyó 26 fichas de App Store y 21 de Play. |
| 3 | Lo esencial 2 (l. 14) contra la tabla (l. 46, 53, 54) **(lógica)** | Lo esencial: «a la par» en jerarquía, claro y oscuro, y primer uso. Tabla: «por encima» en la cifra, en modo oscuro y en primer uso | Una sola lectura. Con la evidencia: jerarquía y modo oscuro, a la par (ver 5 y 11); primer uso, por encima de los bancos y a la par de las apps chicas sin cuenta | El mismo informe. |
| 4 | Lo esencial 2 (l. 14) | «finerd no tiene cifra grande» | «En sus capturas de la tienda no hay cifra grande; en su web sí ("Net Worth" chico, "$212,600" grande)» | D-interfaz §2 Jerarquía; D3 tabla de finerd y l. 236. |
| 5 | Jerarquía (l. 46) | «Por encima en la cifra» | «A la par. El número grande con rótulo chico es lo común (finerd.ai y Fintonic [V]; Monzo y Revolut [R]). Le restan tres cosas: el título (34,4 px) compite con la cifra (33,6 px), siete tarjetas no tienen cifra, y de noche el gris queda a 1,3 veces del texto, lo que "le quita fuerza a una cifra manda"» | D3 l. 236; D-interfaz §0.2 y §5; contraste §3. Código: `h1` 2.15rem = 34,4 px; `.big` clamp(2.1rem…) = 33,6 px a 390. |
| 6 | Claridad (l. 44) **(lógica)** | «en el banco el número grande es el saldo» | «En el banco no hay número grande: el saldo va a la derecha de cada fila. Por eso el número grande de Homecoming puede confundir» | D2 §«Lo que la gente ya espera» 6: «El saldo a la derecha de cada fila, no un número gigante arriba». El veredicto lo dice bien en l. 61 y mal en l. 44. |
| 7 | Costa Rica (l. 61) | Homecoming no tiene «el saldo a la derecha de cada fila» | «Lo tiene en "Tus deudas" (nombre a la izquierda, monto a la derecha). Lo distinto es el número grande arriba» | D-interfaz §6 «A la par»: «lista con nombre a la izquierda, monto a la derecha y subtítulo gris abajo». |
| 8 | Avance por deuda (l. 48) y Lo esencial 3 (l. 15) **(lógica)** | «finerd y las de presupuesto lo hacen con la fila como barra»; evidencia: MyJCB y Nequi | «La barra de finerd mide gasto contra tope, no deuda pagada. MyJCB muestra el próximo pago (vanguardia 4: "confirma lo que Homecoming ya hace en Hoy"). Lo de Nequi son los abonos de su crédito, en texto. Ninguna fuente muestra otra app con avance por deuda: es un patrón para traer, no una falta frente a la mayoría. Y Homecoming ya muestra el avance total en Progreso» | D-interfaz §0.3; `capturas-wilmer/B-funciones.md` §1; V4 §4.4; D4 §9. Código: Progreso trae una barra con `prog_paid` («{paid} pagados de {total}»). |
| 9 | Cantidad de texto (l. 45) y Veredicto honesto (l. 103) **(lógica)** | «Por debajo» de la mayoría; «tres o cuatro veces más palabras que finerd por pantalla» | «Más texto que las imágenes de venta de finerd, que es lo único medido. Según qué se cuente, 2 a 6 veces: en la única captura casi entera (≈93 % del teléfono), 25 palabras y cifras contra 47–61, unas 2 veces; solo palabras, 4 a 6. Contra las demás no hay medida» | D-interfaz §0.1 (aviso de media pantalla) y tabla §2; escéptico de capturas, punto 4 («error que cambia la lectura»). «Monzo: ficha corta» habla de la descripción de la tienda, no de la pantalla (D3). |
| 10 | Tono (l. 50) | «Por encima» | «A la par con las que hablan local (BN 5, Promerica 4, Nequi, Ualá AR y Mercado Pago AR 5); por encima de finerd y de los bancos que tratan de usted. Sin probar con personas» | D2 y D4, tablas de tono; D-interfaz §5 («No probado con personas») y su «Cómo llegué aquí» («le haya dado de más en Tono y Modo oscuro»). |
| 11 | Modo oscuro (l. 53) | «Por encima» | «A la par con las internacionales (casi todas lo tienen [R]). De los bancos ticos solo se sabe que BCR lo anuncia; de los demás no hay dato, que no es lo mismo que "no lo tienen"» | D3 l. 240; D2 tabla final (s/d en Oscuro para 6 de 8). |
| 12 | Sudamérica (l. 64) | «lo que vale mirar: el Colchón de Nequi (ahorro con freno)» | Quitarlo, o decir que ya está descartado: choca con el spec 6e9 B («Usar el ahorro no es fallar») y con `2026-09-28/6-apps-y-precios.md` | D4 l. 13 y l. 203 («Descartada antes»); escéptico D4 punto 3. |
| 13 | Premios (l. 85) | «Sí: faltante sin rojo, rachas que no se rompen» [V] | «"Semanas con pagos" no se rompe; los logros "meses al día" sí se cortan si falta un mes, y el spec lo marca como decisión pendiente, contra el §9» | Spec, l. 523 («es una racha que se rompe, contra el §9»). Código: `onTimeStreak()` termina con `else break`. |
| 14 | Premios (l. 91) | «"Ya pagué" de un toque» | «Dos toques: abre la hoja con el monto puesto y después "Anotar el pago"» | D1, fila de `homecoming-yapague`. |
| 15 | Premios (l. 95) | «Red Dot, iF, Webby cobran por inscribir y por ganar» [V vanguardia 4] | «Red Dot e iF cobran al ganar; Webby cobra la inscripción (495 US$) y la entrada a la ceremonia, no por ganar. Los montos son [R] y [W]» | V4 §3, tabla «¿Quién cobra?». |
| 16 | Contraste (l. 51) | «todo lo medido pasa AA» | «Todo el texto medido pasa AA. La parte vacía de la barra del ahorro da 1,48:1 (pide 3:1). Importa para la idea 1: una barra por deuda con ese gris no se ve» | contraste §0.5 y fila H21. |
| 17 | Costa Rica (l. 61) | «habla igual que ellos (₡, coma de miles…)» | «Coma de miles en las apps de BAC y Popular; punto de miles en el BCCR y en la web de BAC. Conviven» | D2 l. 16 (corregida); escéptico D2 punto 11. |
| 18 | Claridad (l. 44) | «Una pregunta por pantalla» [V] | Vale para Armá tu plan, no para las pestañas: Hoy trae cuatro o cinco tarjetas. Sumar lo que D-interfaz sí marcó: la línea densa de Hoy, las tres filas de Deudas y la duda de Tu plata (3 de 5) | D-interfaz §5 (Claridad) y su «Duda de claridad en Tu plata». Código: `vToday()` arma pago, extra, horas, «Hasta que te paguen» y próximos pasos. Ningún informe dice «una pregunta por pantalla». |
| 19 | Encabezado (l. 3) | «a partir de … los barridos de vanguardia y los escépticos de cada uno» | «Los barridos de vanguardia no tienen escéptico todavía» | No existe `vanguardia/escepticos/` en la rama. El mismo veredicto dice «en camino» en l. 142. Todo lo de Tabs y los premios es [V] sin revisión independiente. |

---

## Afirmaciones sin respaldo o con marca equivocada

**[V] que en su fuente es [I] o [R] (error grave, 6):**

1. «finerd … ~2,4:1 en su web [V]» (l. 51). En D-interfaz §0.4 y §2 es [I]; en D3 es «[I] medición mía». contraste.md no midió la web.
2. «"se pasó" solo en rojo en finerd, sin palabra ni ícono [V]» (l. 51). Lo que se ve es [V]; que el rojo quiera decir «te pasaste» es [I fuerte]. D-interfaz lo pone en «Lo que no sé» («si el rojo y el anaranjado son estado o color de categoría») y el escéptico de capturas (punto 3) lo baja.
3. «Nubank: Brasil sí … [V reseña]» (l. 53). Lo de Brasil es [R] (D4 §7). La reseña [V] es la de Colombia.
4. «Lo esencial 1 … [V fichas]» (l. 13). «Plan como pantalla principal» es [I] en D3 (l. 18 y l. 248) y en D4 (l. 117); «las nueve piden cuenta» es [I] en D3 (l. 249).
5. «Ninguna muestra … el plan de salida como pantalla principal [V fichas]» (l. 62). En D3 es [I].
6. «… pero ninguno en horas [V]» (l. 64). En D4 es «Deuda en horas no vi ninguna [I]».

**Otras marcas o citas que no calzan (14):**

7. Arte de las otras [V] (l. 55): Copilot es [R] en D3; las fotos de Fintonic son de su web, en la app es [NV]; «íconos (bancos)» no sale de ningún informe. D2 dice lo contrario en un caso: la pantalla vacía de BAC «tiene dibujo y frase», y BCR usa una foto de Río Celeste.
8. «Premios cobran … [V vanguardia 4]» (l. 95): en V4 casi todo es [R] y [W] (el sitio de cada premio estaba bloqueado).
9. «"Sin hoja de cálculo" en la primera línea (6 de 26 fichas) [V]» (l. 90): el 6 es [V]; «en la primera línea» es [I] (V3 l. 19). Y 6 de 26 es la cuarta parte: la idea 6 («es lo que dicen las que suben», l. 116) generaliza de más.
10. «Lo que la gente ya espera y Homecoming no tiene … [V D2 §6]» (l. 61): en D2 la costumbre es [I] (§5 y §6) y lo de BAC es [NV].
11. «les gana en lo que la gente odia de ellos (… rediseños que mueven todo) [V reseñas]» (l. 61): lo que odian es [V]; que Homecoming «les gana» es [I]. En rediseños no hay prueba: no tiene usuarios que lo juzguen, y Hoy cambió en v7.52.
12. «Campos de 48 px, botones de 44, teclado y lector de pantalla arreglados en v7.51 [V ESTADO]» (l. 52): `docs/ESTADO.md` no dice nada de eso. Sale de las instrucciones del proyecto; lo comprobé en el código (`min-height:48px` en campos, `44px` en botones). «Arreglados» exagera: VoiceOver sigue sin probar en iPhone (D-interfaz §5).
13. «Una pregunta por pantalla [V]» (l. 44): sin respaldo en las pestañas (ver error 18).
14. «las de presupuesto que suben prometen «pocas cifras» (Parker: tres)» (l. 45): son dos apps (Parker y Lingot, V3 §3 punto 3) y «pocas cifras» no es una cita.
15. Comillas que no son cita textual: «no dar papaya» (la de Nequi es «¡Pilas con dar papaya!», D4 tabla de tono); «letra gris delgada y pálida» (traducción de una reseña en inglés, D3 l. 133); «cuánto y cuándo pagás, arriba» (es el título de V4, no algo que diga MyJCB).
16. Lo esencial 5 (l. 17): el #61 sale de la lista de la App Store, no de la «ficha de Play». Y «habla de vos» vale para Play: en la App Store, Tabs tutea (V3, tabla de Tabs).
17. Gris de finerd «≈5,2–5,5:1» (l. 51): contraste.md midió 5,10–5,54 en 45 pares. Mejor «5,1–5,5».
18. MeowJot como «patrón premiado» (l. 84): fue nominada, no premiada (V4 §4.3), y su patrón es una racha que alimenta a un gato, no «un ánimo que resume cómo vas».
19. «Estética oscura "premium" … [V vanguardia 1, 2, 4]» (l. 95): sale de vanguardia 3.
20. «B, ítem 9» (l. 111): el ítem 9 está en `capturas-wilmer/B-funciones.md`, no en `B-funciones.md`. Ni ese archivo ni `contraste.md` figuran en la tabla de fuentes, aunque el veredicto usa sus datos.

**Cifras sin respaldo:** ninguna inventada. La única que no calza es el «27» (error 2). Busqué cada una en su informe: 42/41/58, 10–14, 13 y 18, 33,6 px, 17 px, 6,59 y 9,00, 5,78, 2,4 (2,42), 81/98/60 %, 0 de 8, 2 de 9, 1 de 10, 0 de 26, 6 de 26, #61, ₡3 100, agosto 2026, 9 países, 135 %, 0,9–1,8 s y «Popular 2 %» (este último, de `E-direcciones.md`).

---

## Lo que falta

**Debilidades o riesgos que las fuentes traen y el veredicto no dice (14):**

1. **HourSpend** (D3): una app chica que ya muestra los gastos «in hours of life» [V]. La idea de las horas no es única; lo único es combinarla con un plan.
2. **Desdeuda** (D4 y su escéptico): en español, bola de nieve y avalancha, «Tu orden», días de pago, sin cuenta, «Todo se guarda en tu teléfono» [V ficha]. Por funciones se parece más a Homecoming que Tabs. El veredicto la nombra de pasada (l. 64) y llama a Tabs «el único espejo real». También faltan Ditch (V3) y el «Debt Reset» de Cleo, con 5M+ descargas (V4).
3. **Lo que Tabs tiene y Homecoming no** (V3): patrimonio, varias monedas con tipo de cambio, presencia en las tiendas y en TikTok (67,1 mil seguidores [R]). Y V3 avisa «público distinto» (habla de «patrimonio neto» y «ROI»): eso pesa contra «espejo».
4. **Claridad** (D-interfaz §5): Tu plata saca 3 de 5. «₡41,292 hasta el 24» y «unos ₡9,000 por semana» no se explican entre sí; la línea «₡16,220,000 · a ₡8,382 la hora de trabajo» de Hoy es densa; Deudas pide leer tres filas.
5. **Contraste** (contraste.md): la barra vacía da 1,48:1; el «›» llega a 3,52:1 solo porque lleva opacidad; con APCA, el rótulo de 14 px no alcanza para leer de corrido y «Ver los 3 pagos del mes» queda corto de noche; `--faint` da 4,72 sobre celeste; `--red` como letra sobre tarjetas de color, de noche, no pasa (4,28 y 4,49).
6. **Pulido** (V2 §4.6): 17 valores distintos de `border-radius`. Es la misma falta de escala que los tres estilos de encabezado.
7. **Teclado de montos** (D4 §6, escéptico D4 punto 2): 9 campos con `inputmode="numeric"`; según el spec, en iPhone no traen coma ni punto. Lo conté en la copia: 9 [V]. El spec 6l M está decidido y sin construir.
8. **Texto grande del sistema** [I, del código; no comprobado en iPhone]: la copia fija `html,body{font-size:16px}` y no usa `-apple-system-body`. Eso sugiere que la app no sigue el tamaño de letra que la persona elige en el iPhone, y en la app instalada no hay el menú «aA» de Safari. Queda zoom con los dedos (el viewport no lo bloquea). El «no sé» de l. 52 pasa a «probablemente por debajo; hay que medirlo». D2 trae una queja tica justo de esto (BN: con letra grande «hay procesos que quedan ocultos»).
9. **El personaje que se pone triste** (V1 §4 y V2 §3.1): Focus Friend queda «really really sad» si cortás; los dos barridos lo ponen en lo que no conviene o en moda. La tabla de premios (l. 84) lo presenta como patrón que le falta a Homecoming, sin el aviso.
10. **Datos en el teléfono** (l. 89): «Sí» sin decir que existe el respaldo cifrado opcional en servidor (D3 l. 249; encargo §3). Si algún día va a una ficha, la frase tiene que ser exacta.
11. **Idea 1 sin su condición** (`capturas-wilmer/B-funciones.md` §3.1 e ítem 9): la barra va «después del 3» (cuadrar con el estado de cuenta), porque «Ya pagué» arranca con intereses en 0 y la barra avanzaría de más. Y tres barras vacías pueden desanimar a quien empieza.
12. **Primer uso sin captura**: D-interfaz lo deja en «?» y D1 no capturó la bienvenida con las 3 preguntas (el paso 1 que capturó dice «Deuda 4», que no ve alguien nuevo). El «por encima» sale de las instrucciones del proyecto, no de algo mirado en esta investigación.
13. **Precio de referencia** (l. 72): V3 da ₡620–₡5 400 (Spent) y ₡3 100 (Tabs). Tomar una app de 26 calificaciones como «el precio de referencia en Costa Rica» es mucho.
14. **Rediseños** (D3, V3): las reseñas castigan mover las cosas de lugar (Monzo, YNAB, tricount). Homecoming lo ha hecho seguido (Ahorro pasó a Tu plata; Hoy cambió en v7.52) y E propone más. «No aplica todavía» (l. 93) es cierto solo mientras no haya usuarios.

**Fortalezas que las fuentes traen y el veredicto no dice o baja (5):**

1. **En Progreso las horas sí son la cifra grande** (`.big green`, 33,6 px) y hay barra de avance total («{paid} pagados de {total}») [V código]. Matiza «horas chicas» y «avance».
2. **Una acción a la vista** (D-interfaz §6, por encima 2): «Ya pagué» grande en Hoy; en las capturas de finerd no hay ningún botón de acción.
3. **Estado con palabra o ✓**: D-interfaz lo pone «por encima»; el veredicto lo baja a «a la par» (l. 14).
4. **«Te quedan» resta lo básico** (D4 §10): ninguna billetera lo hace [I]. Puede ser «por encima», no «a la par» (l. 64).
5. **Contraste más sólido de lo que dice**: toda la letra sale de 5 colores sobre 4 fondos, y con APCA el gris de Homecoming da Lc 80 contra 38–40 del de finerd (contraste §0.3 y §3).

---

## Lo que sí se sostiene

- Las mediciones de Homecoming: 42, 41 y 58 palabras; 13 y 18 antes de la primera tarjeta; cifra a 33,6 px, título a 34,4 px, horas a 17 px en Hoy (`.dato`, peso 650); tres estilos de encabezado (lo comprobé: «TU PLAN» solo rótulo, `h2` en Georgia a 22 px, «TU AGUINALDO» más «Tu aguinaldo»); «Más abajo» que tapa 4 palabras.
- El contraste: 6,59:1 y 9,00:1 del gris, 5,78:1 del índigo sobre celeste, 2,42:1 del botón rojo de noche. Medido en captura y calzado con el CSS.
- Las etiquetas de accesibilidad (0 de 8, 2 de 9, 1 de 10, 0 de 26) y el aviso de que son voluntarias.
- En el código: `money()` usa `toLocaleString('en-US')`; con «reducir movimiento» una regla global apaga transiciones y animaciones, y los carretes y el tarrito lo revisan aparte; campos de 48 px y botones de 44.
- Los datos de Tabs (#61 solo en Costa Rica, ₡3 100 de pago único, agosto de 2026, sin cuenta, local) y de los premios (Copilot única finalista de finanzas, Focus Friend en Apple y Google, la frase de MacroFactor, Material 3 Expressive sin versión web, my.t money con 3,7). Ojo: sin escéptico todavía.
- Los límites dichos al principio (sin capturas de casi nadie, nada en iPhone) y las siete ideas para el spec, que respetan la regla 1.

---

## Cómo llegué aquí

- **Supuse** que la versión del veredicto que leí es la final (commit fe61031) y que las fuentes son las de la rama hoy, ya corregidas por sus escépticos. Si el veredicto se escribió antes de alguna corrección, parte de lo que marco viene de ahí; igual hay que arreglarlo.
- **Pesé más** lo que se contradice con su propia fuente o con el mismo veredicto (errores 1, 3, 6, 12, 13), porque eso no depende de mi juicio. Las recalificaciones de tono, modo oscuro y jerarquía (5, 10, 11) son juicio mío aplicando la definición que el veredicto mismo da en l. 40; otro revisor podría dejarlas en «por encima» con un «[I]» al lado.
- **Comprobé en el código** lo que se podía: tamaños (`.big`, `h1`, `h2`, `.dato`, `--t-rotulo` = 14 px), los tres encabezados, `money()`, las reglas de `prefers-reduced-motion`, los 48 y 44 px, los 9 `inputmode="numeric"`, `onTimeStreak()` y las barras de Hoy y Progreso. Lo del texto grande del sistema (falta 8) es inferencia desde el CSS: no comprobado en iPhone.
- **Dudo** de dos cosas: si «ninguna otra» en l. 13 quería decir «ninguna de las 27» (aun así, el error queda: la frase se lee sola y el conjunto elegido deja fuera justo a las que se parecen); y si los 6 de 26 de «sin hoja de cálculo» están todos en fichas de App Store (V3 no lo separa).
- **Sesgos posibles:** como escéptico busco errores y puedo ver como «inclinado» lo que es una simplificación honesta. También me apoyé en informes del mismo tipo de agente que escribió el veredicto: si un error viene de la fuente, lo heredo.
- **Un error mío:** al listar las ilustraciones imprimí los primeros 20 caracteres de la línea de imágenes (solo `const WEBP={"chair":`, sin datos). No lo repetí; después trabajé en una copia sin esa línea.
- **Skills:** revisé la lista. Ninguno aplica: es un informe Markdown pedido en una ruta fija, sin página ni gráfico.
- **Revisión independiente:** este informe no pasó por `revisor-entrega` (no tengo ese agente acá). Tiene que pasar en el cierre, antes de llegar a Wilmer (regla 12).
- No consulté nada en internet. No cambié el veredicto ni ningún otro archivo.
