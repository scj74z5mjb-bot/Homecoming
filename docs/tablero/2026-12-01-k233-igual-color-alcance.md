# K233 · ¿Cambiar la referencia de igual_color achica el alcance? (1 dic, 1:40 a. m. CR)

Pedido de la directora (07:33:49Z). La propuesta b del Constructor: medir en la v8 con la punta y el color apagado como referencia, en vez de 2cad764c parchada.

## Lo que leí
- igual_color en lni42k, docstring: «spec 6bp.3 punto 8 y 6bp.1 regla 10: «Ninguna cifra cambia». Compara la app con la de antes del color (2cad764c).» Desde el 11 nov también compara «v7.114 entera», con cada permiso y su sección (permitido7114, permitido7116). O sea, hace dos cosas: (A) el color no cambia cifras; (B) la app entera contra la de antes, salvo lo votado.
- Salvaguardas, 29 oct 15:44:55Z, «Todas por el momento, no queda de otra». La (2) es «nada cambia de alcance sin sus palabras». La (1) es la lista única. La regla de alcance es la 2, no la 1.
- 6 nov 19:16:10Z (cmsg_0133ZathTTJuAGqCPyYETvPG5ZpmCZBCPXJw651L9X2S9m): Wil recortó solo la 1 y la 3 de la propuesta de la directora («recorta 1 y 3»). La propuesta decía: «No se recortan las pruebas de la mate, la referencia independiente, la Revisión xhigh ni Fable antes de cada subida». Las palabras de Wil son «recorta 1 y 3»; lo demás es de la directora.
- K063, la garantía (Wil 6 nov, «la garantía no la tomes subjetiva o solo marketing, es algo que we have to abide»): toda cifra visible tiene una prueba que puede fallar.
- 6v8 (12 nov 20:08:24Z «ok»): la beta sale con el reskin solo si las pruebas pasan en verde. 6v8.0 regla 1: «Ninguna frase ni cifra cambia».
- igual7113 está VIEJA desde f2d38f54 (19 nov). Su cita es débil (ver 2026-12-01-k233-igual-color-votos.md).

## Lectura de Tablero
1. **Para (A), b no achica.** El color apagado contra el color prendido mide justo «con el color ninguna cifra cambia». Mide eso sobre la app que va a salir, no sobre la v7.114.
2. **Para (B), b sí achica.** Con igual7113 VIEJA, igual_color es la única comparación de cifras de la v8 contra la app de antes del reskin que encontré (no revisé bu_igual a fondo). Esa comparación es lo que comprueba 6v8.0 regla 1 en las cifras. Con b se pierde, y hay diferencias de cifra sin atribuir. Perder la única prueba que las ve, sin atribuirlas, achica una prueba de la mate. Por la salvaguarda 2, eso pide las palabras de Wil.
3. **Camino sin Wil:** b para (A), más una comparación solo de cifras contra 2cad764c donde cada diferencia tenga su sección votada (como bu_igual en a60f1de9). Lo que quede sin sección es una fila nueva, no un permiso. Revisión 2 ya está contando esas diferencias (07:36Z); su conteo dice cuánto cuesta.
4. **Si se quiere solo b,** va a tarjeta, con el conteo de Revisión 2 de las cifras sin atribuir.
