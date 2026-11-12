# Verificación de M4 · Nivel de lectura (v7.50, solo español)

Verificador independiente. 2026-09-30, reloj fijo. No toqué el repo ni el informe de M4. Mis scripts y datos están en `simplificar/v4-verif-m4/`.

Todo se compara contra la única observación real: `00-sesion-beta-tester.md`.

## Veredicto corto

**Confiable, con correcciones.** Los números de la fórmula se reproducen exactos. Lo que falla está en los términos «sin explicar» (M4 dijo «en ninguna parte» en dos casos que sí se explican) y en unos cuantos conteos chicos.

- Con mi propio contador de sílabas, mi propio corte de frases y mi propia extracción del diccionario saco **lo mismo que M4**: 777 claves, 1.013 frases, 6.351 palabras, 11.488 sílabas, Szigriszt **87,9**, Fernández Huerta **91,9**. En las 103 pantallas (con el texto que capturó M4), mi índice y el de M4 no difieren en nada (0,0).
- Las 20 frases que recalculé a mano dan **las mismas palabras y sílabas** que M4. Solo cambian si los números se leen en voz alta («₡41,292» = «cuarenta y un mil doscientos noventa y dos colones»). Así, 9 de 20 frases se mueven entre −18 y +6 puntos.
- De los 24 términos, M4 dijo **2 explicados, 5 a medias y 17 no**. Yo cuento **4, 6 y 14**. Además, «plan» y «póliza» sí se explican en otra parte: M4 dijo que en ninguna.
- La conclusión principal de M4 queda en pie: **la fórmula dice «fácil» y la tester igual se trabó**. Con números leídos en voz alta, ninguna pantalla baja de 60 y la mediana pasa de 89,9 a 86,5.

## 1. Cómo verifiqué (sin reusar lo de M4)

- **Diccionario:** saqué `I18N.es` yo mismo con node (líneas 383–1088, sin la línea `WEBP`). Salen 779 claves, idénticas a las de M4.
- **Sílabas:** escribí un contador con otro método (marca vocal/consonante y reglas de la RAE: hiato, diptongo, «h» intercalada, «u» muda, «y» final). Lo probé con 59 palabras de control («cooperativa» 6, «desahucio» 3, «averigüé» 4, «búho» 2) y acierta las 59. Contra el de M4, en las 5.958 palabras con letras del diccionario **no hay ni una diferencia**.
- **Frases:** mi propio corte (también corta cuando viene una comilla después del punto). Salen las mismas 1.013 frases.
- **Pantallas:** hice mi propia captura con Playwright: 38 pantallas de la persona nueva y del ejemplo, 390×844, es-CR, reloj fijo, 0 errores de consola. M4 mide la letra por bloque; yo la mido **por pedazo de texto**. Mis índices por pantalla calzan con los de M4 (pregunta 2: 98,6 = 98,6; pregunta 3: 97,6 = 97,6; Hoy: 86,8 = 86,8). En las hojas «¿Qué es?» hay una diferencia de ~2 puntos que explico en la sección 3.
- **Dos formas de contar números:** **A** es igual que M4 (un monto o un `{marcador}` vale 1 palabra de 2 sílabas). **B** es como se lee en voz alta: marcador lleno con el valor que salió en pantalla, números en palabras, «%» = «por ciento», «₡» = «colones», «Homecoming» con 3 sílabas.

## 2. Recuento de 20 frases

Diez son las primeras de la Tabla D de M4 («las más difíciles»). Diez son al azar entre las 828 frases de 3 o más palabras (semilla 20260930). Szigriszt de una frase = 206,835 − 62,3 × sílabas/palabras − palabras.

| # | Clave | Frase (inicio) | M4: pal · síl · índice | Yo, A | Yo, B (leído) |
|---:|---|---|---|---|---|
| 1 | `sy_pair_b` | «En el otro teléfono, abrí Homecoming…» | 26 · 53 · **53,8** | 26 · 53 · 53,8 | 26 · 51 · **58,6** |
| 2 | `cmp_aval_saves` | «Si pagás primero la más cara, pagás {diff}…» | 15 · 28 · **75,5** | 15 · 28 · 75,5 | 23 · 44 · **64,7** |
| 3 | `tip05` | «El tope legal de intereses… 36,48 %…» | 19 · 34 · **76,4** | 19 · 34 · 76,4 | 33 · 57 · **66,2** |
| 4 | `plan_aval` | «Primero {name}, la más cara ({apr}% al año)…» | 18 · 31 · **81,5** | 18 · 31 · 81,5 | 23 · 38 · 80,9 |
| 5 | `sheet_rule` | «Cómo sugiero: si pagar primero la más cara…» | 27 · 52 · **59,8** | 27 · 52 · 59,8 | 27 · 53 · 57,5 |
| 6 | `demo_cards_b` | «Una tarjeta grande al 36 %…» | 17 · 35 · **61,6** | 17 · 35 · 61,6 | 21 · 40 · **67,2** |
| 7 | `tip38` | «Si dejás una empresa privada antes de diciembre…» | 17 · 35 · 61,6 | igual | igual |
| 8 | `tip26` | «En empresa privada, al aguinaldo no se le rebajan cargas sociales.» | 11 · 23 · 65,6 | igual | igual |
| 9 | `cmp_snow_saves` | «Si pagás primero la más pequeña, pagás {diff}…» | 15 · 29 · **71,4** | 15 · 29 · 71,4 | 23 · 45 · **61,9** |
| 10 | `demo_house_b` | «Deudas grandes con pólizas y un microcrédito al 51,5 %.» | 9 · 18 · 73,2 | 9 · 18 · 73,2 | 15 · 29 · 71,4 |
| 11 | `yv_eb` | «Gasto del año» | 3 · 5 · 100,0 | igual | igual |
| 12 | `tip36` | «Ahora podés descansar un rato de pensar en plata.» | 9 · 17 · 80,2 | igual | igual |
| 13 | `agui_amount` | «Monto del aguinaldo» | 3 · 7 · 58,5 | igual | igual |
| 14 | `wi_surprise_part` | «Los otros {rest} salen del pago a deudas…» | 14 · 23 · **90,5** | 14 · 23 · 90,5 | 17 · 32 · **72,6** |
| 15 | `wz5_month_diff` | «Este mes pagás {amount}, porque ya anotaste…» | 12 · 22 · **80,6** | 12 · 22 · 80,6 | 15 · 29 · **71,4** |
| 16 | `sh_budget_total` | «En total: {budget} al mes.» | 5 · 7 · **114,6** | 5 · 7 · 114,6 | 7 · 12 · **93,0** |
| 17 | `currency_hint` | «Solo cambia el símbolo.» | 4 · 8 · 78,2 | igual | igual |
| 18 | `dh_cost_ins` | «Intereses y pólizas» | 3 · 8 · 37,7 | igual | igual |
| 19 | `ms_all` | «Alcanzaste todos los logros visibles.» | 5 · 12 · 52,3 | igual | igual |
| 20 | `wi_surprise_amt` | «Monto del gasto» | 3 · 5 · 100,0 | igual | igual |

**Qué sale de esto:**
- **M4 tiene razón en las sílabas y en las palabras: 20 de 20 iguales.** Revisé a ojo la partición palabra por palabra (`recuento20.json`): «a-ho-rra» 3, «fa-mi-liar» 3, «mi-cro-cré-di-to» 5, «so-cia-les» 3.
- Las diferencias salen **solo de los números**. Leídos en voz alta, 9 frases cambian y 5 cambian de franja INFLESZ: `sy_pair_b` pasa de «algo difícil» a «normal»; `cmp_aval_saves` y `cmp_snow_saves` pasan de «bastante fácil» a «normal»; `demo_cards_b` pasa de «normal» a «bastante fácil»; `wi_surprise_part` y `wz5_month_diff` pasan de «muy fácil» a «bastante fácil».
- En frases de 3 palabras el número no dice nada: «Intereses y pólizas» da 37,7 («muy difícil») y «Gasto del año» da 100. M4 ya lo advierte.
- **De las 10 «más difíciles», 7 no se ven en las 103 pantallas.** Son 3 consejos que rotan (1 día de cada 56), 2 frases de comparar caminos, la de conectar otro teléfono y la de «Tu plan» con avalancha. Las que sí se ven son `sheet_rule`, `demo_cards_b` y `demo_house_b`. Además, la muestra al azar trajo `ms_all`, una clave que la app nunca usa (sección 3).

## 3. ¿Contó cosas que la persona nunca ve?

**Claves sin uso: sí las contó.** M4 mide las 777 claves, incluidas las muertas. Revisé la lista de R6-07 y **tiene dos errores**:
- `th_auto` **sí se usa**. Ajustes arma el tema con `['auto','light','dark']` y en pantalla se ve «Auto».
- `sav_hero` **no se usa** y R6-07 no la lista. En el código solo aparece `sav_hero_zero`.
- Quedan **26 sin uso**, igual que dice R6-07, pero con otra lista: las 25 buenas de R6-07 más `sav_hero`. Aparte hay 2 claves que solo lee el lector de pantalla y no se ven: `ach_zoom_aria` y `ach_zoom_aria_empty`.

**Cuánto cambia si se sacan** (diccionario, mi recuento):

| | M4 (todo) | Sin las 26 muertas | Sin muertas ni solo-lector |
|---|---:|---:|---:|
| Claves | 777 | 751 | 749 |
| Frases | 1.013 | 980 | 978 |
| Palabras | 6.351 | 6.157 | 6.146 |
| Szigriszt / F. Huerta | 87,9 / 91,9 | 87,8 / 91,8 | 87,8 / 91,8 |
| Frases de más de 15 / 20 / 25 palabras | 52 / 10 / 4 | **51** / 10 / 4 | 51 / 10 / 4 |
| Empiezan con «Si» / con paréntesis | 43 / 39 | 43 / 39 | 43 / 39 |

La frase que sobra entre las de más de 15 palabras es `hero_free` («Después de eso, de lo básico y de tu ahorro, te quedan {free} libres…», 20 palabras). M4 la tiene en la Tabla L (#15) y en la Tabla M, y **nadie la ve**. También cambian los conteos de términos: «plan» baja de 43 a **40** (`step_plan_under`, `ns_plan_empty` y `hero_gap` están muertas), «intereses» de 43 a **42** y «gastos básicos / lo básico» de 37 a **32**.

**En pantalla, 5 claves muertas quedaron como autoras de texto que sí sale.** El texto se ve, pero lo pone otra clave. «Todas mis deudas queda en cero en unos 10 meses.» aparece como `ns_plan_b`, pero la pone `plan_one`. Lo mismo pasa con `brk_ess`, `brk_yearly`, `months_short` y `month_one`. No cambia ningún conteo por pantalla; sí ensucia la cifra de «435 claves que salieron».

**HTML: no lo contó como palabras.** El diccionario solo trae `<strong>`, `</strong>`, `<span class=warn>` y `</span>`, y la limpieza de M4 los quita todos. Ninguna etiqueta queda pegada entre dos letras.

**Marcadores `{x}`: sí los contó, a propósito.** Son 314, cada uno como 1 palabra de 2 sílabas. M4 lo dice en su informe. Sin contarlos: Szigriszt **88,8**; más de 15 palabras **48**; más de 25 **3**. En pantalla el marcador se llena («Tarjeta BAC», «marzo de 2027»), así que contarlo se acerca más a lo que la persona lee. La decisión de M4 es razonable y no cambia ninguna conclusión.

Sí hay una fuga de marcadores en los datos. En `tablas.json`, las «palabras poco frecuentes» son **45**, y 19 de ellas son nombres de marcadores («amount», «months», «interest», «payday»…). El informe dice **26**, que es 45 − 19: el informe está bien y el archivo de datos no.

**Una frase «larga» que en realidad son dos.** En las hojas «¿Qué es?», M4 juntó el texto por bloque y perdió el salto de línea. «A favor: ves una deuda en cero pronto.» y «En contra: puede costar un poco más de intereses.» quedaron como una sola frase de 16 palabras («…pronto.En contra…»). En la app son dos líneas: el código pone `<br>` entre ellas. Lo mismo pasó con «A favor: pagás menos intereses.» y «En contra: la primera puede tardar más en caer.». Por eso mi índice de esas hojas da ~2 puntos más que el de M4 (84,3 contra 82,4).

## 4. Términos marcados «sin explicar»: busqué la explicación en toda la app

Persona nueva, mismo orden que M4. Primera aparición confirmada con mi captura, con la letra medida por pedazo de texto.

| Término | 1.ª vez | M4 | Yo | Lo que encontré |
|---|---|---|---|---|
| plan | Bienvenida «Tu ritmo. Tu plan.» | No · «en ninguna parte» | No | **Sí se explica después**, en el recorrido (15 px): Hoy 4/4 «Tu plan está en Deudas» + «En «Deudas» ves a cuál le toca primero y cuándo terminás.»; Deudas 1/2 «Tu plan» + «Cuánto pagás al mes y el mes en que terminás, si seguís así.». Llega tarde, y en el recorrido que la tester no entendió. **M4 se equivoca en «en ninguna parte».** |
| intereses | Progreso «Los intereses y las pólizas no cuentan.» (13 px) | No · «en ninguna parte» | No | Ninguna frase dice qué son: M4 tiene razón. Sí hay un ejemplo en la hoja Avalancha: «Por cada ₡1,000 que debés, la tarjeta cobra el doble.»; y el consejo 23, que rota. |
| gastos básicos | Tus horas (13 px) | No | No | Igual que M4: en Hoy, «Alquiler, comida, recibos y transporte.» |
| mínimo | Deudas «…justo los mínimos.» (15 px) y «mín.» en la fila (13 px) | No | No | Igual que M4. En Armá tu plan paso 1 hay **dos** frases a 13 px: «Tarjeta: el banco te pide un pago mínimo cada mes. Préstamo: pagás una cuota fija.» y «Lo menos que el banco te pide pagar este mes.» |
| respaldo | Ajustes | A medias | A medias | = |
| % | Tus horas «tasa de 20 % al año» (13 px) | No · «—» | No | Ejemplo en la hoja Avalancha (15 px): «tarjeta al 36 % y préstamo al 18 %. Por cada ₡1,000 que debés, la tarjeta cobra el doble.» |
| tasa | Tus horas (13 px) | No | No | = (hoja Avalancha) |
| más cara | Deudas «La más cara primero» (14 px) | No | **Sí, a un toque** | Justo debajo, «¿Qué es cada camino? Bola de nieve · Avalancha» (13 px) abre una hoja titulada «La más cara primero»: «la de tasa más alta: la que cobra más intereses por cada colón». **Es el mismo toque que M4 cuenta como «Sí» para avalancha.** También lo dice Deudas → Tu plan cuando se elige ese camino: «Primero {name}, la más cara ({apr}% al año): la que cobra más intereses por cada colón que debés.» |
| extra | Hoy | A medias | A medias | = |
| aguinaldo | Tu plata (consejo) | No | No | = |
| póliza | Progreso (13 px) | No · «en ninguna parte» | No | **Sí se explica**: Armá tu plan paso 1, al tocar «Préstamo»: «Pólizas al mes (opcional)» + «Seguros o cargos que vienen dentro de la cuota. No bajan la deuda.» (13 px). También el consejo 1: «Los intereses y las pólizas no bajan tu deuda.» **M4 se equivoca.** |
| código / clave | Ajustes | No | No | = |
| saldo | Tus horas «Tu saldo es información.» (15 px) | No | No | M4 dice que Armá tu plan solo dice dónde encontrarlo. Pero la pregunta es «¿Cuánto debés hoy?» y la pista dice que aparece como «saldo actual» o «saldo total». Eso sí dice qué es, a medias. |
| salario neto | Pregunta 3 | A medias | A medias | = |
| cuota | Armá tu plan paso 1 | A medias | A medias | = |
| horas | Tus horas | A medias | A medias | = |
| imprevistos | Tu plata «Apartá para imprevistos» | No | No | = |
| colchón | Progreso «Tu colchón» (12 px) | No · «—» | **Sí, misma pantalla** | Debajo: «Primer colchón» + «Guardaste tu primer ahorro de emergencia.»; «Un mes de colchón» + «Tu ahorro cubre un mes de lo básico.» |
| sticker / logro | Progreso, consejo | Sí | Sí | = |
| clave de rescate | Conectar otro teléfono | No | No | = |
| avalancha / bola de nieve | Deudas | Sí, a un toque | Sí, a un toque | = |
| tope / máximo legal | (consejos) | No · «—» | **A medias** | «Máximo legal» se explica donde aparece, al marcar «No la sé»: «Usamos 36.48 %, el máximo que permite la ley en Costa Rica.» (13 px). «Tope legal» sale solo en consejos, sin explicar. |
| capital | Consejo | No | No | = |
| CSV / exportar | Ajustes | No | No | = |

**Resultado:**
- M4 dijo **2 · 5 · 17**. Yo cuento **4 · 6 · 14**. Las diferencias son «más cara», «colchón» y «máximo legal».
- «En ninguna parte» es falso para **plan** y **póliza**. «—» (ninguna explicación) es falso para **colchón** y **máximo legal**. Para **%** hay un ejemplo.
- Lo que M4 sí acierta y pesa más: **los cinco términos que más se repiten (plan, intereses, gastos básicos, mínimos, tasa) no se explican donde aparecen por primera vez.** Cuando la explicación existe, llega después, casi siempre a 13 px o dentro del recorrido.

## 5. Los 10 hallazgos de M4, uno por uno

| # | M4 dijo | Yo medí | Quién tiene razón |
|---:|---|---|---|
| 1 | 87,9 / 91,9; ninguna de las 103 baja de 60; las pantallas de la tester «dan 87–99»; control 15,4 | 87,9 / 91,9 y 0 bajo 60, iguales. Con números leídos: 0 bajo 60, mediana 86,5, 17 bajo 80 (M4: 11). Las pantallas de la tester van de **71,1 a 105,4**: pregunta 1 71,1; Armá tu plan 73,9–98,7; recorridos 78,0–105,4. No encontré el texto del contrato de control; uno mío de 72 palabras da −18,3. | M4 en la fórmula. **El rango «87–99» está mal**: M4 dejó fuera la pregunta 1, donde la tester se confundió, y Armá tu plan. La conclusión no cambia: todas dan «bastante fácil» o «muy fácil». |
| 2 | 7,3 y 6,4 palabras; diccionario 52 / 10 / 4; pantalla 20 de más de 15 y 2 de más de 25; la más larga, 27 (13 px) | 7,31 y 6,42; 52 / 10 / 4 (51 sin claves muertas); en pantalla **19** de más de 15 (una era dos frases pegadas), 2 de más de 25; `sheet_rule` 27 palabras a 13 px, confirmado | M4, salvo 20 → **19** |
| 3 | 12 de 20 a 13 px; 225 de 570 (39 %) bajo 14 px | **12 de 19** a 13 px. 225 de 570 = 39,5 %, igual. Las 10 largas que capturé yo también dan 13 px. | M4, con 20 → 19 |
| 4 | Términos 2 / 5 / 17; «plan» 43 veces y nunca definido; «intereses» 43; «mínimos» 27, explicado en Armá tu plan a 13 px; «tasa» y «saldo» desde Tus horas | **4 / 6 / 14**. «plan» 40 veces en claves que se usan (10 dentro de nombres como «Armá tu plan»), 37 pantallas; se define en 2 pasos del recorrido. «intereses» **42**, sin definición. «mínimos» 27 y 13 px, confirmado. «tasa» 13 px y «saldo» 15 px en Tus horas, confirmado. | Yo en los conteos de términos; M4 en lo de «la primera vez» |
| 5 | wordfreq 26 raras; 4+ sílabas 3,6 % (228); «intereses» 40 | 228 (3,59 %), 99 distintas, «intereses» 40: igual. Las raras dan de 23 a 42 según cómo se traten las formas verbales («anotaste», «recordármelos»). | M4 (el 26 depende del filtro) |
| 6 | «Si…» 43 / 19 (11 a 13 px); pregunta 3 con tres «Si» en una pista de **34** palabras; paréntesis 39 / 25; dos ideas 69 / 33 | 43 / 19 / 11 y 39 / 25, iguales. La pista de los tres «Si» (`sal_hint`, 13 px) tiene **30** palabras. Las otras 36 de la pantalla son: la pregunta (5), la pista del salario (22: «Tu salario neto…» 12 + «Con esto sabemos…» 10) y rótulos (9). Dos ideas: repetí la regla de M4 y da lo mismo, pero la regla no la validé. | M4, salvo 34 → **30** |
| 7 | 4 nombres del ahorro: 13 / 6 / 7 / «Tu ahorro» 21; «apartá» 19; 11 de 39 | 13 / 6 / 7 y 19, iguales. El 21 cuenta «tu / mi / el / al / del ahorro»; solo «tu ahorro» sale en **18** pantallas. 11 de 39, igual. Además, «colchón» se explica en la misma pantalla. | M4, con la etiqueta del 21 corregida |
| 8 | Etiqueta «minimos» 17 de 39 (20–72 años); «letra» 7 de 39 (56–72); «mínimos» no está en las 3 preguntas ni en 60 versiones | 17, 20–72, promedio 45,8; 7, 56–72, 62,6: iguales. Pero la etiqueta «minimos» junta **tres cosas** de una línea del prototipo, «Sale de tu plan: mínimos ₡435,500 + ₡84,500 más». Citan «mínimo» 3 personas, «plan» 4 y «más» 5. «Mínimo» no está en las 3 preguntas en **ninguna de las 84 versiones** de `index.html` en git, ni en inglés. | M4 en los números. El hallazgo, resumido, exagera «mínimos». |
| 9 | Números: 17 % en Progreso con ejemplo y en deuda por deuda; 15 % en Deudas; 12–15 % en Hoy; Progreso 395–432 palabras en 72–76 frases | Iguales: 17,2 %, 17,5 %, 15,2 %, 12,1–14,6 %. Pero se queda corto: la hoja de una deuda llega a **29,7 %**, Progreso con los otros ejemplos 18,8–21,5 % y Deudas de la persona nueva 7,4 %. Las 72–76 son frases de 3 o más palabras; contando rótulos son 122–150. | M4, incompleto |
| 10 | 4 nombres para 2 caminos; «más cara» solo se aclara en «¿Qué es?», hoja de 120–131 palabras | 4 nombres, sí, y ya en la pantalla Deudas. Las hojas tienen **119–129** palabras (tabla del propio M4); 131 es la pantalla de elegir camino. «Más cara» también se aclara en Deudas → Tu plan al elegir ese camino (`plan_aval`). | M4 en lo de los nombres; el rango y el «solo» están mal |

Otro error del cuerpo del informe de M4, que no está entre los 10 hallazgos: dice «Paso 4: 131–147 palabras». Su propia tabla da **117–131**; el 147 no aparece en ninguna parte.

## 6. Contra la tester

- **Lo que se sostiene:** la fórmula no explica lo que le pasó. Las pantallas donde se trabó salen «bastante fácil» o «muy fácil» con cualquier forma de contar. Lo que la trabó calza con lo contable: términos que se usan antes de explicarse, letra de 13 px justo en las frases largas y cuatro nombres para dos caminos.
- **Lo que se ajusta:** varias explicaciones sí existen, pero **llegan tarde o escondidas**: «plan» en el recorrido, «póliza» y «mínimo» en Armá tu plan a 13 px, «más cara» a un toque en letra de 13 px. La tester no entendió el recorrido ni Armá tu plan: justo los lugares donde están esas explicaciones.
- **Lo que no se puede cerrar:** en ninguna versión de la app «mínimo» aparece en las 3 preguntas. Si ella lo leyó, fue en Deudas («justo los mínimos», 15 px; «mín.», 13 px) o después. Es un relato de memoria, sin grabación.

## 7. Archivos (en `simplificar/v4-verif-m4/`)

- `es.json`, `es.txt`: el diccionario sacado por mí.
- `silabas_v.py`: mi contador de sílabas, con 59 palabras de control. `silabas_m4_copia.py`: copia de las funciones de M4, solo para comparar; no corrí `lectura.py`.
- `recuento20.py` → `recuento20.json`: las 20 frases, con la partición palabra por palabra en A y en B.
- `diccionario_v.py` → `diccionario_v.json`: resumen del diccionario con y sin claves muertas y marcadores.
- `captura_v.py` → `captura_v.json`: mi captura (38 pantallas, letra por pedazo de texto). `pantallas_v.py` → `pantallas_v.json`: índices de esas pantallas.
- `pantallas103_v.py` → `pantallas103_v.json`: las 103 pantallas de M4 recalculadas con mi contador.
- `historia_preguntas.txt`: textos de las 3 preguntas en las 84 versiones de `index.html`.

## Cómo llegué aquí

- **Qué supuse.** Que «explicado» quiere decir que alguna frase dice qué es la cosa, no solo dónde encontrarla. Que «a un toque» cuenta igual para «más cara» que para «avalancha», porque abren la misma hoja. Para leer los números en voz alta usé valores de ejemplo («₡41,292», «14 horas», «Tarjeta BAC») cuando la frase no salió en pantalla. Otro valor mueve el índice unos puntos, no la franja.
- **Qué pesé más.** Reproducir los números de M4 con herramientas mías antes de opinar, y buscar cada explicación en el diccionario completo y en pantalla antes de darle la razón o quitársela. Por encima de todo, lo que vivió la tester: por eso marco que las explicaciones que sí existen están donde ella se perdió.
- **Dudas.** (1) Mi contador de sílabas usa reglas, como el de M4; coinciden en todo, así que un error de fondo compartido (palabras en inglés, siglas) no lo detectaría. Lo revisé a mano en las 20 frases. (2) «Colchón = Sí» y «saldo = a medias» son criterio mío; otra persona podría ponerlos un escalón más abajo. (3) No encontré el párrafo de contrato de M4 (15,4); no lo pude repetir. (4) El detector de «dos ideas» lo repetí con la misma regla de M4, así que el 69 / 33 solo quedó comprobado como cuenta, no como medida. (5) Mi captura cubre 38 pantallas, no 103. Para las 103 usé el texto que capturó M4 y recalculé la cuenta.
- **Sesgos posibles.** Soy el mismo tipo de modelo que M4: puedo pasar por alto lo mismo que él. Leo español escrito estándar, no como una persona mayor con préstamos informales. Y como verificador tiendo a buscar errores: por eso separé lo que cambia la conclusión (casi nada) de lo que solo corrige un número.
