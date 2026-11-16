# Verificación independiente · grupo «color» (P007)

9 nov 2026. Solo lectura. Contra: `scratchpad/v7112/` (v7.112), PENDIENTES.md, DECISIONES.md, avisos-tablero.md, la carpeta `app/p007-color-deuda/`, la revisión del 7 nov y `diseno/pro-presupuesto/PARA-APP.md`. Corrí `contraste.py` (copia propia, `python3 -I`) contra el `index.html` de v7.112.

## Veredicto: P007 · de acuerdo a medias (false)

D es la mejor de las cuatro y la pregunta a Wil es necesaria (texto nuevo y posponer). Pero la pregunta se le esconde a Wil un choque con algo que él escogió, mete más texto del necesario y la prueba propuesta falla por la razón equivocada.

## Hechos: comprobados (14 de 15)

- No hay `d.c` ni `debtC(`: cierto. `ringColor` en 2713: cierto. `shTotal` 2368–2393 repite la cuenta (2372 pedazos, 2393 puntitos): cierto.
- `.dcar-bar` 824–825, riel `--hair`, relleno `--cta`, 4 px: cierto. `BG_C` 2476, `shBgColor` 2547, `okD` 4102 sin clave de color: cierto.
- Palabras de Wil (PENDIENTES:42, DECISIONES:223, spec 3627 y 3387): textuales, con hora. T084 en avisos-tablero:92: cierto.
- Spec 288 dice «por puesto… no se usan en otra pantalla»: cierto. Tres frases nuevas: cierto. Dos rondas de revisión, ninguna tercera: cierto.
- Contraste: mis números dan igual (riel de hoy 2,19–3,36 día y 1,75–2,58 noche; riel D8 3,05–4,67 y 3,11–4,58; H con D8, día 2,95 y 2,90).
- Siete archivos con ese grep: cierto (anillotest, k3-dona y otros tocan `.ring-seg` pero no el color).

## Hechos refutados o inexactos

1. «`:2719 (tlCardHTML)`»: la 2719 es `tlData` (ahí se llama `ringColor`); `tlCardHTML` está en la 2722 y usa `x.c` como `--c` (2724). El fondo es cierto, la cita no.
2. En `color.md` (tabla de opciones): H «ofrece el azul que Wil dijo no ofrecer en grupos». «El azul no se ofrece» es de Diseño (PARA-APP.md, punto 5) y de la nota de DECISIONES:225, no palabras de Wil. Wil escogió «C · paleta nueva» (06:42:29Z) y «usemos la C primero…» (06:27:16Z).
3. «D cambia algo que Wil aprobó (W41)»: exagerado. Las palabras de W41 (DECISIONES:110, 10 oct) aprueban tamaño y porcentajes, no «por puesto». Y «no se usan en otra pantalla» ya no rige: Tu lista usa esos colores desde la v7.82 (spec 3975).

## Lo que el análisis no vio

- **Choque con una elección de Wil.** 28 oct 06:27:16Z, pregunta «¿Colores del anillo para los grupos?»: «Otros colores» (PARA-APP.md:11; DECISIONES:225). Wil separó la paleta de los grupos de la del anillo. D pone las deudas en la paleta de los grupos: con el PRO prendido, «Rosado» puede ser la deuda Tarjeta y el grupo Familia. Eso es (c): hay que decírselo en la pregunta.
- **¿Para todos o solo PRO?** T084 (21 oct) dice que las barritas de colores salen con el PRO. «Las dos» se dio dentro del rediseño del PRO. El 27 oct Wil habló del carrusel, que es de todos. La propuesta supone «todos» sin preguntarlo; la pregunta a Wil no lo nombra.
- **Más texto del necesario.** «Va en su barrita, en el anillo y en Tu lista.» sobra (la gente no lee). Con «Color» y «Color de {debt}» alcanza. Dos frases, no tres.
- **El historial.** Wil, 27 oct: «para historial, la línea con color me gusta pero quiero que… escoger los colores». No se comprobó qué «línea» del historial lleva color de deuda ni si toma el color escogido. En v7.112 solo `ringColor` y `shTotal` pintan por deuda; la barra de la hoja de la deuda es azul y albaricoque (D2).
- **Fotos:** el arreglo de `fotos.py` de la ronda 2 está (línea 67). En D8 noche la letra «D» tapa el final de la frase de Deudas. Es maqueta, no app.

## La prueba propuesta

Puede fallar con v7.112, pero falla porque no existe «Color ›», no por el color. Mejor: escribir `c:'rosado'` en una deuda del localStorage y medir barrita, pedazo del anillo, puntito y círculo de Tu lista; pagar hasta que cambie el orden y medir otra vez; y medir que `#bgCard .bg-big i` sigue en `--cta` (la excepción de Wil, «excepto en la principal superior»). Así falla por el color con v7.112 y cuida lo que Wil pidió dejar azul.

## Lo que yo decidiría

D con riel D8, dos frases («Color», «Color de {debt}»), para todos. Pregunta a Wil, una sola tarjeta con las fotos D1–D8 después de una tercera revisión: «¿Construimos el color de cada deuda antes de la beta o justo después?». Cada opción dice que las deudas usan los 5 colores de los grupos, aunque él los separó del anillo. Recomendada: justo después (cambio M, contraste justo, sin probar con dos teléfonos ni en iPhone). La opción «Dejarlo como está» cierra un pedido que Wil ya decidió: va solo si él la escoge.

## Faltantes

- Contraste entre pedazos vecinos del anillo con los colores de grupos: no medido por nadie.
- `merge3` con dos teléfonos y colores distintos para la misma deuda: no probado.
- 320 px, inglés, iPhone: no comprobados.
- La medida de daltonismo de Diseño (Dorado/Verde ΔE 7,0) contra la de `contraste.py` (13,7): sin cerrar.
- No corrí la app; solo grep, sed y `contraste.py`.
