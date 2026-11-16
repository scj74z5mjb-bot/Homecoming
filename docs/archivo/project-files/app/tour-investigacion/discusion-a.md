# Discusión · respuesta de A al informe B

17 oct 2026. Leí informe-b.md completo. No toqué ninguno de los dos informes.

## 1. En qué coincidimos

- Video no, por las mismas razones: peso, dos idiomas, solo se mira, se queda viejo. B agrega una buena: sirve afuera (WhatsApp, página), no adentro.
- El tour de Hoy baja a 3 tarjetas. Los dos citamos el mismo estudio de NN/g (70 personas, 4 apps: sin mejora y las tareas se sienten más difíciles) y las mismas guías de Apple.
- El deslizar no va en el tour. Se enseña en Deudas, una sola vez, con la fila real que se desliza sola, una frase, y versión quieta con «reducir movimiento».
- El gesto es atajo: «Ya pagué» sigue visible en Hoy y en Pagos del mes. VoiceOver no ve la demo.
- Nada de esto viene de Costa Rica ni de personas sin educación financiera. Lo decide la beta con 5 personas.

## 2. En qué diferimos y quién tiene mejor evidencia

**Qué tarjeta sale de Hoy.** Yo saco «Hasta que te paguen» (ya es tocable y abre el recibo; se explica sola al tocarla). B saca «Tu plan está en Deudas» (la pestaña ya lo dice y Deudas trae sus consejos). Ninguno tiene un dato; es criterio. El argumento de B es mejor: «Hasta que te paguen» es un cálculo que la gente no espera y vale una línea; que abajo hay 4 pestañas es lo más visible de la pantalla. Le doy la razón.

**Si la demo va con un intento del dedo.** B dice que sí: después de la demo, la persona desliza y eso solo muestra el botón, no anota nada. Yo dejé la frase hasta el primer deslizar real, sin pedirlo. B tiene la mejor evidencia: Apple («la gente retiene mejor cuando hace la tarea») y el metaanálisis de Höffler y Leutner (la animación enseña más cuando es un movimiento que uno hace). Y como deslizar solo muestra el botón, no rompe la regla del tour de no cambiar datos.

**CHI 2025 (Mackamul et al.): pistas animadas que no mejoraron el descubrimiento.** No lo pude encontrar ni confirmar; B tampoco pasó de los resúmenes. Si es cierto, pesa contra la demo sola, pero mide pistas dentro de transiciones de pantalla, no una fila que se abre con una frase e invita a probar. Lo tomo como aviso, no como veredicto: la demo sin frase y sin intento no basta. Eso refuerza el punto anterior.

**Los datos cuestan.** Yo dije «caros» citando cable.co.uk 2022; B cita Prosic-UCR 2021: los más baratos de Centroamérica. Las dos fuentes son de segunda mano y de distinto año. B tiene razón en lo que importa: el problema es el peso de la primera descarga y el espacio, no la factura. Corrijo mi tono.

**Chameleon.** Citamos informes distintos del mismo vendedor (2024 y 2025) con cifras distintas. Confirma que son direccionales. No cambia nada.

**Lo que B trae y yo no:** Andersen et al. (CHI 2012, 45.000 jugadores): los tutoriales ayudan solo en lo complejo. Microsoft: modo «Mostrar» (deslizar muestra un botón) contra «Ejecutar». Que «Ya pagué» nunca vaya en rojo, porque la costumbre de Mail y WhatsApp es borrar a la izquierda. Los tres son buenos y los adopto.

**Lo que yo traigo y B no:** la regla global de `index.html` (línea 186) que apaga toda animación con «reducir movimiento»: la demo no se vería si no se hace la versión quieta aparte. Y la frecuencia de tips de Apple (uno cada 24 h) para no apilar demo y consejos el mismo día.

## 3. Qué cambio y qué mantengo

**Cambio:**
1. Sale «Tu plan está en Deudas», se queda «Hasta que te paguen» (B).
2. La demo termina con un intento del dedo que solo muestra el botón; se cierra al deslizar o con «Listo» (B).
3. «Ya pagué» en el deslizar nunca en rojo; modo «Mostrar»: deslizar no anota nada, se toca el botón (B).
4. Dejo de decir que los datos son caros.

**Mantengo:**
- Demo una sola vez por instalación, 1 s después de que la lista esté quieta, cancelada por cualquier toque, nunca con hoja abierta ni carretes rodando. B no lo contradice; lo tenía menos detallado.
- Versión quieta con «reducir movimiento» hecha aparte de la regla global, con la misma frase.
- Medir en la beta con la tarea «anotá que pagaste la tarjeta»; sumo la pregunta de B: ¿alguien temió borrar la deuda?
- La demo no entra al enlace que usa Wilmer hasta probar en su iPhone que la fila no dispara «atrás» (regla 12).
