# K233 · ¿Alcanza algo votado para marcar VIEJA igual_color? (1 dic, 7:2x a. m. CR)

Pregunta de la directora (07:15Z): qué voto o palabras de Wil respaldan dejar de comparar la v8 contra la v7.113, y si alcanza para marcar VIEJA igual7113 e igual_color.

## Lo que leí
- lni42k en a60f1de9 (d3a19335 y 1afc4474 son ancestros; comprobado con git).
- Wil, 19 nov 02:18:18Z (cmsg_0133ZathTTJuAGqCPyYETvPG3hSmF8rKFYphqqUs2MWqa7), leído entero: «Si dale y no ha terminado pero puedes irlo revisando o no?». No nombra ninguna prueba.
- Commit f2d38f54 (19 nov 02:19:37Z, 79 s después): «Wil, 19 nov 02:18:18Z: sí a la propuesta». Marca VIEJAS igual7111, igual7112 e igual7113, y nada más. No encontré el texto de la propuesta que Wil contestaba (no lo busqué página por página en el chat del project).
- Spec 6v8 (12 nov 20:10:03Z «si», plan 20:08:24Z «ok»): «la beta sale con el reskin solo si las pruebas pasan en verde». 6v8.0 regla 1: «Ninguna frase ni cifra cambia»; una frase nueva vuelve a Wil. 6v8.1 fila 14 y 6v8.8: el sistema de Vidrio a todas las pantallas, por familia. Ninguna de estas partes dice que se deje de comparar contra la v7.113 ni nombra pruebas.
- LEEME (lni42k): igual_color «v7.114 (spec 6bp.3 punto 8): con el color ninguna cifra cambia contra la app de antes del color». Sin marca.

## Lectura
1. **igual7113**: ya está VIEJA desde f2d38f54. Se queda. Su cita es débil: el mensaje no nombra pruebas y el «sí a la propuesta» sale del commit, no de Wil. No es error que reabra nada: es la marca que la rama trae desde el 19 nov.
2. **igual_color**: no alcanza. El «sí» del 19 nov, según el mismo commit, cubre tres pruebas con nombre; igual_color existía (11 nov) y no entró. 6v8 y 6v8.8 no dicen nada de comparar versiones, y 6v8.0 regla 1 va en contra: pide que ninguna cifra cambie, que es justo lo que igual_color mide. Marcarla VIEJA pide las palabras de Wil (la misma regla que el Constructor escribió en el LEEME junto a k181_verde: «sacar una prueba de la lista pide la suya»).
3. **Camino sin Wil**: ponerla al día, como bu_igual en a60f1de9 (la referencia con las capas de la v8 y lo votado, cada permiso con su sección). Así sigue midiendo que el color no cambia cifras. Si no se puede, queda roja y va a tarjeta.
