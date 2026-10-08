> **Quién la escribió:** el agente `revisor-entrega` (el grande), 28 pasos, sobre el commit 20ac022. Sus instrucciones no le dejan escribir archivos: la coordinación la guardó tal cual.

# Revisión de la síntesis «Rediseño del presupuesto y Progreso» (8 oct 2026)

## Resumen (12 líneas) · usé 28 pasos
1. Veredicto: **todavía no se entrega.** Son cuatro arreglos de texto, de unos 30 minutos. Después se puede entregar, diciendo que Common Cents y PISA no se pudieron leer.
2. La síntesis está bien armada. La línea «1a · 2a…» coincide con las 14 recomendaciones, y las opciones suman 41.
3. Las cifras que leí con curl están bien: el INEC (60 %), la OCF 2025 y 2026, NN/g, los artículos 17 y 39 de la Ley 10946 y su fecha, los sobres de BN y BCR, y Koo y Fishbach.
4. **Bloquea:** la recomendación pone 11a («Presupuesto PRO ›» en Ajustes) durante la beta. U1 decidió una beta sin el PRO.
5. **Bloquea:** la regla de lo gratis («nada que hoy ya sea gratis») ignora la regla que Wilmer reescribió el 29 de setiembre (6e9 C). Según esa regla, el respaldo automático y la pareja son PRO.
6. **Bloquea:** dice que Progreso pasa «de seis números a dos o tres» y que «quita cuatro». Con 12b y 13b quedan cinco.
7. **Bloquea:** la frase central «evidencia causal: una cifra a la vista…» viene marcada [R]. En la nota f4 está marcada [I] y ninguna fuente la prueba.
8. El conteo «7 de 10» sube de [I] a [V*], y cuenta a Rocket, que según la misma nota f2 no tiene la cifra grande.
9. La dona de Deudas contra la evidencia de las barras sí se dice, pero escondida (10c y los sesgos). En «Lo esencial» dice «nunca pasteles» sin nombrarla.
10. Tiene huecos de ES/EN: 2b, 8b, 10a, 10c y 6b. Y además dice «Todo texto nuevo va en ES y EN».
11. Decide sin preguntar una cosa que está abierta en LENGUAJE: «Ya lo pagué» en albaricoque y «Anotar el pago» en azul. Además, 6b y 11b ponen cada una una fila en el mismo lugar.
12. La forma: «Lo esencial» tiene unas 510 palabras y mucha jerga. «Cómo llegué aquí» y las fuentes evaluadas están. No nombra modelos de IA y no abre el Excel.

## Veredicto
**No se entrega todavía.** Con los cuatro arreglos de «Bloquea» y los de «Arreglar», se puede entregar diciendo: «Common Cents (las ~9.000 personas) y PISA (el 43 %) no se pudieron leer: los dos sitios dan 403; las cifras son del buscador». Y diciendo también que este Markdown es la base de la página: Wilmer decide viendo, no leyendo (ESTADO §7).

## Bloquea
1. **11a durante la beta choca con U1.** Línea 109: «Recomiendo 11b, después del abogado y de la beta. Durante la beta, 11a». El spec de dreamy-faraday, en la línea 1253 (U1), dice: «la beta sale del prototipo […] sin el presupuesto PRO». La línea 1262 dice: «Sin `app/presupuesto.html`: no está aprobado». El mismo informe lo cita en la línea 105 («fuera de la beta (U1)»).
   **Arreglo:** «Durante la beta, nada (U1). Después del abogado, 11a o 11b».
2. **La regla de lo gratis cambia una decisión de Wilmer sin decirlo.** Líneas 21 y 165: «Qué queda gratis, siempre: […] y nada que hoy ya sea gratis». La regla de Wilmer del 29 de setiembre (spec, línea 558, 6e9 C) dice: «Lo gratis alcanza para salir de la deuda. PRO nunca toca la matemática, el plan, los recordatorios ni los logros […] El respaldo automático, varios teléfonos y la pareja son PRO». Hoy el respaldo automático es gratis en la beta. Con la regla del informe, ya no se podría cobrar. El informe no cita la regla 6e9 C en ninguna parte.
   **Arreglo:** partir de esa regla con sus palabras, y decir «esto la cambia» si se propone otra.
3. **El número de Progreso no cuadra con su propia recomendación.** La línea 23 dice «de seis números a dos o tres antes del primer pago». La línea 32 dice «en Progreso quita cuatro». La línea 119 dice «Quedan dos números». Pero eso es solo en la tarjeta del tarrito. Con 12b y 13b, en la pantalla quedan:
   - 58 h;
   - 3 %;
   - «faltan ₡600,000» (13b, línea 123);
   - «faltan 115 h»;
   - «Tu álbum 8 de 26».
   Son cinco de seis, y el «58» se repite en la frase de 12b.
   **Arreglo:** corregir la cifra, o proponer bajar «8 de 26» y las líneas de las cajitas.
4. **Marca inflada en la tesis central.** Las líneas 11 y 19 dicen «Lo que tiene evidencia causal […] una cifra a la vista, una meta con nombre y un recordatorio [R]». En la nota f4 (línea 75) esa misma frase está marcada **[I]**. Common Cents muestra que los topes no suman nada frente a solo mirar. No prueba que mirar la cifra cambie la conducta. Karlan es de recordatorios que nombran una meta, no del «día de pago».
   **Arreglo:** marcarla [I] y decir qué parte tiene estudio (los recordatorios, Karlan [V, resumen]; las metas, [R]).

## Arreglar
- **Línea 11 y línea 135:** «7 de las 10 pantallas […] [V*, conteo sobre capturas]». En f2 (línea 253) está como «[I conteo]», y la tabla de f2 dice de Rocket: «no es enorme: la letra es apenas más grande que la del rótulo».
  → Marcarlo [I], o sacar a Rocket: quedan 6 de 9.
- **Línea 20 («Lo esencial 6»):** dice «barras simples, nunca pasteles», sin decir que la dona de Deudas ya está decidida (LENGUAJE 5) y va contra esta misma evidencia. El choque solo aparece en 10c (línea 102), en el párrafo de la línea 153 y en los sesgos.
  → Agregar una línea: «La dona de Deudas, que ya decidiste, choca con esto. No la reabro; si querés, es otra pregunta». Agregar también que NN/g no habla de gente que maneja poco los números: eso es inferencia.
- **Línea 32:** dice «solo 3b, 6b, 7b, 12b, 13b y 14b cambian algo visible». Faltan dos:
  - 11b, que en la línea 107 dice «Cambia 6l R»;
  - 5a, que cambia el color y trae texto nuevo (`rem_hint`, línea 66).
- **Línea 38:** dice «Todo texto nuevo va en ES y EN». Lo que no cumple:
  - **2b:** «Te llega» y «Sale» sin EN (línea 50).
  - **8b:** los nueve grupos ticos, solo en ES (línea 88).
  - **10a y 10c:** «Te queda», «Entra», «¿En qué se va?» y «Ana · Luis · de los dos», sin EN.
  - **6b:** deja suelta la segunda frase de `r_short_b`. Eso pide una clave nueva (regla 7, nada de pedazos).
  - **4b:** dice «Sin texto nuevo», pero «faltan ₡600,000» en la cajita es texto nuevo.
  → Dar el EN, o decir «el PRO va solo en español mientras sea borrador (6k)».
- **Línea 68 (5a):** dice «“Ya lo pagué” del gasto del año va en albaricoque […] “Anotar el pago” sigue azul (consecuencia aceptada del punto 12)». En LENGUAJE eso sigue en «Abierto» (línea 104), y el punto 12 lo reemplazó el 15.
  → Hacerla una pregunta con sus opciones.
  - Además, 5b contradice el punto 15 («system wide»). La decisión 5 es más un «confirmá» que una decisión.
- **Líneas 72 y 107:** 6b y 11b ponen cada una una fila-puerta debajo del total de «Tu mes». No se dice cómo conviven. 6b no dice «Cambia 6l R», con el mismo criterio que usa 11b.
- **Líneas 117 y 123 (12b con 13b):**
  - Lejos de la marca, «Ya trajiste 58 horas a casa» repite el **58 h** que está justo arriba.
  - Cerca de la marca, «Faltan 23 h para Un mes de trabajo» y la cajita «faltan 23 h» dicen lo mismo dos veces. El tarrito y el sticker son la misma meta (se ve en la captura de Progreso).
  - Falta el singular: «1 horas» y «Faltan 1 h».
- **Línea 43:** dice que ₡41,292 es «el único número grande de la pestaña». Es falso: el ahorro (₡1,800,000) también va grande, según la captura y la línea 60.
  - Además, 1a dice «Como está, con la franja», pero en v7.60 no hay franja: la billetera va chica en la esquina (f1, línea 459).
- **Líneas 54 y 56 (decisión 3):**
  - La lista incluye LOGROS, pero en v7.60 «Logros» es un título con serifa, no un rótulo en mayúscula.
  - Faltan UN CONSEJO y TU AGUINALDO.
  - `.eyebrow{text-transform:uppercase}` se usa en toda la app: la bienvenida, Armá tu plan, «DEBÉS EN TOTAL» y `eb_next`. Hay que decir el alcance.
  - «En cada pestaña, una cosa en mayúscula y una en albaricoque» no se cumple con 3b: Tu plata y Progreso no quedan con ninguna.
- **Líneas 94, 137 y 151:** dicen «6l R6» para el corte de cada día de pago. R6 trata de lo que pasa sin deudas con saldo (`para-wilmer.md`, línea 21).
  → Citar el corte del período de 6l R.
- **Línea 59:** la clave `fund_use_sub` no existe. Es `sh_fund_use_sub`.
- **Línea 163:** cita el estudio de México sobre felicitar sin el matiz que trae `presupuesto-SINTESIS.md` (línea 29): «[V, con matiz: no aguanta la co…]».
- **Línea 225:** a la lista de sitios bloqueados le faltan globalfintechseries.com (403 en el CONNECT, lo probé) y thefinancialbrand.com (curl 000). Son justo las fuentes de Common Cents, la que más pesó.
- **Línea 9:** la clave de marcas junta definiciones distintas:
  - en f2 (línea 5), [V*] es «leída con herramienta que resume»;
  - en f4 (línea 5), [V*] es «copia no oficial»;
  - ESTADO §7 manda [V*] para lo leído con la herramienta de lectura web.
  Hay [V] de f4 que pudieron leerse con esa herramienta (es dudoso; no lo pude separar).
- **Línea 5:** dice que `dataviz` «no aplica». Pero la decisión 10 recomienda tipos de gráfico y colores. La regla 11 dice que un skill que aplica a medias se usa igual.
- **Línea 3:** dice «no se hizo commit», pero el informe está en 20ac022.
  → «La síntesis no hizo commit; lo hizo la coordinación».
- **Falta una decisión:** LENGUAJE 13 («¿Cómo funciona esta pantalla?» al final de Tu plata y de Progreso) espera que Wilmer lo confirme. En la captura de Progreso va arriba.
- **Forma:** «Lo esencial» tiene 10 puntos de 31 a 72 palabras (unas 510), y encima va un párrafo de unas 370. No se lee rápido.
  - Jerga: «numeracia» (9 veces), «fila-puerta» (5), tokens CSS (8), `monthParts`, `ACH_GROUPS`, P3 y P6 (dentro de «Lo esencial»), T8, SINTESIS-R2, ABANICO, «error de marco» y «paywall».
  → Dejar puntos de 25 palabras o menos y cambiar «numeracia» por «manejar números».

## Preguntas
- ¿Wilmer quiere oír «Tu plata no se reabre»? Pidió «rediseños y opciones», y el informe recomienda «como está» en 4 de 7. Lo dice en los sesgos, pero quizá va arriba.
- 11b pone una puerta de pago dentro de «Tu mes», que es lo gratis. ¿Choca con «Lo gratis alcanza»? Es para el abogado y para Wilmer.
- Las capturas de venta de otras empresas (30 imágenes f2, f3 y f5) están en el repo. El repo es privado (`gh api` devuelve `.private=true`). Solo para confirmar que no salen de ahí.

## Comprobé y está bien
- **INEC, 60 %:** Delfino, curl 200: «el 60% de los hogares no realiza un presupuesto».
- **OCF 2026:** 51 % y 47 %, y la cita «no pueden explicarse simplemente por una falta de disciplina».
- **OCF 2025:** «uno de cada tres enfrenta meses en los que el dinero no entra a tiempo».
- **NN/g:**
  - «bar charts are much easier […] than […] pie charts»;
  - las apiladas, «among the charts with the highest error rates»;
  - «Numbers are meaningless without context».
- **Ley 10946** (PDF del bufete): el art. 17 prohíbe preseleccionar y exige consentimiento expreso. El art. 39 a) y b) existe, pero es para «proveedores de servicios intermediarios», y por eso la pregunta (2) está bien. La nota del bufete dice: «Publicada en el Alcance N.° 80 a La Gaceta del 24 de junio de 2026 […] doce meses después». La fecha podría ir como [V*] y no como [R]; marcar de menos está bien.
- **Sobres:** BN, el 22 de agosto de 2023, en colones o dólares. La ficha de BCR dice «Sobres: crear, cargar…». Lo de «más de cinco años» sale del publirreportaje, y el informe lo marca así.
- **Koo y Fishbach:** el resumen dice lo que el informe dice.
- **«Seis números» en Progreso v7.60:** se cuentan en la captura como seis datos (58 h, 115 h, 3 %, 2.2 de 3, 58 de 173 y 8 de 26).
- **Tokens:** `--apricot`, `--accent`, `--accent-soft`, `--text` y `--hero` existen en `proto/v760`.
- **Claves y textos:** `mn_week`, `r_short_b`, `rem_hint`, `undo_confirm` y `goal_3` existen con el texto citado. Los rótulos son de CSS, así que 3b no toca el diccionario.
- **Lo decidido está bien citado:** 6l R (incluido el «no entra»), T6 A («−» en las salidas y el consejo arriba), F4 Progreso B, S 4, U5, y LENGUAJE 8, 15, 17, 23 y 29.
- **Citas y medidas que existen:** «menor cantidad de palabras» (ESTADO, línea 152), «disparidad económica» (6k) y 5,78:1 (maqueta I, `NOTAS.md` línea 119).
- **Abogado:** «no es consejo legal» (línea 171), nueve preguntas claras, y nada se cobra antes del abogado ni en la beta.
- **El resto:**
  - no nombra modelos de IA;
  - no abre ni nombra el `.xlsx` (solo «el Excel de Wilmer», como 6k);
  - no está en `main` ni toca `app/`;
  - tiene «Cómo llegué aquí» y las fuentes evaluadas.

## No pude comprobar
- **Common Cents (~9.000 personas):** globalfintechseries.com da 403 en el CONNECT y thefinancialbrand.com da 000.
- **PISA, 43 %:** oecd.org da 403.
- **Zhang, 42,2 %:** la página de IDEAS solo trae referencias; las cifras quedan como [R].
- **El conteo sobre las 13 fichas:** no volví a bajarlas. Solo lo comparé con la nota f2.
- **Las opciones a 390 y 320 px:** no hay maquetas todavía. 2b (cajitas blancas dentro de una tarjeta), 12b (barra dentro de la fila), 13b y 14b piden medirse.
- **iPhone, Safari y el visor de claude.ai:** no aplica a este Markdown. Aplica a la página que sigue.
- **Las cifras de Luguri y las guías de Apple y Google:** no las volví a leer.

## Cómo llegué aquí
- **Supuestos:** tomé como «decidido» el spec de `origin/claude/dreamy-faraday-wt46rh` (ab81015, 8 oct) y LENGUAJE.md. Como base de código, `proto/v760`.
- **Qué pesé más:** lo que contradice decisiones con las palabras de Wilmer (U1, 6e9 C), las cifras de titular que no cuadran con la propia recomendación, y las marcas que suben de grado frente a las notas.
- **Dónde dudo:** si «Bloquea 3» es grave o solo de redacción. Y si las [V] de f4 se leyeron con la herramienta que resume.
- **Sesgos:** como revisor busco fallas, y puedo pesar de más los detalles de forma. Comprobé con curl solo 8 fuentes de unas 40.

Archivos: el informe es `/home/user/Homecoming/docs/investigacion/2026-10-05/finerd/reports/Rediseño del presupuesto y Progreso.md`. El spec que usé de referencia y las páginas que bajé están en `/tmp/claude-0/-home-user-Homecoming/8abb48eb-2946-53e9-a508-ca3b46e3a957/scratchpad/rev-presu/` (`spec.md` y la carpeta `dl/`).

## Segunda pasada (confirmación, 4 pasos, sobre ca2311f)
Veredicto: se puede entregar después de dos arreglos chicos. Los 4 de «Bloquea» y los de «Arreglar» quedaron bien.
- **11b en la hoja «Lo básico» choca con 6b:** arreglado. La fila no sale con «No alcanza» ni cuando la hoja se abre desde 6b.
- **«8b sin inglés»:** no se cambió. El inglés de los nueve grupos ya está en la línea 97 («En inglés [agregado tras la revisión]: Food…»); el revisor lo leyó mal.
- **Las tachaduras no pasan a la página de decisiones:** se le dijo al que arma la página.
