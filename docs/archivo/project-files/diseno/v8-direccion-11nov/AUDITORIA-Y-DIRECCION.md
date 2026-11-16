# Homecoming v8 · auditoría y dirección visual

11 de noviembre de 2026 · hilo de Diseño · fase 1: solo auditoría y dirección. No se editó código. No hubo commits ni push.

## 1. Resumen

La 7.114 no está mal hecha. Le falta un sistema. La veo genérica por tres cosas. Dos se miden: la misma cajita con borde para casi todo, y el índigo usado para siete cosas distintas. La tercera es opinión mía: títulos serif sobre fondo crema.

Financy sirve de base, pero solo su disciplina: bloques planos, un bloque oscuro principal, una familia de letra para títulos y cifras, un solo radio. Su paleta y su estructura no sirven tal cual. El blanco sobre su amarillo mide 1,43:1 de contraste. Es una app de billetera con saldo y transacciones, y Homecoming no tiene ninguna de las dos.

**Antecedente que tenés que saber antes de seguir.** En setiembre rechazaste algo parecido: «Rediseño editorial de la app (fuentes distintas, sin cajitas): "perdimos el aesthetic"» (`docs/DECISIONES.md` de `claude/investigacion-finerd`, línea 288). Y las cajitas las pediste vos, tres veces (12, 20 y 21 de octubre). Lo que propongo abajo cambia la letra y quita bordes. Se parece a lo rechazado. La diferencia es que conserva la paleta, la casa y el voseo, y que lo vas a ver en maqueta sobre tus cifras antes de decidir.

## 2. Qué revisé

- **Fuente de verdad:** la rama `proto/v7114-int`, commit `ba19d6f7`. Solo lectura. No existe `AGENTS.md`: manda `CLAUDE.md`.
- **Contexto de «Git Connection»:** no llegó. Tu mensaje decía «Debajo incluiré contexto exportado» y no venía nada. Trabajé desde el repositorio.
- **Stack:** un solo `app/index.html` de 12,1 MB (1,03 MB sin el arte), sin framework ni build. Tokens en variables CSS. La letra es la del sistema; los títulos van en Georgia negrita. La app no trae ninguna fuente propia.
- **App corriendo:** Chromium a 440×956, día y noche, ejemplo «base», reloj fijo. Cero errores de consola. **No comprobado en iPhone ni en Safari.**
- **Pruebas:** 109 scripts de primer nivel en `pruebas/`. No las corrí porque no cambié nada.

## 3. Inventario

**Recorrido:** bienvenida con la casa, nombre, 3 preguntas, «Armá tu plan» y 4 pestañas.

| Pestaña | Alto a 440 px | Palabras | Cajas con borde | Flechas «›» |
| --- | --- | --- | --- | --- |
| Hoy | 1.271 px | 99 | 4 | 6 |
| Deudas | 2.028 px | 192 | 3 | 8 |
| Tu plata | 1.807 px | 136 | 7 | 11 |
| Progreso | 1.686 px | 117 | 4 | 8 |

La pantalla mide 956 px, sin restar las áreas seguras del iPhone. Deudas ocupa más de dos pantallas. «Caja con borde» está definida en `scripts/LEEME.md`.

**Hojas:** el código tiene 57 funciones de hoja. Varias son ayudantes, así que las hojas reales son menos. No las conté una por una.

**Lo que vi abierto:** 6 hojas (Ya pagué, Ajustes, Debés en total, Deuda, ¿Y si…?, Álbum), las 4 pestañas, la bienvenida y la pantalla del nombre. Estados: con datos, sin deudas y primer uso.

**Lo que no vi:** no alcanza la plata, PRO prendido, todo pagado, la celebración después de pagar, «No se pudo guardar», campos con error, botones deshabilitados, las 3 preguntas y «Armá tu plan». Llamadas a la red en uso: el calendario por suscripción, con su aviso de fallo, y el service worker cuando baja una versión nueva.

## 4. Qué la hace verse genérica

1. **Serif en negrita sobre crema, con tarjetas redondeadas de borde fino.** Opinión, no medida. Es la combinación que más producen las herramientas de IA cuando se les pide algo «cálido y confiable». También es el estilo de Anthropic, que me hizo a mí.
2. **La misma cajita para todo.** Las cajitas las pediste vos, y en hojas sueltas funcionan. El problema es el conjunto: Tu plata apila 7, y hay cajas dentro de cajas («Apartá al mes» dentro de «Gastos del año»). En Hoy, las horas de trabajo, que son la idea central, están en una cajita del mismo tamaño que «Hasta tu día de pago».
3. **El índigo significa siete cosas.** Enlaces, botón principal, botón secundario, pestaña activa, rótulos, números de paso y foco.
4. **Dos colores para la acción principal.** «Ya pagué» es albaricoque. «Empezar» y «Guardar» son índigo. En «Tu plan» hay tres botones apilados y el fuerte está en el medio.
5. **Filas de enlace azul con flecha.** Entre 6 y 11 por pestaña. Opinión: el texto azul como enlace se ve viejo.
6. **Cifras repetidas y párrafos de más.** En Deudas, ₡520,000 sale 3 veces y ₡84,500 sale 3 veces. En Tu plata, ₡800,000 sale 3 veces. Hay párrafos que explican lo que la tabla ya dice.
7. **No hay escala.** El CSS tiene escritos 28 valores de tamaño de letra (solo contando `font-size`), 7 pesos y 23 radios. En las 4 pestañas se ven 8 tamaños, 6 pesos y 8 radios.
8. **El arte y la interfaz no comparten ninguna forma.**
9. **Los números ruedan entre 0,9 y 1,8 segundos.** Opinión: es lento después de la primera vez.

Lo que funciona y se conserva: la tarjeta «Tu próximo pago» con una sola acción, el lenguaje directo, el contraste (tinta sobre papel: 12,56:1) y la casa de barrio.

## 5. Lo que no se toca

- `simulate` y toda cifra. `mathcheck.py` y las referencias independientes siguen en verde.
- La forma de los datos guardados en el teléfono.
- El calendario por suscripción (`netlify/functions/cal.mjs`, `/api/cal/`), que es la integración en uso. El respaldo cifrado está en pausa (`servidor/pausa/sync.mjs`); sus hojas siguen en el código.
- El diccionario ES/EN con paridad 1:1. El piloto no agrega ni cambia frases.
- `esc()`, el service worker y la caché por versión, los `.ics`, la exportación, y el gesto de atrás.
- Los anchos 320, 360, 390 y 440, el día y la noche, y «reducir movimiento».
- Lo aprobado hoy: M1 a M5, los 12 colores de deuda y J1. La v8 parte de ahí.

**Decisiones del libro que la v8 reabre:** las líneas 279 («Paleta, tipografía y tarjetas de v6: se conservan tal cual») y 288 (el rechazo de setiembre) de `docs/DECISIONES.md` en `claude/investigacion-finerd`, «todo con cajitas» (20 oct) y la duración de los carretes.

## 6. Las 4 referencias de Figma

Entré a las 4 con la cuenta conectada. Ninguna dio error.

| Archivo | Qué trae | Qué vi |
| --- | --- | --- |
| Financy | 4 pantallas (Onboarding, Home, Wallet, Savings) y 1 lámina de fuentes y colores | Todo. Leí los valores del Home con las herramientas de Figma. |
| Financial Dashboard | 1 frame de escritorio | El frame |
| Finance App (PhonePe) | 1 pantalla y 1 portada | La pantalla |
| iBank | 89 pantallas y una página de estilo | 5 pantallas y la página de estilo |

**Valores de Financy, leídos del archivo:** Plus Jakarta Sans SemiBold para títulos y la cifra grande (32, 20 y 18 px). Inter para el resto (de 18 a 12 px). Fondo `#F3F3F3`, bloque blanco, oscuro `#242424`. Coral `#E0533D`, rosado `#E78C9D`, amarillo `#EED868`, azul `#377CC8`, verde `#469B88`. Radio de 10 px en todo. Margen de 24. Sin bordes y sin sombras.

**Mi opinión.** Entiendo por qué te atrapó: tiene decisión. Bloques de color plano, un bloque negro principal y formas que se cortan en los bordes. Eso le falta a Homecoming. Pero tiene cinco problemas:

1. **Es una muestra, no un sistema.** Cuatro pantallas. No trae formularios, hojas, errores, estados vacíos ni modo oscuro.
2. **Falla en contraste.** Blanco sobre amarillo: 1,43:1. Sobre rosado: 2,43:1. Sobre coral: 3,84:1. El mínimo para texto es 4,5:1.
3. **Usa cuatro colores saturados en una misma pantalla.** Tu encargo pide lo contrario. Con 4 metas se ve bien. Con 12 deudas no.
4. **Las cifras no caben.** Sus tarjetas de 156 px muestran «$699». Las tuyas muestran «₡16,220,000».
5. **Tampoco es actual.** Muestra un iPhone 13 Mini y una tarjeta que vence en 09/23. Cambiar una plantilla por otra no da identidad.

**Las otras tres.** Financial Dashboard es de escritorio y Homecoming no tiene escritorio; rescato la tabla sin cajas y la barra con el porcentaje grande. PhonePe es una sola pantalla morada; no aporta. iBank usa Poppins y morado `#281C9D`; su estilo no sirve, pero las 5 pantallas que vi sirven como lista de estados (confirmar, éxito, fallo), y el archivo trae 89. Recomiendo trabajar con dos referencias: Financy para la base visual e iBank para los estados.

## 7. El mercado

Hice 4 búsquedas. Salieron listas de recomendación con comisión de afiliados. No encontré análisis de diseño serios y **no vi ninguna app por dentro hoy**.

De mi entrenamiento, sin comprobar hoy: Copilot Money, Monarch, YNAB, Nubank, Wise y Monzo comparten una cifra grande por pantalla, una letra con carácter, superficies planas y poco color.

En Costa Rica salió BeHack, que presupuesta por quincena en colones. Solo leí el resumen del buscador: unas 10.000 descargas según quien la creó. No encontré ninguna app que muestre la deuda en horas de trabajo. Esa sigue siendo la ventaja de Homecoming, más que el estilo.

## 8. Dirección propuesta: «Puerta»

El nombre viene del logo: la «h» con la puerta. Esa forma, un rectángulo con las esquinas de arriba redondeadas, sería el recorte propio de los bloques.

**Todo lo de esta sección es propuesta.** Se confirma con maqueta a 440 px antes de tocar el spec.

**Principios**

1. Una cifra principal por pantalla. Lo demás son filas.
2. Bloques planos. La jerarquía sale del fondo y del tamaño.
3. Cada color significa una sola cosa.
4. Dos radios y la puerta.
5. Una línea por fila. Las explicaciones viven en «¿Cómo funciona esta pantalla?».

**Paleta de día**

| Nombre | Valor | Función única | Contraste |
| --- | --- | --- | --- |
| Fondo | `#F4F2EE` (nuevo, menos amarillo) | Fondo de pantalla | Tinta encima: 12,65:1 |
| Bloque | `#FFFFFF` | Listas y campos | Tinta encima: 14,14:1 |
| Tinta | `#252B3A` (el de hoy) | Texto, y el bloque oscuro principal | Papel encima: 12,56:1 |
| Albaricoque | `#F1B38C` (el de hoy) | La acción principal, una por pantalla | Tinta encima: 7,79:1 |
| Índigo | `#304DB5` (el de hoy) | Avance y selección | Sobre blanco: 7,36:1 |
| Verde | `#285F55` (el de hoy) | Plata u horas que volvieron | Sobre blanco: 7,35:1 |
| Rojo | `#B3261E` (el de hoy) | Falta plata, o error | Sobre blanco: 6,54:1 |
| Celeste | `#DBE5F1` (el de hoy) | Bloque teñido, máximo uno por pantalla | Tinta encima: 11,1:1 |

Los 12 colores de deuda quedan como punto, segmento de dona y barrita. Nunca como fondo de tarjeta. Ahí me aparto de Financy a propósito. El único color nuevo es el fondo. Si en la maqueta preferís el crema de hoy, se queda. La noche no tiene valores todavía: se define en la maqueta.

**Riesgo propio de esta dirección.** Sin borde, el bloque blanco sobre el fondo mide 1,12:1. Casi no se distingue. El botón albaricoque sobre el fondo mide 1,62:1. Financy tiene el mismo problema. La maqueta tiene que probar si alcanza, o si hace falta un fondo más oscuro o una raya fina.

**Letra.** Una sola familia: Plus Jakarta Sans, con cifras tabulares. Revisé los archivos de Google Fonts: trae el signo ₡ y cifras tabulares, y pesa unos 49 KB en dos archivos. Tiene que ir dentro de la app, porque funciona sin internet. Opción con más carácter: Bricolage Grotesque (107 KB, también trae ₡). Figtree, Instrument Sans y Onest no traen ₡.

| Uso | Tamaño / interlínea | Peso |
| --- | --- | --- |
| Cifra principal | 40 / 44 | 700 |
| Título de pantalla | 28 / 32 | 700 |
| Título de bloque | 20 / 26 | 600 |
| Lectura y filas | 17 / 24 | 400 y 600 |
| Rótulo | 14 / 18 | 600 |
| Nota | 13 / 18 | 400 |

Financy usa 12 y 14 px para casi todo. Subo los tamaños porque el público incluye gente que lee poco.

**Reglas**

- **Espacios:** 4, 8, 12, 16, 24, 32 y 48. Margen lateral de 20, como hoy.
- **Radios:** 16 en bloques y 12 en botones y campos.
- **Bordes y sombras:** raya de 1 px solo entre filas; 1,5 px en campos; sombra solo en la hoja y en el aviso flotante.
- **Iconos:** una familia de línea, 24 px. La app no usa emojis como iconos. Los que la persona elige para sus deudas son contenido suyo y se quedan, salvo que digás otra cosa.
- **Gráficos:** uno por pantalla, con rótulo directo.
- **Listas:** nombre, una línea de dato, y el monto a la derecha con cifras tabulares.
- **Formularios:** rótulo arriba, campo de 52 px, error en rojo debajo. Filas de dos campos alineadas abajo, como hoy.
- **Botones:** uno albaricoque por pantalla. Los demás, texto en tinta.
- **Movimiento:** 150 a 250 ms. Propongo que el carrete dure 0,6 s como máximo y ruede solo cuando la cifra cambia. Hoy está aprobado en 0,9 a 1,8 s: decidís vos.
- **Anchos:** de 320 a 440 px. La app no tiene reglas para pantallas anchas. Propongo dejar el escritorio fuera de la v8.

| Hacer | No hacer |
| --- | --- |
| Una cifra grande por pantalla | Dos cajas iguales una al lado de la otra |
| Un bloque tinta con la acción adentro | Tarjetas con borde fino para todo |
| Un botón albaricoque por pantalla | Tres botones apilados |
| Color de deuda como punto o barrita | Tarjetas de colores saturados |
| Cada cifra una sola vez por pantalla | La misma cifra 3 veces |
| La casa de barrio como imagen de marca | Fotos de banco de imágenes |

## 9. Piloto y etapas

**Piloto: Hoy más la hoja «Ya pagué».** Hoy es lo primero que se ve y usa casi todos los componentes. «Ya pagué» es la acción central.

Hoy quedaría así, con las frases de hoy sin cambiar:

1. Bloque tinta: «Tu próximo pago», ₡140,000 a 40 px, «Tarjeta», «Toca pagar el 5 de noviembre.» y el botón albaricoque «Ya pagué».
2. Las horas de trabajo, sin caja y a tamaño de título: «1,935 h». Debajo, «56 h menos desde que empezaste».
3. «Hasta tu día de pago» como una fila normal.
4. «Tus próximos pasos» como filas numeradas, y el consejo.

Meta medible: Hoy pasa de 1.271 px a 1.000 px o menos, sin quitar ninguna cifra.

| Etapa | Qué se hace | Prueba que puede fallar |
| --- | --- | --- |
| 0 | Dos maquetas del piloto sobre la app real: «Financy directo» y «Puerta» | Alto, palabras y contraste, antes y después |
| 1 | Vos elegís. Tokens al spec y decisiones al libro | `tokenstest`: falla si el CSS tiene un valor fuera de la escala. Con la app de hoy tiene que fallar. |
| 2 | Hoy y «Ya pagué» en una rama de prueba | `igualv8`: cada cifra es igual en la 7.114 y en la v8. Más la lista completa y `mathcheck`. |
| 3 | Las otras 3 pestañas | Las mismas, más la galería de estados |
| 4 | Las hojas por familia, «Armá tu plan» y la bienvenida | Las mismas, más márgenes y botones a 320, 360 y 390 |
| 5 | Arte: stickers y tarrito | Lectura a 96 px, día y noche |
| 6 | Revisión, `beta-prueba`, tu prueba en el iPhone y `main` | La ronda adversarial de siempre |

Recomiendo hacer las maquetas en HTML sobre la app real y no en Figma. Usan tus cifras, se miden a 440 px y muestran cuánto sale solo con CSS.

## 10. Riesgos

1. **Repetir setiembre.** Ya rechazaste un rediseño sin cajitas y con otra letra porque se perdió el aesthetic. Por eso la etapa 0 son solo maquetas.
2. **Retrabajo.** M1 a M5 se aprobaron hoy. Con la v8, App tendría que construir esas pantallas dos veces.
3. **La casa, los stickers y el tarrito.** Financy no tiene ilustración. Hay que decidir qué se queda.
4. **La matemática.** Mover una cifra puede cambiar cómo se redondea o cuándo se muestra. Por eso la etapa 2 compara cifra por cifra.
5. **Bloques sin borde y cifras largas.** Lo del contraste de 1,12:1, y «₡16,220,000» a 40 px en un teléfono de 320.
6. **Lo que no pude comprobar:** el iPhone, la mayoría de las hojas, 84 pantallas de iBank y las apps del mercado.
7. **Mis sesgos.** Me hizo Anthropic y el crema con serif es su estilo: puedo estar juzgándolo mal. Las 4 referencias son plantillas de agencias, en inglés y en dólares. Ninguna se pensó para Costa Rica ni para gente que lee poco.

## 11. Prompts listos para copiar

**Prompt A · las maquetas del piloto (el siguiente paso)**

```
Hilo de Diseño de Homecoming. Etapa 0 de la v8: maquetas del piloto. No toqués el código de la app. No hagás commits ni push.

Leé primero /mnt/project-files/diseno/v8-direccion-11nov/AUDITORIA-Y-DIRECCION.md (secciones 8 y 9) y scripts/LEEME.md de esa carpeta.


Hacé dos maquetas de Hoy y de la hoja «Ya pagué», en HTML, sobre una copia de app/ de la rama proto/v7114-int. Solo CSS nuevo y el mínimo de marcado. Ninguna frase y ninguna cifra cambia: usá las frases del diccionario tal como están.

1. «Financy directo», solo de día (Financy no trae modo oscuro, no inventés uno): Plus Jakarta Sans, fondo #F3F3F3, bloque #242424, radio 10, tarjetas de color.
2. «Puerta», de día y de noche: los valores de la sección 8. Para la noche, partí de los tokens de noche que ya tiene la app y decí qué cambiaste.

La fuente: bajá Plus Jakarta Sans de Google Fonts, los subconjuntos latin y latin-ext (el signo ₡ está en latin-ext), y metela dentro de la maqueta.

Estados: ejemplo «base», sin deudas y «tight». Tamaño 440×956. «Puerta» también a 320.

Medí antes y después con scripts/medir.js, sin cambiar sus definiciones: alto de página, palabras, cajas con borde y cifras repetidas. Medí el contraste de cada par de texto y fondo, y el de cada bloque contra el fondo. Decí cuánto cabe sin bajar restando las áreas seguras. En el iPhone 13 con la app instalada son 47 px arriba y 34 abajo (docs/ESTADO.md, 7 oct). Para el iPhone de Wil, de 440×956, decí qué valores usaste y de dónde salieron.

Cada imagen lleva su nombre grande adentro. No usés letras sueltas como nombre de opción. Guardá todo en /mnt/project-files/diseno/v8-piloto/.

Escribí «No comprobado en iPhone ni en Safari» donde aplique. Pasá las maquetas por el revisor independiente antes de mostrarlas. Después mandá las imágenes adjuntas y una sola pregunta: cuál dirección sigue.
```

Los prompts B (tokens y decisiones) y C (construir el piloto) son borradores y dependen de la dirección que elijás. Están en el anexo, al final.

## 12. Lo que necesito de vos

Cuatro preguntas. Mi respuesta recomendada a las cuatro es «sí».

1. ¿La beta sale con la 7.114 y la v8 va después? El 9 de noviembre dijiste que la beta sale esta semana. Un rediseño de 4 pestañas, todas las hojas y el asistente no cabe en esta semana.
2. ¿Hago las dos maquetas del piloto (Prompt A)? Sin verlas no hay forma de saber si «Puerta» conserva el aesthetic o lo vuelve a perder.
3. ¿El escritorio queda fuera de la v8?
4. ¿La casa de la bienvenida se queda como imagen de marca, y los stickers y el tarrito se deciden después con maqueta?

## Fuentes y cómo llegué aquí

**Fuentes**

- El repositorio, rama `proto/v7114-int`, y `docs/DECISIONES.md` de `claude/investigacion-finerd`. Fuente primaria.
- Los 4 archivos de Figma, leídos con la cuenta conectada. Fuente primaria. Son plantillas gratis hechas para un portafolio, no productos en uso.
- Google Fonts, archivos de las 6 fuentes nombradas. Fuente primaria.
- [Delfino, noviembre de 2026, sobre BeHack](https://delfino.cr/2026/11/estudiante-de-colegio-creo-una-app-presupuestar-por-quincena-ya-supera-las-10000-descargas). Prensa local. Solo leí el resumen del buscador.
- [NerdWallet](https://www.nerdwallet.com/article/finance/960574) y [Rob Berger](https://robberger.com/personal-finance-software/). Listas que cobran comisión de las apps que nombran. Solo leí el resumen del buscador. Sirven para saber quiénes lideran, no para juzgar diseño.

**Cómo llegué aquí**

- Supuse que la 7.114 es `proto/v7114-int`. Si tu copia de trabajo tiene algo más nuevo, no lo vi.
- Le di más peso a lo medido que al gusto. «Se ve hecho con IA» es opinión: no se puede medir.
- Los valores de «Puerta» son propuesta sin maqueta. Pueden caerse al verlos.
- Duda más grande: si quitar bordes y cambiar la letra repite lo que rechazaste en setiembre.
- Revisión independiente: otro revisor (pedido con el grande y esfuerzo high; 22:42 y 22:48 UTC) recalculó contrastes, medidas y fuentes. Encontró el antecedente de setiembre, que yo no había puesto, y 11 correcciones más. Están aplicadas.
- Skills: usé el de Figma para leer valores y el de documentos. «grill me» está en el repositorio: tomé su formato para las 4 preguntas (cada una con respuesta recomendada). No hice la entrevista por rondas porque primero necesitás ver maquetas.
- Evidencia en `/mnt/project-files/diseno/v8-direccion-11nov/`: dos hojas de capturas (la app hoy y Financy) y los scripts de medida.

## Anexo: prompts B y C (borradores)

**Prompt B · tokens y decisiones (borrador; se afina cuando elijás)**

```
Hilo de Diseño de Homecoming. Etapa 1 de la v8. Wil eligió la dirección «____» (citá su mensaje y la hora).

Escribí el paquete para App con el texto de la sección nueva del spec: colores con su función, escala de letra, espacios, radios, reglas de componentes y de movimiento. El spec lo aplica App en su rama, antes que el código. No toqués app/.

Pasale a Tablero las decisiones nuevas con las palabras y la hora de Wil. Nombrá las que quedan reemplazadas: líneas 279 y 288 de docs/DECISIONES.md en claude/investigacion-finerd, «todo con cajitas» y la duración de los carretes.

Proponé la prueba tokenstest: falla si el CSS tiene un tamaño de letra, un radio o un color fuera de la escala. Corréla contra la 7.114 y mostrá que falla, con la lista de lo que encuentra.

Mostrale el paquete a Wil antes de mandarlo.
```

**Prompt C · construir el piloto (borrador, para el hilo de App)**

```
Hilo de App de Homecoming. Etapa 2 de la v8: el piloto. Rama proto/v8-piloto, salida de la versión que esté publicada en beta-prueba ese día. Comprobá cuál es antes de empezar.


Primero escribí la prueba igualv8: para cada estado fijo de la galería, saca todas las cifras visibles de la versión publicada y de la v8, y falla si alguna difiere. Mostrá que falla cuando se cambia una cifra a mano.

Después construí. Al final corré la lista completa de CLAUDE.md y reportá «X de Y», más mathcheck. Sacá la galería a 440 de día y de noche.

No subás a beta-prueba sin la revisión independiente y sin el sí de Wil.
```
