> **Quién la escribió:** el agente `revisor-entrega` (otro modelo que el autor del informe). Usó 25 de unos 40 pasos. No pudo guardar el archivo, porque sus instrucciones dicen «No cambies archivos». La coordinación la guardó tal cual la devolvió.
>
> **Qué se hizo con cada punto:** todos están aplicados en el informe y marcados «[corregido tras la revisión]» (ver «Qué se hizo», al final). El punto 19 se arregló en `encargo.md` y en `docs/ESTADO.md`.

# Revisión: «Bienvenida viva en loop» (8 oct 2026)

Revisé `/home/user/Homecoming/docs/investigacion/2026-10-05/finerd/reports/Bienvenida viva en loop.md` (commit b7bc0ce, rama `claude/investigacion-finerd`), contra el encargo `/home/user/Homecoming/docs/investigacion/2026-10-08/bienvenida-viva/encargo.md`.

## Veredicto
**Todavía no se entrega.** Con los tres arreglos de «Bloquea», que son de texto, se puede entregar diciendo «no comprobado en iPhone, en ChatGPT ni en maqueta». El informe ya lo dice en la línea 3.

## Bloquea

1. **Línea 14 (y 100): el 47 % de la OCF está exagerado.**
   - **Qué dice El Observador:** «se encontró una importante variación respecto al **tipo de crédito más frecuente**. El porcentaje de personas que dijo tener crédito para vehículo aumentó del 18% … al 47%». Delfino lo cuenta igual.
   - **Qué dice la misma nota:** «solo el 18% de la población dice financiarse con tarjeta de crédito», y los prestamistas informales bajaron del 47 % al 25 %. Esas cifras parecen proporciones entre personas con deudas (el 87 %), no entre todos los adultos.
   - **Lo que no se puede confirmar:** la base exacta. No leí el informe de la OCF.
   - **Arreglo:** cambiar a «el 47 % de quienes tienen deudas dijo tener crédito de vehículo, según la prensa; la base exacta no está clara [V\* prensa, NV base]».
   - **Bien:** la metodología (1.200 personas, 18–70 años, del 3 al 29 de julio de 2025, ±2,8 %) la confirmé en Delfino. Delfino sí abre con curl.

2. **Líneas 22, 108, 129 y 252: la idea D quedó a medias, y hay una decisión que no le toca al autor.**
   - **Lo que pidió Wilmer** (encargo, línea 33): «La escena se acerca a la puerta y queda el logo 01».
   - **El guion** (línea 252) solo abre la puerta y desliza al paso siguiente. El logo no aparece en ningún momento.
   - **El zoom lo quitó el autor:** «Nada de escala ni zoom en ningún caso» (líneas 108 y 129). La cita de Apple que él mismo usa pide reducir «zooming, scaling» **solo con Reduce Motion encendido**. Lo comprobé en el JSON de la HIG de Accesibilidad.
   - **Arreglo:** poner el momento del logo en el guion, y convertir «sin zoom» en una pregunta para Wilmer, con la recomendación del autor.

3. **Líneas 160–166: el prompt 1 decide antes que Wilmer y se contradice.**
   - Fija «scaled to 93%» aunque la pregunta 1 sigue abierta.
   - Pide «sky is flat off-white #F6F1E7», que es justo lo que la pregunta 6 deja abierto.
   - Pide al mismo tiempo «real transparent alpha outside the drawing» y «Fill the canvas: sky at the top». No puede ser las dos cosas.
   - `house-fondo-day.png` hoy es transparente fuera del dibujo: la esquina es (0,0,0,0). La convención de `/home/user/Homecoming/arte/prompts/plan-v753.md` (línea 22) dice «TRANSPARENT background… No paper rectangle».
   - **Arreglo:** dejar «[93 % o lo que decida Wilmer]» y un cielo transparente o con el color que él escoja, y señalar ambos como pendientes de las preguntas 1 y 6.

## Arreglar

4. **Líneas 54 y 254: «Datos de ejemplo» no vuelve a la bienvenida.**
   - `loadDemo` pone `S.onboarded=true` (copia sin arte, línea 1156). Solo «borrar todo» vuelve a la bienvenida (línea 2100).
   - La conclusión «sale una vez por instalación» sí es cierta. Pero la cita está mal: «sale solo una vez» en CLAUDE.md habla del **recorrido**, no de la bienvenida.
   - **Arreglo:** citar `S.onboarded` y quitar «Datos de ejemplo».

5. **Línea 254: se contradice dentro de la misma frase.** Pone «borrar todo» entre los casos en que el carro ya está parqueado, y en la misma frase dice que la marca se borra con «borrar todo». Además, «ni la reinicia» no está en CLAUDE.md: CLAUDE.md dice «Tocar el tema o recargar nunca saca al usuario de la bienvenida».
   - **Arreglo:** «borrar todo» sale de esa lista, y citar CLAUDE.md textual.

6. **Líneas 18, 108 y 256: el fundido de 0,3 s no funciona con el código de hoy.** La regla global real es `@media (prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important}}` (copia sin arte, línea 186). El informe la cita sin `transition`, y eso apaga también el fundido. Encima, «lo que la casa ya hace» no es un fundido: la casa solo se queda quieta.
   - **Arreglo:** decir que el fundido pide cambiar esa regla o hacerse por JS, y es decisión de código para después.

7. **Líneas 17, 47 y 116–127: la cuenta del peso.** Está marcada [I], eso está bien. Pero:
   - Las piezas actuales miden 11,0, 16,7 y 11,1 KB **por modo** (lo medí en el WEBP sin imprimirlo). Con día y noche, 4 piezas son unos 90–130 KB, no 4×12.
   - «Piezas de 8–17 KB» (línea 47): la más chica mide 11.
   - El total de 450–500 KB es **bruto**. No dice si la escena nueva reemplaza la `houseBase` actual (136,9 KB por modo) y las piezas de hoy. Si las reemplaza, el aumento neto ronda los +200 KB.
   - «Lo esencial» da solo el costo a 10 Mbps. A 1,6 Mbps son unos +1 s neto, o unos +2,7 s bruto.
   - **Arreglo:** corregir la cuenta, separar bruto de neto y poner las dos velocidades en «Lo esencial».

8. **Línea 125: la luz de ventana no tiene prompt.** Dice «pieza de noche propia… por diferencia noche con/sin luz», pero ninguno de los prompts 1–10 la pide. Si nadie la genera, el código terminaría pintando un brillo, y eso va contra la regla 8.
   - **Arreglo:** agregar el prompt, o decir de qué render sale.

9. **Líneas 120 y 248: las ruedas que giran (dudoso, pero lo digo).** El carro y la bici se piden «3/4 view», así que las ruedas salen como elipses. Rotar una elipse desde su centro la inclina y se ve deforme. Con «plain flat hubcaps», el giro ni se nota. La dirección del carro contra la perspectiva de la calle también puede verse de lado. No lo probé.
   - **Arreglo:** decirlo como riesgo y probarlo en la maqueta. Otra opción: ruedas sin rotar.

10. **Líneas 137 y 142: no calzan los adjuntos.** La línea 137 dice adjuntar `house-fondo-day.png` y `house-sin-piezas-day.png`. El bloque STYLE dice «match the attached references (house-fondo-day.png, hourglass-day.png, tendedero-day.png)».
    - **Arreglo:** dar una sola lista de adjuntos.

11. **Líneas 25–26: «renovar».** Wilmer dijo que «la B no me mata», y el encargo (línea 39) pide que se sienta «nueva, no un retoque». La recomendación es la B, más una calle y el carro, con la misma caja. El autor admite su sesgo por lo barato, pero solo en «Cómo llegué aquí» (línea 304).
    - **Arreglo:** decirlo en «Lo esencial», junto con el costo de una alternativa más grande, para que Wilmer escoja con eso a la vista.

12. **Línea 25: «B sola es lo que Wilmer ya vio».** Wilmer solo leyó la propuesta escrita; no vio ninguna imagen.
    - **Arreglo:** «lo que Wilmer leyó y "no le mata"».

13. **Línea 98: «Toyota encabeza las importaciones del país hoy».** El dato es de 2023 (La Nación, publicado el 21 dic 2023).
    - **Arreglo:** «en 2023».

14. **Línea 260: el ancho a 320.** «64 px a 320» toma el ancho de la pantalla, no el de la caja, que es más angosta por los márgenes. Además, las notas dicen 1/6 y el informe 1/5. Está sin marcar.
    - **Arreglo:** marcarlo [I] y medirlo en la maqueta.

15. **Línea 297: hosts bloqueados.** Faltan `ticotimes.net` y `forum.godotengine.org`: a mí me dieron CONNECT 403. La señal de clase del carro se apoya en Tico Times.
    - **Arreglo:** agregarlos. Si existe un dato del INEC sobre hogares con carro, cambiaría la fuente; no lo busqué.

16. **Regla 11: skills.** El informe no dice qué skills usó ni cuáles no aplicaban (cero menciones).
    - **Arreglo:** agregar una línea.

17. **Idioma: citas en inglés sin traducir** (líneas 52, 72, 106 y 129). Todo lo que ve Wilmer va en español.
    - **Arreglo:** traducirlas en una línea y dejar el original como prueba.

18. **Lugar (menor).** El informe del 8 oct vive en `2026-10-05/finerd/reports/`. Sigue la costumbre de esa carpeta, pero desde `2026-10-08/bienvenida-viva/` no hay nada que apunte a él.
    - **Arreglo:** agregar un puntero en la carpeta del 8 oct.

19. **Fuera del entregable.** `encargo.md` nombra modelos en sus propias líneas 13 y 17. ESTADO §7 (Git) pide no poner nombres de modelos en documentos. Las líneas 5 y 8 son citas de Wilmer.

## Preguntas

- **¿«Primera vez» es por instalación o por sesión?** El guion usa `sessionStorage`, y eso se borra al cerrar la app: el carro volvería a llegar en cada apertura en frío mientras la persona siga en la bienvenida. Las líneas 22 y 64 dicen «solo la primera vez y se queda». Además, ESTADO 7b (5 oct) pide revisar todo estado nuevo contra `reset`, `loadDemo`, `restoreFromFile` y `syncJoin`.
- **¿Qué pasa si se toca el tema a mitad de la llegada?** La bienvenida se dibuja de nuevo, y como la marca se guarda al terminar, el carro arrancaría otra vez desde la izquierda.
- **¿Se acepta que ChatGPT redibuje la casa aprobada?** El prompt pide «redrawn EXACTLY» al 93 %. En la v7.40 costó dos descartes. Otra opción: escalar por código la casa aprobada (eso es integrar, no dibujar) y pedir solo la calle y el poste. Lo tiene que decir el autor, no está en el informe.

## Comprobé y está bien

**En el repo:**
- **El hueco:** `.onb-art{max-width:340px}` (copia sin arte, línea 194) con la imagen 4:3 da 340×255.
- **El cielo vacío:** medí la parte con dibujo de `house-fondo-day.png`. Empieza al 24,8 % del alto y termina al 92,4 % [V imagen].
- **El movimiento de hoy:** `hcRock` 3,2 s, `hcSway` 4,6 s, `hcSway2` 3,8 s (líneas 199–204). Reducir movimiento en las líneas 186 y 205.
- **La bienvenida:** sale mientras `!S.onboarded` (`onbStep===0`, línea 1273), y `reset` la vuelve a poner.
- **La lección de la v7.40:** spec 6e9 H, línea 577. Los descartes de la mecedora y las plantas existen en `arte/aprobadas/casa-v740/`.

**Afuera, con curl:**
- El Observador: flota de 16 años, Riteve 2019 [V].
- El Financiero: la cita del INEC sobre hogares de mayores ingresos [V].
- La Nación: Toyota a la cabeza en 2023 [V].
- Wikipedia: Tercel L40, septiembre 1990–1994, 3.930 y 4.110 mm.
- Wikipedia: Android Nim 1978 y Mario 64. Los marcó [R]: es conservador.
- Rive: «Randomize Exit» y «negligible», textuales.
- Apple HIG, Accesibilidad: textual.
- Yigüirro, Ley 6031 de 1977: la confirmó la verificación del 7 oct (El Observador).

**Marcas:** son honestas o conservadoras. No hallé ninguna [V] falsa.

**Prompts:**
- Sin marca ni nombre de modelo: «generic, no real make or model», y «model names» en AVOID.
- Usan la paleta del arte, son solo de día y la noche sale por script.
- Siguen la convención: en inglés, con STYLE, FORMAT y AVOID, y la línea de la regla 9.
- No copia arte, texto ni código de otras apps. Animal Crossing aparece como referencia, con «no copiar el reloj real».

**Encargo:**
- Mide A–E una por una.
- El loop corre siempre: tiene base continua y eventos al azar.
- El carrito es genérico.
- Cumple que WCAG 2.2.2 quedó fuera, y mantiene reducir movimiento.

**Forma:** voseo cuando se dirige a Wilmer, «Cómo llegué aquí» con los sesgos, y una tabla de fuentes que dice quién es cada una y qué vende.

**Sin datos privados:** no hay nombres de modelos de IA, apellidos de Wilmer ni `.xlsx`.

**Git:** el commit está solo en `claude/investigacion-finerd`, no en `main`.

## No pude comprobar

- **Tico Times y foro de Godot:** CONNECT 403. Lo de «many Costa Ricans do not have cars» queda [R], como lo marcó el autor.
- **Revista Herencia de la UCR:** 403 (000).
- **El informe de la OCF:** no lo busqué, para cuidar el tope. Por eso la base exacta del 47 % sigue abierta.
- **Tide Guide en el ADA 2026:** no lo volví a revisar; sigue con la marca de F1 [V\*].
- **Maquetas y aparatos:** no hay maqueta de 320, 360 y 390 px. No lo comprobé en iPhone, Safari ni ChatGPT; los prompts no están probados.
- **Peso y rendimiento en un teléfono:** no medidos.

## Cómo llegué aquí

- **Qué supuse:** que lo que más pesa para Wilmer es «Lo esencial», la recomendación, las preguntas y los prompts, porque los va a pegar en ChatGPT. Por eso revisé esas partes antes que el resto.
- **Qué pesé más:** las cifras que sostienen el argumento del carro (la OCF), lo que el guion le hace a la app de verdad (`loadDemo`, la regla global) y que lo que Wilmer pidió en D esté completo.
- **Dónde dudo:** en la base del 47 %, que es una inferencia mía a partir de las otras cifras de la misma nota, y en las ruedas en 3/4, que no probé.
- **Sesgos:** como revisor, tiendo a buscar fallas y a pedir que todo se marque. Puede que algunos de los «Arreglar» menores no cambien ninguna decisión de Wilmer.
- **Pasos:** usé 25 de unos 40.

---

## Qué se hizo (coordinación, 8 oct)

| Punto | Dónde quedó |
|---|---|
| 1 · OCF 47 % | «Lo esencial» 6 y sección 3: «el 47 % de quienes tienen deudas, según la prensa; base no clara». Lo falso, tachado. |
| 2 · D | Guion con el logo; pregunta 5 nueva (con o sin acercamiento, con la recomendación del autor: sin acercamiento); «sin zoom en ningún caso» tachado. |
| 3 · Prompt 1 | Tamaño y cielo entre corchetes, que se llenan con las preguntas 1 y 6; sin «Fill the canvas»; nota de los corchetes arriba de los prompts. |
| 4 y 5 · Datos de ejemplo, borrar todo, cita | Corregidos y tachados en la sección 1 y en el guion; cita textual de CLAUDE.md. |
| 6 · Fundido | Corregido en «Lo esencial» 10, en la sección 4 y en el guion: sin animación hasta que se decida cambiar la regla global. |
| 7 · Peso | 530–570 KB en bruto y +200 KB neto, a 10 y a 1,6 Mbps. |
| 8 · Luz de ventana | Prompt 11 nuevo, marcado como no probado. |
| 9 · Ruedas | Riesgo en la tabla de piezas. |
| 10 · Adjuntos | Una sola lista, con rutas. |
| 11 · Renovar | En «Lo esencial» 2, con el costo de C completa. |
| 12 · «ya vio» | Corregido: «leyó en la propuesta escrita». |
| 13 · Toyota | «en 2023». |
| 14 · 320 px | ~55 px, marcado [I], por medir. |
| 15 · Hosts | Agregados `ticotimes.net` y `forum.godotengine.org`. |
| 16 · Skills | Línea en la nota de arriba. |
| 17 · Citas en inglés | Traducidas, con el original al lado. |
| 18 · Puntero | `LEEME.md` en esta carpeta. |
| 19 · Modelos en encargo | Cambiados por niveles en `encargo.md` y en `docs/ESTADO.md`. |
| Preguntas (sesión, tema, redibujar la casa) | En el guion («Dos puntos abiertos») y en la pregunta 1 (achicar por código). |

## Segunda revisión (confirmación de los arreglos, el rápido, 9 de ~15 pasos)
Veredicto: «falta poco»; ningún retoque cambia lo que se le pregunta a Wilmer. Lo que encontró y cómo quedó (marcado «[corregido tras la segunda revisión]» en el informe):
- Prompt 1: el FORMAT también entre corchetes (fondo transparente o cielo pintado, pregunta 6).
- OCF: «el 47 % de las personas encuestadas… parece ser entre quienes tienen deudas» (la base es inferencia, no [NV]); la flota de 16 años es «en 2019».
- «150 KB brutos… sin calle» (texto del autor sin marca): ahora 150–200 KB [I], con la casa de hoy achicada por código y la calle y el poste aparte.
- La marca de llegada: en los datos de la app, guardada al empezar la llegada; «solo la primera vez que se instala la app» en la recomendación, el loop, el guion y la pregunta 2.
- Prompt 11: aviso de que puede salir igual que el 2; «Image 1» se adjunta primero.
- Pasos (39 del agente, 44 de la herramienta), skills que no aplicaban, el dato del INEC que no se buscó, la cita «me gustó es ver la casa más grande» y C completa «pesa parecido».
- Las notas del investigador no se corrigen (lo dice `LEEME.md`).
- No se cambió: «Lo esencial» sigue en párrafos largos. La página de preguntas con maquetas es lo que Wilmer va a usar.
