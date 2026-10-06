# Escéptico · E (tres direcciones de interfaz)

Fecha: 2026-10-06. Revisé `E-direcciones.md` en la versión del commit `a87ef93` (el informe cambió mientras lo revisaba: E3 terminó y el autor agregó sus pruebas). Contrasté cada [V] con las notas, el código de las copias, las capturas y mis propias corridas. No toqué el repo ni las copias: mis scripts y salidas están en el scratchpad, en `esc-E/` (no en git).

Lo que corrí:
- `verificar-maq.py` y `medir-maq.py E1 E2 E3`, y `--romper`.
- Mis medidas en Chromium (`esc-E/medir-esc.py`, `palabras.py`): tamaños calculados, alto de página, dónde empieza la primera deuda, «Ya pagué» a 320 × 568, qué texto tapa «Más abajo» y cuántas palabras hay en la primera pantalla.
- Las pruebas del repo del commit de la copia (`e6f8b37`, v7.55) contra la base, E1, E2 y E3, en el mismo contenedor: `botonestest`, `margenestest`, `v725test`, `v727test`, `v729test`, `v734test`, `invariantes`, `journey`, `cuotastest`, `hoytest` y `achtest` (base, E1 y E2), `iniciotest` y `qtest` (E1), y los casos `r7-08` y `r2-04` de `v751`. Salidas en `esc-E/salida/`.
- Los scripts de `maquetas/E1` y `maquetas/E2` sobre una copia limpia de la v7.55, para ver si reproducen las maquetas.

**No comprobado en iPhone ni en Safari real.** Todo lo mío es Chromium.

---

## Veredicto en tres líneas

1. Lo que el informe mide en el código se sostiene: tokens, claves, tamaños, `color-mix`, «reducir movimiento», el carrusel y el «Ya pagué» de E3 bajo las pestañas. Lo que compara entre las tres, no tanto.
2. Hay cuatro errores que cambian la lectura. La lista de pruebas que rompe E1 está mal en 5 de 8 nombres (y los dos «quizá» también pasan). E1 y E2 también pierden una línea de cuotas, igual que E3. En E1 la tarifa por hora desaparece de la app (no «baja un toque»). Y en la primera pantalla E1 muestra más palabras que hoy, y E3 la que menos.
3. La recomendación (E1 base) puede seguir siendo razonable, pero sus tres razones están flojas: «lo más barato» es estimación de los agentes, «lo que menos rompe» no estaba medido (en mis corridas sale cierto por poco, 6 pruebas contra 7 de E3, pero no por la lista que da) y «ataca las tres cosas» ya no calza con el propio informe. Es criterio, no dato; hay que decirlo así.

---

## Errores que hay que corregir

| # | Dónde | Qué dice | Qué debería decir | Prueba |
|---|---|---|---|---|
| 1 | Lo esencial (E1) y Recomendación | «lo más barato (9–13 h) y lo que menos rompe» | Que no estaba medido cuando se escribió. En 11 pruebas comparables (9 que corrí en las tres, más `hoytest` y `achtest`, que en E3 corrió su agente), E1 rompe 4 (`v725test`, `cuotastest`, `hoytest`, `achtest`), E3 4 (`botonestest`, `v727test`, `v729test`, `cuotastest`) y E2 7. Además, las tres rompen `v751/r2-04` y E2 rompe `r7-08`. En `iniciotest`, E1 falla 1 caso (c4: busca «Horas a casa» en Hoy) y E3, 17 más que la base; en `qtest`, E1 queda igual que la base y E3 falla 4 más (lo de E3, según su agente). Sumando todo, E1 rompe 6 pruebas, E3 7 y E2 al menos 9: E1 sí rompe menos, por poco. Pero al escribirlo el informe comparaba un supuesto de E1 (8–9) con un resultado de E3 (7), y con esos números E1 no salía ganando: la conclusión le salió bien por casualidad. | `esc-E/salida/*-E1.txt`, `*-E3.txt`; tabla abajo |
| 2 | Tabla «Pruebas que rompe» y «Qué rompe» de E1 y E2 | E1: 8–9 por nombre (`hoytest`, `v725test`, `achtest`, `v727test`, `r7-08`, `v729test`, `margenestest`, `botonestest`, quizá `journey` e `invariantes`). E2: 11–12 (`botonestest`, `margenestest`, … `journey`, `invariantes`) | Corridas, en E1 **pasan** `v727test`, `r7-08`, `v729test`, `margenestest`, `botonestest`, `journey` e `invariantes` (JSON idéntico a la base), y **falla** `cuotastest`, que no estaba en la lista. En E2 pasan `botonestest`, `margenestest`, `journey` e `invariantes` (solo cambia 862 → 863 claves), y falla `cuotastest`, que tampoco estaba. Los conteos por nombre no sirven para comparar | mismas salidas |
| 3 | E3, «Qué rompe», y tabla | «`cuotastest` (pérdida real: la línea «Tus cuotas…» no está en el carrusel)», como si solo E3 perdiera algo | Las tres pierden una línea de cuotas. E1 y E2 quitan de Hoy «Más ₡X en compras a cuotas, sin intereses: no entran en estas horas.» (`hours_cuo`) y fallan `cuotastest` en la línea 45 (`hoy_cuo_line`). Es la misma clase de pérdida: la explicación de por qué las horas no cuentan las cuotas | `cuotastest-E1.txt`, `-E2.txt` (línea 45); `-E3.txt` (línea 53) |
| 4 | Lo esencial (E1), Contras de E1 y E2, decisión 4 | «el monto de la deuda y «Horas a casa» bajan un toque»; «lo que vale la hora … ya no se ven sin tocar»; «E1 y E2 los mandan a la hoja» | En E1 y E2 **la tarifa por hora no aparece en ninguna parte después de la bienvenida**. Las únicas claves con `{hourly}` son `ob_reveal_body`, `ob_warn_low` y `hours_sub`, y la tercera se quitó. «Horas a casa» queda en Progreso (otra pestaña), no en la hoja. El aviso «Supuse un X %…» queda solo en la hoja de cada deuda (`shHist`): Deudas, bajar hasta la lista, tocar la deuda. La hoja «Ver deuda por deuda» no trae ni la tarifa, ni «Horas a casa», ni el aviso (solo «(el máximo legal)» junto a la tasa) | grep de claves; texto de la hoja abierta en la copia (base y E1) |
| 5 | Tabla, fila «Palabras en Hoy a 390 (primera pantalla, antes 42)» | E1 «menos»; E3 «igual que la base salvo el subtítulo» | Medido a 390 × 844, contando las palabras con letras que se ven sobre la barra: base 44, **E1 48**, E2 39, **E3 30**. E1 muestra más porque sube las dos tarjetas chicas; tiene menos palabras en la página entera, no en la primera pantalla. E3 es la que menos muestra, porque la tarjeta creció | `esc-E/palabras.py` |
| 6 | Tabla «Deudas de un vistazo» y Pros de E1 | E1 «sí (lista)»; «Las deudas muestran avance sin abrir nada (la barra)» | En E1 la lista empieza en y = 1315 a 390, debajo de «Tu plan» (hoy está en 1245): la primera pantalla no muestra ninguna deuda ni ninguna barra, y Deudas se alarga de 2401 a 2505 px. En E2 empieza en 422 y en E3 en 498 | `medidas-esc.json` (`firstDebtY`, `pageH`) |
| 7 | Pregunta 6 | «`e1-deudas-390-dia.png` (E1 y E2): ¿una barra de avance por deuda…?» | Esa captura no muestra ninguna fila de deuda ni barra (solo «Debés en total» y «Tu plan»). Usar `e2-deudas-390-dia.png` o las columnas E2 y E3 de `e-comparar-deudas-390-dia.jpg`. En el repo no hay ninguna captura de la barra de E1 | la imagen, vista con Read |
| 8 | Verificación propia, `medir-maq.py` | «E1 18/18, E2 18/18, E3 18/18» (y «dan lo mismo» al volver a correr) | El script imprime **6 fallas para E3** (Deudas a 320, 360 y 390, día y noche): las tarjetas 2 y 3 del carrusel. La explicación se puede aceptar, pero entonces E3 da «12/18, y las 6 de Deudas son el carrusel, que la medición no sabe distinguir». El `botonestest` del repo también las marca. Corrido otra vez sobre la E3 final (la de las 01:37): mismo resultado | salida de `medir-maq.py E3` |
| 9 | Lo esencial, Contras de E2 y tabla «Arte en Hoy y Deudas» | E2 «pierde el arte en Hoy y Deudas»; E3 «sí, al frente» | E2 también lo pierde en Tu plata: quedan solo 1 de 4 dibujos (el chanchito a 40 px); se van la billetera, el recibo y las alas (`.lstv .card-art{display:none}`). E3 quita uno en Deudas: de 2 dibujos queda 1 (sale el de «Tus deudas») | conteo de imágenes visibles por pestaña: base 2/2/4, E1 1/2/4, E2 0/0/1, E3 2/1/4 |
| 10 | Recomendación | «ataca las tres cosas «por debajo» de D» | Desde el commit `a87ef93`, el mismo informe dice en Lo esencial que D encontró dos («palabras por pantalla y pulido») y que el avance por deuda es «un patrón para traer». Y en las dos que quedan, E1 no baja las palabras de la primera pantalla (error 5) | líneas 13 y 184 del informe |
| 11 | Contras de E3 | «la línea «Compras a cuotas: ₡X al mes»» | «Tus cuotas · ₡X al mes» (clave `cuo_group`). El propio informe la cita bien en «Qué rompe», así que hoy se contradice | `cuo_group` en I18N |
| 12 | De dónde salen | «sin desborde a 320/360/320» | 320/360/390 | — |
| 13 | E2, Qué cambió | «9 iconos de trazo (tres son los de la barra)» | 11 en `LICO` (casa, tarjeta, reloj, calendario, más, ayuda, billetera, lista, pastel, check y bolsa): 3 de la barra y 8 nuevos | diff de E2 |
| 14 | Contras de E2 | «a 320, dos títulos ocupan dos líneas» | Ya a 390 se parten «Tu deuda, en horas de trabajo» (Hoy) y «Apartá tu ahorro de emergencia» (Tu plata). A 320, solo en Hoy y Deudas, se parten cuatro títulos («Tu deuda, en horas de trabajo», «Hasta que te paguen», «¿Cómo funciona esta pantalla?» y «Préstamo Popular»), y la bajada queda «Toca pagar / el 5.» | `e-comparar-hoy-390-dia.jpg`, `e2-plata-390-noche.png`, `e2-hoy-320-dia.png`, `e2-deudas-320-dia.png` |
| 15 | Encabezado | «los scripts que la reproducen desde la v7.55 (`maquetas/E1`, `E2`, `E3`)» | No la reproducen. `E1/e1edit.py` sobre una copia limpia deja 4 diferencias con la maqueta: factor 0,6 en vez de 0,68, sin `container-type:normal` (era lo que hacía que la puerta tapara «hasta el 24»), sin el rótulo al pie del dibujo y otra barra. Los `edit*.py` de E2 dejan fuera el arreglo de `box-sizing` (el de los botones 16 px afuera), la regla `.lstv .eyebrow` y `text-wrap`. Los de E2 y E3 escriben en rutas absolutas del scratchpad (`/tmp/…/scratchpad/maq-E2/app/index.html`): en otra máquina no corren | `esc-E/repro/`, `esc-E/repro2/` |

---

## Afirmaciones sin respaldo o con marca equivocada

- **«Las reglas del brief que las tres cumplen [V]: … regla 8».** No se analiza lo de E2: dibuja en código 8 iconos nuevos de trazo. A mi juicio son interfaz, de la misma clase que los 4 iconos de la barra, que ya son SVG en el código, y el brief los permitía. Pero el informe tiene que decirlo y pedirle el visto bueno a Wilmer, porque la regla 8 tiene historia. Además, los iconos repiten significados: la casa de «Hoy» sirve para «Préstamo Popular», «Carro» y «Lo básico», y la bolsa de «Tu plata» para las compras a cuotas y el ahorro. Un carro con una casita no se entiende.
- **«ediciones exactas (cada texto a reemplazar aparece una sola vez) [V]».** Solo se puede ver en los scripts. Los arreglos finales de E1 y E2 no están en ellos (error 15). Marca correcta: [notas de los agentes].
- **Regla 7, tratada distinto en cada una.** El informe avisa solo de la fila de deuda de E2 («`due_day` · `per_mo_amt`»). Pero E1 también pega `nombre · focus_body` («Tarjeta BAC · Toca pagar el 5.»), y por eso falla `v751/r2-04`. E2 pega otra vez en la fila de los gastos del año (mes · «₡X al mes»), y E3 en las cuotas del carrusel (`cuo_row · due_day`, igual que la base). O se avisa de todas o de ninguna.
- **«La medición puede fallar».** Solo se mostró con `.big`. Con `--romper`, E2 falla en 8 de 18 casos, porque Hoy de E2 no tiene ningún `.big`: para el Hoy de E2 la medición nunca se vio fallar. Lo de E1 (407, 521 y 474 a 320) sí lo confirmé.
- **Horas de costo.** Las cifras calzan con las notas (E1 9–13, E2 22–32, E3 ~14–20). Pero en Lo esencial y en la tabla van sin marca, y la marca [I] aparece hasta «Fuentes». Las partidas de E3 suman 13–18, no 14–20, y no cuentan la hora de iPhone ni el caché, que E1 sí cuenta. Las de E1 y E2 parten de listas de pruebas que no calzan con lo corrido (error 2). Y ninguna incluye una prueba independiente del % nuevo (regla 10 y regla 12; el ítem 9 de `capturas-wilmer/B-funciones.md` la pide).
- **«matemática sin tocar».** Vale para `simulate`. Pero las tres ponen en pantalla un número nuevo, el avance por deuda, que ninguna reimplementación independiente revisa. Además lo redondean distinto: E3 corta hacia abajo con tope de 99 % y E1 y E2 usan un decimal en el ancho. Es matemática visible para el usuario.
- **«un patrón que ninguna app mostró».** D dice «ninguna fuente muestra otra app con avance por deuda [V por ausencia]». Debería decir «que no vimos en ninguna de las apps revisadas».
- **Recomendación [I].** La marca está bien puesta, pero las razones suenan a dato y no lo son (ver veredicto). Además, «E3 sin el carrusel» deja a E3 sin lo único que subía las deudas (de y = 1245 a 498). Lo que queda es E1 con la tarjeta de arte en Hoy, y conserva el problema del SE (320 × 568). Eso no se dice.
- **E1 «número a 56 px» en Hoy.** Mide 55 a 390, 50 a 360 y 42 a 320, porque `bigN` también se achica con el ancho, no solo con las cifras.
- **E1 «Rótulos a 14 px».** La base ya los tiene a 14 px (tamaño calculado). El cambio es solo quitar las mayúsculas y el espaciado.

---

## Lo que falta

- **«Más abajo» no distingue a E3.** El informe lo pone como contra de E3. Pero también tapa texto en E1: a 390 tapa «Te quedan hasta el 24»; a 360, los números y rótulos de las dos tarjetas chicas («₡41,292», «h»); a 320 × 568, «Tarjeta BAC · Toca pagar el 5.»; y en `e1-hoy-320-dia.png`, «1,935 h». En E2 tapa «Cuando te pagan, en este orden» (Tu plata a 360), y en la base también tapa texto. Es de la app, no de una dirección.
- **El CSS de E1 cambia toda la app.** `.card`, `.eyebrow` y `#view.view-in` no están limitados a tres pestañas. Progreso pierde los bordes, los rótulos de las hojas pasan a minúscula y el fundido entre pestañas (diseño aprobado en CLAUDE.md) se cambia por la entrada de las tarjetas. Las medidas no se rompen (`margenestest` sale idéntico y `botonestest` pasa), pero nadie miró Progreso ni las hojas. E2 y E3 sí limitaron su CSS (`.lstv`, `data-tab`).
- **Largo de las páginas (a 390, en px).** Hoy: base 1181, E1 999, E2 844, E3 1332. Deudas: 2401, 2505, 1059, 2226. Tu plata: 2829, 3003, 2292, 2926. E2 es la única que corta mucho el scroll (Deudas baja 56 %), y E1 alarga Deudas y Tu plata. Para «la menor cantidad de palabras» es un pro de E2 que el informe no da.
- **El ítem 9 de B dice otra cosa.** Pide la barra primero en la hoja de cada deuda y en «Lo que debés, deuda por deuda», con la barra de 8 px que ya existe, y después de cuadrar con el estado de cuenta. Las tres maquetas la ponen en la pestaña, a 2 o 4 px. El informe cita a B pero no dice que las maquetas van en contra de dónde B la ponía.
- **Contraste que falta.** La barra vacía de E2 va sobre el fondo, no sobre la tarjeta: 1,39:1 (peor que el 1,48 que cita). Los puntitos inactivos del carrusel (`--line` sobre el fondo) dan 2,33:1.
- **El arte de Tu plata en E3, a 390.** La billetera queda cortada arriba, el borde de la mesa pasa debajo de «LO QUE TE QUEDA» y las patas quedan junto a «₡41,292». El informe solo cuenta lo de la taza en Hoy.
- **«320» en las capturas es 320 × 844.** Ningún teléfono de 320 mide eso de alto. Lo que se ve «a 320» no es lo que ve un iPhone SE de 2016; solo E3 se midió a 320 × 568. A 320 × 568, en E1 se ve la tarjeta del pago y nada más.
- **Iconos que significan dos cosas en E2** (ver arriba) y una línea vacía en la tarjeta de horas de E1 (`<p class="sub"></p>`).
- **Un nombre de modelo en el brief.** `maquetas/E-brief.md` dice «lo escribe» con el nombre del modelo en el título. El informe no lo tiene, pero lo enlaza.

### Mis corridas de las pruebas del repo (v7.55)

| Prueba | base | E1 | E2 | E3 |
|---|---|---|---|---|
| `botonestest` | pasa | pasa | pasa | **falla** (carrusel) |
| `margenestest` | pasa | pasa (idéntica) | pasa (idéntica) | pasa (idéntica) |
| `v725test` | pasa | **falla** (`#hoursCard`) | **falla** | pasa |
| `v727test` | pasa | pasa | **falla** | **falla** |
| `v729test` | pasa | pasa (idéntica) | **falla** (`#untilCard .door`) | **falla** |
| `v734test` | pasa | pasa | **falla** (`#moneyCard .door`) | pasa |
| `invariantes` | pasa | igual | igual (863 claves) | igual (863 claves) |
| `journey` | pasa | igual | igual | igual |
| `cuotastest` | pasa | **falla** (línea de cuotas en Hoy) | **falla** (ídem) | **falla** (grupo en Deudas) |
| `hoytest` | pasa | **falla** (`.runway`) | **falla** | pasa (su agente) |
| `achtest` | pasa | **falla** (`#hoursCard .dato`) | **falla** | pasa (su agente) |
| `iniciotest` | falla solo k3, por el servidor (su agente) | **falla** 1 caso (c4: «Horas a casa» en Hoy) | — | **falla** 18 casos (su agente) |
| `qtest` | falla q10 y q35 (servidor), q38 y q39 (su agente) | igual que la base: solo q38 y q39 (con el servidor, q10 y q35 pasan) | — | **falla** además q01, q03, q06 y q37 (su agente) |
| `v751` `r7-08` | pasa | pasa | **falla** | — |
| `v751` `r2-04` | pasa | **falla** (« · ») | **falla** | **falla** |

Casi todo lo que falla son selectores viejos. Lo que se pierde de verdad es la línea de cuotas en las tres (error 3) y, en E1 y E2, la tarifa por hora (error 4).

---

## Lo que sí se sostiene

- `:root` sin cambios en las tres (70 tokens, claro y oscuro, sin tokens nuevos) y sin colores escritos a mano en los bloques nuevos (busqué hex, `rgb` y `hsl`: nada).
- La línea `WEBP` es idéntica, `sw.js` también, y los demás archivos de `app/` son idénticos (también `icons/` y `stk/`; el script solo mira el primer nivel, yo revisé todo). Sin `(?<`.
- Claves: E1 862/862 sin claves nuevas. E2 863/863 con `until_to`. E3 863/863 con `e3_pct`. Ninguna clave queda solo en un idioma.
- Tamaños medidos. E1: 55 px a 390 en Hoy, 40 en «Debés en total», 55 en «Tu plan», 56 en «Lo que te queda», barra de 2 px, 160 ms escalonado. E2: 44 px, título 17 px semibold, barra de 2 px, chanchito de 40 px, el `<details>` de «Tu plan». E3: 56 px a 390 (46 a 320), saldo de 32, barra de 4, franja de 6, tarjeta al 86 % del ancho útil (301 px a 390), y `color-mix` con respaldo al 100 %.
- «Reducir movimiento» apaga la animación en las tres (CSS en las tres; en E3 también el JS del parallax).
- E3: la franja usa el mismo color que su pedazo del anillo (mismo orden, de la deuda más grande a la más pequeña, que en `shTotal`). La tarjeta de Hoy pasa de 282 a 433 px. A 320 × 568, «Ya pagué» termina en y = 552 con las pestañas en 488 (en la base, en 461). La primera deuda pasa de 1245 a 498 y Deudas de 2401 a 2226 px. Medí todo y da exacto.
- E2: Hoy cabe entero a 390. Las tres deudas se ven sin bajar. Las barras de Popular y Carro casi no se ven (2 % y 1 %). Lo de `TIPS`, `#planHead` y `#payOrder .row-btn` está en el código.
- Cero errores de consola y cero desborde horizontal en los 54 casos de `medir-maq.py`. `--romper` en E1 da 407, 521 y 474.
- Las pruebas que el agente de E3 corrió y el informe resume coinciden con las mías en las 8 que corrimos los dos.
- Lo que el informe dice de los contras de E1 (dos números que compiten, tarjetas casi invisibles de día con 1,06:1, puertas en dos renglones) es cierto y se ve en las capturas.
- E3 de noche se ve bien y el texto se lee: el rótulo da 7,3:1 sobre `--hero` de noche y 5,8:1 de día, sin contar el 15 % de dibujo que se trasluce; «Ya pagué», 7,8:1. Que sea «la más bonita» es gusto, y está marcado [I].
- Idioma: voseo de principio a fin, sin datos privados (datos de ejemplo y el nombre de Wilmer) y sin nombres de modelos en el informe.

---

## Cómo llegué aquí

- **Supuse** que las pruebas del commit de la copia (`e6f8b37`) son las que valen para comparar. Las de la rama actual son más viejas, como también vio el agente de E3. También supuse que comparar contra la base en el mismo contenedor separa lo que es del entorno de lo que es de la maqueta. No instalé nada: numpy ya estaba.
- **Pesé más** lo que corrí que lo que dicen las notas, sobre todo en «qué rompe», porque ahí el informe comparaba supuestos con resultados. Entre los errores, pesé más los que cambian la recomendación (1, 3, 4, 5 y 6) que las erratas (12, 13 y 14).
- **Dudo** de tres cosas. Mi cuenta de palabras es mía (palabras con letras, sobre la barra, a 390 × 844); otro método da otros números, pero el orden E3 < E2 < base < E1 se mantiene contando de otras formas. Tampoco sé si el agente de E3 y yo usamos exactamente las mismas pruebas (él `e4defbd`, yo `e6f8b37`; solo cambia `cazatest`). Y que la tarifa por hora «desaparezca» importa según cuánto la use Wilmer; para mí es parte de explicar las horas, pero eso es criterio.
- **Sesgos:** como escéptico busco errores y puedo inflar los chicos; por eso los separé de los que cambian la decisión. No favorezco a ninguna dirección; si algo, E2 me pareció más subestimada de lo que es por el largo de las páginas, y lo dije con números. Me pidieron refutar, así que miré poco lo que está bien; la lista de «lo que sí se sostiene» es larga a propósito para compensar.
