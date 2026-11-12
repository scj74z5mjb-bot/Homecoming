# Un nombre por cosa · síntesis para Wilmer

2026-09-30 · frente f3-nombres · sobre v7.50. Nada tocado en el repo. Todo esto es propuesta: va al spec y lo aprobás vos.

Lo que leí: `1-propuesta.md` (textos exactos y maquetas), `2-p-mayor.md` (la tester), `2-p-hija.md` (su hija), `3-critica.md` (qué se pierde), `00-sesion-beta-tester.md` y `LEEME.md`. Miré las 7 maquetas a 430 de día cuadro por cuadro y la captura del crítico en la app real. Además comprobé por mi cuenta: las 198 claves propuestas existen en `app/index.html`, el «antes» de cada una coincide con el diccionario real, y ningún texto propuesto tiene inglés, placeholders rotos ni pedazos sueltos. Los hallazgos del crítico en el código (los apodos son botones, quedan 8 claves con nombres viejos, no hay singular en el paso 2) los confirmé leyendo la app.

La regla con la que se juzga todo: **intuitivo** = que la persona sepa qué es y qué hacer sin leer dos veces y sin tocar «¿Qué es?».

---

## 0. En corto

- Este frente no baja texto. Baja **nombres**: hoy tu préstamo se llama de 5 formas, las horas de 4, el ahorro de 4, los dos órdenes de 5, y «día de pago» quiere decir dos cosas. La tester se trabó en «mínimos» y «plan» por eso, no por palabras difíciles.
- Hay **una base (G0)** que no tiene alternativa real, y **tres decisiones (D1, D2, D3)**, cada una con dos opciones.
- **Las dos personas eligieron lo mismo:** G0 + cuota + horas de trabajo + sin apodos. No hay conflicto entre perfiles. La única diferencia es de grado: a la hija le da igual dejar el apodo escondido (D3-B); a la mamá le sobra.
- **Lo que trabó de verdad a la tester** (no saber que la pantalla sigue, «Saltar» invisible, «muchas cajas», letra pequeña, la pregunta del salario) **no lo arregla ninguna variante.** Este frente es necesario, no suficiente. Los tres informes lo dicen.
- **Dos cosas que la propuesta dijo y no son ciertas:** (1) «nada mueve el diseño»: el botón «Cambiar mi pago a deudas» no cabe ni a 430 px y se parte en dos líneas (medido en la app real: 52 → 75 px); (2) D3 «solo borra dos claves sin uso»: esas dos claves son hoy los botones que abren las hojas de bola de nieve y avalancha. Quitarlas es cambiar cómo se abre la ayuda y juntar dos hojas en una. Eso es estructura y lo aprobás vos.

---

## 1. G0 · la base (sin alternativa)

**Qué cambia, sin jerga.** Se separan las dos cosas que hoy se llaman «día de pago»: la deuda dice «toca pagar el 15» y tu quincena es «cuando te pagan». La hoja de pagar se llama igual que el botón («Ya pagué») y el verbo es siempre «anotar», nunca «registrar». «Plan» ya no aparece antes de que exista. Lo que ponés al mes a todas tus deudas se llama siempre «tu pago a deudas». Un solo nombre para «lo básico», «ahorro de emergencia» (con una línea que dice para qué sirve) y «gastos del año». 72 claves, 660 → 668 palabras.

**Tester (60+, renta, préstamo familiar):** «En nada de G0 me trabo.» Le calzó «toca pagar el 15» (como habla ella; «vence» le suena a que ya se pasó), «cuando te pagan» (a ella le pagan la renta: «es la primera vez que una pantalla me habla a mí»), «Ya pagué» arriba y en el botón, «anotar» (es lo que hace en su cuaderno). Le queda fría «tu pago a deudas»: no es como habla, pero acepta que siempre diga lo mismo.

**Hija (25–35, Credix, tasa cero, dos tarjetas):** «Es la variante que menos me pide.» Toca «Ya pagué» sin leer. Lee dos veces «Tus deudas · Tu pago a deudas de este mes» (deudas dos veces) y «₡180,000 pagados de ₡1,500,000 · 12% pagado» (tres «pagado»). No la detiene.

**Crítico, qué se pierde:**
- «Cambiar mi pago a deudas» se parte en dos líneas a 430 y a 320 (botón de 52 a 75 px) y arrastra a «¿Y si…?» que queda alto con una sola línea. Arreglo sin tocar diseño: dejar «Cambiar mi pago» y que la hoja se titule «Tu pago a deudas».
- «Ahorro de emergencia» en el recibo «Hasta que te paguen» se parte a 320 (33 → 53 px). Sugiere «Ahorro» solo ahí.
- «toca pagar el 15» son tres palabras más que «día 15»: a 320 con nombres largos (30+ letras), 3 de 8 filas de Deudas y las 8 de «Pagos de este mes» crecen 20 px. A 430 nada cambia.
- Quedan 8 claves con los nombres viejos que la propuesta no listó (`hero_hours`, `achh_h8`, `hero_hours_zero`, `sav_hero`, `wz5_fund`, `focus_body`, `ob_warn_low`, `ob_h3hint`). Lo confirmé: por ejemplo Hoy sigue diciendo «Vence el {day}» y Progreso «Ya trajiste {hours} horas de tu vida a casa».
- Lo que te llega (salario, renta, pensión) no está en el glosario: sigue con tres nombres. Es justo el caso de la tester.

**¿Mueve el diseño?** No toca tokens, tamaños ni íconos. Pero una etiqueta no cabe en su botón: hay que acortarla o aceptar el botón de dos líneas (eso lo decidís vos). **Esfuerzo:** medio (72 claves más su inglés, spec 6e7 C, 6e9 B, 6h, 6b; cero matemática).

**Mejor captura:** `f3-nombres/g0-base/430-dia.png` (Hoy con «toca pagar el 15», la hoja «Ya pagué», la hoja de la deuda con «Día que toca pagar» y Ajustes con «Día en que te pagan»). El botón partido, en la app real: `f3-nombres-critica/430-dia-tester-propuesta-deudas.png`.

---

## 2. D1 · lo que cada deuda te cobra al mes

### D1-A · «Cuota»

**Qué cambia.** Todo pago fijo de una deuda se llama «cuota»: en el préstamo y también en la tarjeta. Una línea, una sola vez, en el paso 1: «En la tarjeta, la cuota es el pago mínimo del estado de cuenta». En Deudas la fila dice «cuota ₡30,000 · 0% · toca pagar el 1». El paso 5 suma «Las cuotas / Además de las cuotas / Tu pago a deudas al mes». 28 claves, 402 → 410 palabras.

**Tester:** es la que le quita el tropiezo real de la sesión («no entendió qué eran los mínimos», en Deudas y Tu plan). «Lo leo entero y lo entiendo entero.» Hoy «mín.» le suena a minuto. Le sobra el plural «las cuotas» cuando tiene una sola deuda, y «te cobra» (su cuñado no le cobra). La línea del estado de cuenta se la salta, no le estorba.

**Hija:** es su palabra: Credix «12 cuotas sin interés», Minicuotas, Tasa Cero «cuota mensual», Gollo «la cuota». Hoy lee «mínimo» siete veces en deudas que no tienen mínimo. Le hace un poco de ruido «cuota» en la tarjeta (el mínimo cambia cada mes, la cuota de Credix no), pero no la detiene. Dice que «cuota» deja la puerta abierta a un tipo «Compra a cuotas», que es lo que de verdad le falta.

**Crítico, qué se pierde:**
- **Un número con nombre equivocado:** `plan_snow` pasa a «su cuota de {min} pasa a {next}», pero `{min}` no es la cuota: es cuota + lo de más (medido: «su cuota de ₡58,000» cuando la cuota es ₡8,000). El texto de hoy («libera ₡58,000 al mes») es correcto. Arreglo: «y los {min} que le pagabas pasan a {next}». Lo confirmé en el código (`tgFree`, línea 1309).
- Con una deuda, el paso 2 dice «además de esas cuotas (₡30,000)» en plural; no existe `wz2_h_one` (confirmado: la clave no está). Hace falta.
- El paso 5 sigue diciendo «mínimo» en cada tarjeta (`wz5_min` existe y no está en la tabla): justo la mezcla que D1 quería quitar.
- «Cuota» para una tarjeta no es la palabra del estado de cuenta («pago mínimo»). Riesgo real pero acotado: el número es el suyo y lo reconoce.
- Contradice 6e9 A (aprobado y construido: «los préstamos dicen “cuota” y las tarjetas “mínimo”») y resuelve la decisión pendiente de 6e7 D sin la prueba con 5 personas que el spec pide.

**¿Mueve el diseño?** No. **Esfuerzo:** medio (28 claves + 3 que faltan + inglés con decisión propia: «cuota» en una tarjeta en inglés está mal).

**Mejor captura:** `f3-nombres/d1a-cuota/430-dia.png` (paso 1 con la línea de ayuda, paso 2 con «esas cuotas (₡435,500)», paso 5, Deudas con «cuota ₡30,000 · 0% · toca pagar el 1», hoja de la deuda con «Cuota del mes»).

### D1-B · «Mínimo»

**Qué cambia.** Lo mismo pero todo se llama «mínimo del mes», el préstamo también. Una línea en el paso 1: «En un préstamo, el mínimo es la cuota». 21 claves, 294 → 299 palabras.

**Tester:** «Me detengo. Yo pago ₡30,000 completos, no “lo mínimo”. ¿Me está diciendo que puedo pagar menos?» Es la única variante del frente que la deja igual que hoy. La línea que lo explica sale una sola vez, en un paso que ella no armó sola.

**Hija:** «Mínimo del mes» en un Credix, en Gollo, en Minicuotas: «eso no es un mínimo; no puedo pagar ni menos ni más». Con 5 deudas así lee la palabra cinco veces y las cinco piensa «no, es la cuota». Para las dos tarjetas sí calza.

**Crítico:** todo lo de D1-A (`plan_snow`, sin singular, paso 5 con «cuota» en préstamos) y además la palabra sigue siendo la que la tester no entendió. En una compra a cuotas «mínimo» dice algo falso (que se puede pagar menos). Y quedan dos nombres, no uno: ocho claves siguen con «mínimo» y `wz5_cuota` con «cuota». Riesgo alto para el objetivo del frente.

**¿Mueve el diseño?** No. **Esfuerzo:** medio.

**Mejor captura:** `f3-nombres/d1b-minimo/430-dia.png`.

---

## 3. D2 · las horas

### D2-A · «Horas de trabajo»

**Qué cambia.** La deuda se cuenta en «horas de trabajo» en todas partes. Debajo del número grande, la primera vez: «₡300,000, a ₡2,601 la hora de trabajo». El recorrido dice «Lo que debés, dividido entre lo que ganás por hora». Las horas que volvieron se llaman «Horas a casa». «De tu vida» desaparece (salvo dos claves que la propuesta olvidó). 14 claves, 142 → 140 palabras.

**Tester:** «Es la primera frase de las horas que entiendo sin ayuda.» Pero avisa: ella no trabaja por hora, vive de una renta, y el número le queda ajeno con cualquier nombre. Entre los dos, «de trabajo» le asusta menos. «Horas a casa» sigue siendo una figura que no se explica sola. El 173 no sabe de dónde sale.

**Hija:** «614 h · a ₡4,913 la hora de trabajo» lo entiende sin ayuda: «como tres meses y medio trabajando». Le da una idea concreta sin regañarla. «Horas a casa» la agarra después de ver una vez «trae horas de vuelta a casa».

**Crítico:** se pierde la voz de la casa desde v6 («horas de tu vida» rueda en el carrete, 6e y 6h). Eso es decisión tuya, no de medición. Quedan `hero_hours` («…horas de tu vida a casa», Progreso) y `achh_h8` con «de tu vida»; hay que sumarlas. No resuelve nada de la sesión: vos no contaste nada de las horas. Limpia 4 nombres → 2, y eso vale por la medición de m2, no por la tester. Los stickers 15–21 del prompt («8 HORAS», «1 SEMANA», «1 MES») calzan; ninguno está generado, no hay arte que rehacer. Riesgo bajo.

**¿Mueve el diseño?** No. **Esfuerzo:** chico (14 claves + 2 + inglés; spec 6e y 6h).

**Mejor captura:** `f3-nombres/d2a-horas-trabajo/430-dia.png`.

### D2-B · «Horas de tu vida»

**Qué cambia.** Lo mismo, pero se llama «horas de tu vida» en todas partes, incluidas las filas de Deudas («1,200 h de tu vida»). La línea de abajo dice «a ₡2,601 la hora que trabajás». «De trabajo» queda solo donde son literalmente horas trabajadas («una semana de trabajo (40 horas)»). 13 claves, 144 → 154 palabras.

**Tester:** «Leo “115 horas de tu vida” y me asusto: ¿de mi vida? ¿cuántas me quedan? A mi edad esa frase pesa distinto.» Y en Deudas la fila no trae la línea que lo explica. Prefiere A.

**Hija:** «Me pega como regaño. Yo ya me siento abrumada; leer “de tu vida” siete veces en Deudas me hace sentir peor, no más clara. Lo que quiero es que me digan qué hacer.» «Un mes de tu vida · 40 de 173 h» no le calza: es un mes de trabajo.

**Crítico:** la unidad depende de una línea que no está en todas partes (Deudas). En Progreso quedan «Un mes de tu vida» al lado de «Una semana de trabajo» (`ach_h40` no se toca): dos nombres para la misma escala, uno junto al otro. La carga emocional es suposición de dos agentes, no dato, pero va contra el spec §1 («No dice nada de tu valor»). Riesgo medio: no rompe nada, pierde claridad justo en Deudas, la pantalla que ella sí vio.

**¿Mueve el diseño?** No. **Esfuerzo:** chico.

**Mejor captura:** `f3-nombres/d2b-horas-vida/430-dia.png`.

---

## 4. D3 · cuál deuda va primero

Lo que comparten las dos: el paso se llama «Cuál va primero» y pregunta «¿Cuál deuda querés terminar primero?»; las dos opciones son «La más cara primero · la que más intereses cobra; pagás menos en total» y «La más pequeña primero · ves una deuda en cero antes»; una viene marcada SUGERIDO; el enlace dice «¿Cuál me conviene?» y abre una sola hoja con las dos; «camino», «Orden de ataque» y «Cómo pagar» desaparecen. Es la pantalla que vos más querés arreglar.

### D3-A · Sin apodos

**Qué cambia.** «Bola de nieve» y «avalancha» no aparecen en ningún lado. 20 claves, 353 → 338 palabras.

**Tester:** la pantalla donde más siente el cambio. «Tocaría la que dice SUGERIDO. Si tuviera duda, “¿Cuál me conviene?” es justo lo que me pregunto.» «La que más intereses cobra» le corrige sola lo que vos le contaste como «la más grande». Hoy la hoja abre con «BOLA DE NIEVE» y ella piensa en la deuda que crece, como en las noticias; «Orden de ataque» le suena a guerra. Lo único que la traba es «88 horas… una semana (40 horas)»: no es de nombres, es cómo está dicho. Con una sola deuda pregunta «¿primero de qué, si solo tengo una?».

**Hija:** «Es lo que quiero: una orden clara.» Reconoce lo que ella hizo por la descripción, no por el nombre. Buscó «bola de nieve» y no está; no la trabó, pero si alguien le dice «hacé la bola de nieve ahí», no la encuentra por el nombre.

**Crítico, qué se pierde:**
- **Es estructura, no texto.** `wz_snow_name` y `wz_aval_name` no son «claves sin uso»: son los botones que abren las hojas (`termBtn`, línea 1650) en Deudas («¿Qué es cada camino? [Bola de nieve] · [Avalancha]») y en cada tarjeta del paso 4, y el rótulo de cada hoja (línea 1661). Lo confirmé en el código. Para D3-A hay que convertir «¿Cuál me conviene?» en el botón, quitar los dos `termBtn`, quitar o renombrar el «¿Qué es?» de cada tarjeta y juntar dos hojas en una. Son cambios de interacción aprobados en 6e7 A y 6g. Los aprobás vos; no es gratis.
- En Deudas los dos botones del orden no llevan la línea explicativa: «cara» sigue sin explicarse hasta elegir o abrir la hoja. Igual que hoy.
- Se pierde buscar por nombre. Costo real pero pequeño.
- Gana en regla 7: desaparece la única línea de la app armada por pedazos con botones adentro.
- Con 1 deuda, 0 deudas o todo pagado, «Cuál va primero» sigue saliendo (lo vi en la captura del crítico con el caso de la tester). La propuesta lo manda al spec aparte; si no se construye junto, el nombre nuevo se lee igual de raro que el viejo.

**¿Mueve el diseño?** Sí: no tokens ni tamaños, pero sí qué se toca para abrir la ayuda, y una hoja en vez de dos. A 320 la tarjeta del paso 4 crece 20 px con la línea nueva; cabe. **Esfuerzo:** grande (20 claves + inglés + cambio de interacción + spec 6e7 A/C y 6g + el comportamiento con una deuda).

**Mejor captura:** `f3-nombres/d3a-sin-apodo/430-dia.png` (paso 4 con las dos tarjetas, la hoja «¿Cuál me conviene?» y la tarjeta «Cuál va primero» de Deudas).

### D3-B · El apodo una sola vez, dentro de la hoja

**Qué cambia.** Igual que A, más una línea gris al final de cada orden dentro de «¿Cuál me conviene?»: «A este orden le dicen «avalancha».» / «A este orden le dicen «bola de nieve».». Nunca en botones, títulos ni Deudas. 20 claves, 353 → 352 palabras.

**Tester:** en el paso 4 y en Deudas no cambia nada. Si llega hasta el final de la hoja (probablemente no: no sabía que las pantallas seguían), lee «bola de nieve» con el sentido de las noticias justo debajo de la opción que a veces le sugieren. «El daño es chiquito. Aun así, para mí A es más limpia.» Reconoce que su hija sí buscaría la palabra.

**Hija:** «Me tranquiliza: ah, esto es lo que yo hacía. Pero honestamente casi nunca llego ahí.» «No me quita nada y a alguien que viene con el nombre le ayuda; si no cuesta, que vaya.»

**Crítico:** lo mismo que D3-A (misma estructura), más una línea que solo sirve a quien ya trae el nombre y que la mayor leería con el sentido de la prensa tica (crhoy, La República y El Financiero usan «bola de nieve» como deuda que crece). Riesgo bajo respecto a A: no quita nada, agrega poco.

**¿Mueve el diseño?** Igual que A (misma estructura). **Esfuerzo:** grande (igual que A, más dos claves).

**Mejor captura:** `f3-nombres/d3b-con-apodo/430-dia.png` (la hoja con las dos líneas grises al final de cada orden).

---

## 5. Tabla

| Variante | Qué cambia | Tester | Hija | Se pierde (crítico) | Diseño | Esfuerzo |
|---|---|---|---|---|---|---|
| G0 base | dos «día de pago» separados, «anotar», «Ya pagué», «plan» solo cuando existe, «tu pago a deudas», «lo básico», «ahorro de emergencia», «gastos del año» | no se traba; «tu pago a deudas» le queda frío | la que menos le pide; lee dos veces «deudas… deudas» | botón «Cambiar mi pago a deudas» partido a 430 y 320; recibo y Tu plata partidos a 320; +20 px por fila a 320 con nombres largos; 8 claves viejas quedan | una etiqueta no cabe en su botón | medio |
| D1-A cuota | todo pago fijo es «cuota», tarjeta incluida, con una línea de ayuda | le quita el tropiezo de la sesión | su palabra (Credix, Gollo, Minicuotas) | `plan_snow` llama «cuota» a cuota + lo de más; sin singular; paso 5 sigue con «mínimo»; contradice 6e9 A | no | medio |
| D1-B mínimo | todo es «mínimo del mes», préstamo incluido | la deja igual que hoy | «no es un mínimo, es la cuota», cinco veces | todo lo de D1-A; falso en compras a cuotas; quedan dos nombres | no | medio |
| D2-A trabajo | «horas de trabajo» y «horas a casa»; la cuenta explicada debajo del número | entiende la cuenta; el número le queda ajeno igual | concreto, sin regaño | voz de la casa; 2 claves con «de tu vida» quedan; no era de la sesión | no | chico |
| D2-B vida | «horas de tu vida» en todas partes | la asusta a su edad; en Deudas sin explicación | la abruma más | Deudas sin la línea; «mes de tu vida» junto a «semana de trabajo» | no | chico |
| D3-A sin apodos | «¿Cuál deuda querés terminar primero?», dos opciones con su línea, «¿Cuál me conviene?»; sin bola de nieve ni avalancha | la que más le cambia; nada que no entienda | la orden clara que quiere; no encuentra su palabra | es estructura: los apodos son botones y rótulos de hoja; dos hojas → una; contradice 6e7 A/C y 6g | sí (interacción, no tokens) | grande |
| D3-B apodo escondido | igual que A + una línea gris al final de cada orden en la hoja | le sobra; «daño chiquito» | le da igual, si no cuesta que vaya | lo de A + «bola de nieve» con el sentido de la prensa | igual que A | grande |

**Palabras en total:** entre −4 y +25 según la combinación. Este frente no recorta texto; eso es de otro frente.

**¿Los dos perfiles prefieren cosas distintas?** No. Las dos eligen G0 + D1-A + D2-A + D3-A, y por las mismas razones: «cuota» es la palabra de las dos (la mamá con su cuñado, la hija con Credix); «de tu vida» les pesa a las dos por motivos distintos (edad, agobio); las dos quieren que la pantalla de elegir diga qué hacer sin apodos. La única diferencia: D3-B. La hija lo aceptaría porque no estorba y alguien que viene de un video encuentra su palabra; la mamá prefiere sin, porque para ella «bola de nieve» es la deuda que crece. Es una línea gris al final de una hoja: ninguna de las dos la va a leer, según ellas mismas.

---

## 6. Lo que hay que resolver antes de que esto llegue al spec (viene del crítico, lo confirmé)

1. `plan_snow`: «y los {min} que le pagabas pasan a {next}», no «su cuota de {min}». Hoy el número es correcto y el nombre nuevo lo haría parecer incorrecto.
2. `wz2_h_one` (no existe) para una sola deuda; `plan_budget_min` y `wz5_row_mins` en singular cuando hay una.
3. `wz5_min`, `wz5_cuota`, `wz5_cuota_more` dentro de las tablas de D1: hoy el paso 5 mezcla los dos nombres.
4. `change_budget`: «Cambiar mi pago» (como hoy) y la hoja titulada «Tu pago a deudas», o aceptar el botón de dos líneas. Lo decidís vos.
5. `brk_fund`: «Ahorro» en el recibo (lista corta) o la fila más alta a 320.
6. Las 8 claves que quedan con nombres viejos (G0 y D2), y un nombre para «lo que te llega» (salario, renta, pensión).
7. D3: escribir el cambio de interacción completo (qué se toca, una hoja) para que apruebes eso, no «dos claves».
8. El inglés, con su propia decisión para «cuota» (en inglés, tarjeta = «minimum payment»; «installment» está mal).
9. Comportamiento aparte, mismo spec: con una sola deuda no mostrar «Cuál va primero».
10. Probar con 5 personas las tres palabras sin fuente escrita: «toca pagar el 15», «cuota» en tarjeta y «cuando te pagan». Es lo que 6e7 D ya pedía.

---

## 7. Recomendación (separada; podés ignorarla)

**G0 + D1-A (cuota) + D2-A (horas de trabajo) + D3-A (sin apodos)**, con los 10 arreglos de arriba antes del spec. **Confianza: media.**

Por qué:
- **D1-A** es la única pieza de todo el frente que quita una palabra en la que la tester se trabó de verdad, en las dos pantallas donde la vio. Es la palabra de los bancos ticos para préstamos, tasa cero y minicuotas, y es la de la hija, que es el perfil óptimo. El costo (la tarjeta dice «pago mínimo» en el estado de cuenta) se cubre con la línea del paso 1 y con que el número es el suyo. **Alta** en esta pieza.
- **D3-A** es la pantalla que vos más querés arreglar. Las dos personas dicen que con «¿Cuál deuda querés terminar primero?» y dos opciones con su línea saben qué tocar sin abrir nada. Lo que baja mi confianza: cuesta más de lo que la propuesta dijo (interacción, una hoja, spec 6e7 A y 6g). Si no querés mover eso ahora, la alternativa barata es dejar los apodos como botones pero cambiar todo lo demás de D3; no la maquetó nadie. **Media.**
- **G0** son arreglos que se entienden sin explicación y nadie objetó, con un botón que hay que acortar. **Alta**, condicionada al punto 4.
- **D2-A** por descarte: ninguna de las dos variantes resuelve algo de la sesión, y «de tu vida» pesa a los dos perfiles según los agentes (suposición, no dato). Es donde más pesa tu voz: si querés conservar «horas de tu vida» como frase de marca, dejala en la bienvenida y en el carrete de Progreso y usá «de trabajo» donde va sola (filas de Deudas). Eso sería una tercera opción que nadie maquetó. **Baja-media**: la decisión es de voz, no de claridad.
- **D3-B en vez de D3-A**: si querés darle su palabra a quien viene de un video, la línea gris al final de la hoja no le hace daño a nadie que no llegue ahí. Yo la dejaría fuera por la lectura tica de «bola de nieve» (deuda que crece), pero es la diferencia más chica de todo el frente.

Lo que no cambia con ninguna elección: la tester va a seguir sin saber que la pantalla sigue, sin ver «Saltar», con «muchas cajas» y letra pequeña, y con una pregunta de salario que no es para ella. Eso son los frentes de letra, primer uso y una cosa por pantalla. Este frente solo hace que, cuando ella lea, la misma cosa se llame igual en todas partes.

---

## Cómo llegué aquí

- **Qué supuse.** Que «intuitivo» se mide como los tres informes lo midieron: entender sin leer dos veces y sin tocar «¿Qué es?». Que la opinión de dos agentes haciendo de personas vale como pista, no como dato; por eso donde los dos coinciden con el relato de la sesión (mínimos, plan, elegir camino) lo pesé como fuerte, y donde solo coinciden entre ellos (lo emocional de «de tu vida») lo marqué como suposición.
- **Qué pesé más.** Lo que el crítico midió en la app real por encima de las maquetas (el botón partido, los apodos como botones, `plan_snow`): lo verifiqué yo en el código y en el diccionario, y todo lo que dijo se sostiene. Lo que calza con lo que vos contaste de la sesión por encima de lo que solo suena mejor. Las capturas a 430 (su teléfono) por encima de las de 320.
- **Qué comprobé por mi cuenta.** Que las 198 claves propuestas existen en `app/index.html` y su «antes» coincide; que ningún texto propuesto tiene inglés, placeholders distintos a los de hoy ni pedazos; que `wz2_h_one` no existe; que las 8 claves viejas siguen ahí; que `termBtn` pinta los apodos como botones. No corrí las pruebas de la app: no cambié nada.
- **Dónde tengo dudas.** «Cuota» en una tarjeta lo juzgo por el estado de cuenta de BAC y por dos agentes, no por personas reales. La carga de «horas de tu vida» es plausible, no observada. Las alturas son de Chromium con otra letra; en iPhone «Cambiar mi pago a deudas» puede partirse distinto, pero 24 letras en 168 px a 16 px no caben en ninguna letra. No maqueté las dos terceras opciones que menciono (D3 con apodos como botones pero el resto nuevo; D2 mixta): son ideas, no propuestas.
- **Sesgos posibles.** Soy el mismo modelo que escribió la propuesta, las dos personas y la crítica: tiendo a estar de acuerdo con la combinación que todos eligieron. Para compensar, puse la confianza en media y no en alta, separé lo observado de lo supuesto en cada perfil, y dejé claro que D3-A cuesta más de lo que la propuesta dijo. También vengo de la línea que escribió «horas de tu vida»: puede que por eso te ofrezca conservarla en la bienvenida.
