# Primera pantalla de Homecoming: propuesta sin contexto previo

## La idea, en cinco líneas
1. El título deja de prometer algo abstracto («Tu ritmo. Tu plan.») y dice qué te llevás: «Recuperá tus horas.»
2. Debajo hay una sola pieza que enseña la app en vivo: una tarjeta de noche con 120 cuadritos. Cada cuadrito es una hora de trabajo.
3. Al abrir, aparecen las 120 horas de una deuda de ejemplo (₡360 000 con un salario de ₡519 000; ₡519 000 ÷ 173 = ₡3 000 la hora). Después 42 de ellas se encienden en ámbar, una por una, como ventanas que se prenden al volver a casa.
4. Esa animación de unos 3 segundos cuenta las tres cosas que hace la app: entender (horas), planear (pagar de a poco) y ver el progreso (horas recuperadas). No pide ningún dato.
5. Abajo, siempre a la vista, van Empezar, Ver con datos de ejemplo, el enlace del otro teléfono y la línea de privacidad con un candado.

## Por qué creo que funciona para esta persona
- La deuda que se ve es de ejemplo y está escrita en condicional («Si ganás…»). Nadie ve sus números antes de querer. La primera palabra que acompaña a la deuda es «recuperadas», no «debés».
- El ámbar significa una sola cosa en toda la pantalla: lo que ya volvió a ser tuyo. El rojo, las alertas y los porcentajes no aparecen.
- Apple pide que el onboarding enseñe con interacción y no con instrucciones («Teach through interactivity»). La tarjeta hace eso sin pedir nada.
- La confianza va por tres lados: la frase de privacidad, «Ver con datos de ejemplo» casi tan grande como Empezar, y un tono que no juzga («Sin juicios, sean como sean tus números»; «Un plan puede cambiar. Tu valor no.»).
- Paleta: azul índigo de noche, niebla clara y ámbar de lámpara. Una sola fuente, Bricolage Grotesque, que trae el signo ₡. No hay ilustración: solo tipografía, color y una cuadrícula que es un componente de datos.

## Qué medí (Playwright con Chromium, `deviceScaleFactor: 2`, después de que terminara la animación)
| Pantalla | Ancho de la página | Alto de la página | Elementos fuera de pantalla |
|---|---|---|---|
| 440 × 956, día y noche | 440 | 956 (no hay scroll) | 0 |
| 390 × 844, día y noche | 390 | 844 (no hay scroll) | 0 |
| 360 × 780, día | 360 | 780 (no hay scroll) | 0 |
| 320 × 568, día y noche | 320 | 568 (no hay scroll) | 0 |

- **La prueba puede fallar:** le metí a propósito un bloque de 400 px a 320 y la medición lo detectó (ancho de 416, un elemento fuera).
- **Contraste del texto** (WCAG, calculado sobre el fondo real de cada texto): el mínimo es 6,97:1 de día (bajada y privacidad sobre #EFF0F7) y 8,06:1 de noche. Empezar tiene 15,2:1 de día y 10,9:1 de noche (letra #1A1530 sobre ámbar #FFC15E).
- **Contraste de lo que no es texto:** el borde de las horas por recuperar llega a 3,2:1 de día y 3,0:1 de noche sobre la tarjeta. Las horas recuperadas, en ámbar, llegan a 9,4:1 y 9,9:1. Además se distinguen por la forma (llenas o solo con borde), no solo por el color.
- **Zonas de toque:** tema 44 × 44; English 84,6 × 44 (80,6 a 320); Empezar 56 de alto (48 a 320); Ver con datos de ejemplo 52 (46 a 320); el enlace del otro teléfono 44. A 320 los tres botones de abajo se separan 4 px entre sí; Apple sugiere 12, así que eso queda por mejorar.
- **Reducir movimiento:** con `reducedMotion: 'reduce'`, la pantalla abre ya en su estado final (42 horas encendidas, 120 escrito) y sin animación de entrada.
- **Tema:** sin atributo sigue al sistema; el botón alterna `data-theme="dark"` y `"light"` (lo comprobé: el fondo cambia a #0E1126 y vuelve a #EFF0F7). Guarda la elección en localStorage dentro de try/catch.
- **English:** cambia todos los textos y el `lang` de la página; a 440 en inglés no se sale nada (ancho 440).
- **₡:** `document.fonts.check` confirma que Bricolage Grotesque trae el ₡. También lo comprobé descargando la fuente con `text=₡` y leyendo su tabla de caracteres.
- No hubo errores de consola en ninguna pantalla.

## Lo que no pude comprobar
- No lo probé en un iPhone ni en Safari. Las medidas son de Chromium, así que falta ver en el teléfono las zonas seguras (notch e indicador de inicio), `100dvh` y cómo carga la fuente sin internet.
- No lo probé con personas. Lo importante es saber si «Recuperá tus horas.» se entiende en 5 segundos como una app de deudas y no de manejo del tiempo. Eso lo sostienen la bajada y el ₡ de la tarjeta, pero es una apuesta.
- El fondo del botón secundario casi no se distingue del fondo de la pantalla (1,15:1 de día). El botón se reconoce por su texto (12,8:1), como en los botones grises de iOS. El cuadrito ámbar del logo, de día, es decorativo (1,4:1).
- No medí con texto grande (Dynamic Type) ni con zoom al 200 %.

## Fuentes consultadas
- Apple HIG, Onboarding: https://developer.apple.com/design/human-interface-guidelines/onboarding (enseñar con interacción, onboarding corto y opcional, dejar entrar rápido). Fuente primaria.
- Apple HIG, Accessibility: https://developer.apple.com/design/human-interface-guidelines/accessibility (44 × 44 pt; 4,5:1 hasta 17 pt; reducir movimiento: cambiar desplazamientos por fundidos y quitar el zoom). Fuente primaria.
- Apple HIG, Launching: https://developer.apple.com/design/human-interface-guidelines/launching (la pantalla de carga no es para la marca). Fuente primaria; la leí a través del buscador, no la página entera.
- Guía de apps de deudas para principiantes: https://debtpayofftools.pages.dev/comparisons/best-debt-apps-for-beginners (mostrar pronto una primera ganancia y evitar el lenguaje de alarma o culpa). Es una fuente secundaria con interés comercial y sin estudios citados: la tomé como señal, no como prueba.
- Google Fonts, Bricolage Grotesque: https://fonts.google.com/specimen/Bricolage+Grotesque (cobertura del ₡ comprobada a mano).

## Textos que cambié
| Dónde | Original | Nuevo |
|---|---|---|
| Título | «Tu ritmo. Tu plan.» | «Recuperá tus horas.» |
| Bajada | «Entendé tu deuda, planeá según tu vida y mirá tu progreso. Sin juicios, sean como sean tus números.» | «Mirá tu deuda en horas de trabajo, armá un plan a tu ritmo y recuperá esas horas una por una. Sin juicios, sean como sean tus números.» |
| Nuevo, en la tarjeta | — | «Si ganás ₡519 000 al mes, una deuda de ₡360 000 son» / «120 horas de trabajo» / «42 recuperadas» / «78 por recuperar» |

Sin cambios: la frase «Un plan puede cambiar. Tu valor no.», «Empezar», «Ver con datos de ejemplo», «Ya uso Homecoming en otro teléfono» y la línea de privacidad. En pantallas de menos de 700 px de alto (por ejemplo, 320 × 568) la frase se esconde para que entre todo sin scroll.

Íconos: el sol, la luna y el candado son SVG de una línea. Son íconos de interfaz, no ilustraciones.
