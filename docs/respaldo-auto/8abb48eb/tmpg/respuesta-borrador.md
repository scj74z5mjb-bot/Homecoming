BORRADOR de respuesta a Wilmer (no enviado). Su mensaje:
«g1 me gusta con las cajitas y las opciones horizontales / g2 el arte reducido se ve top y podríamos generar una imágen de noche igual pero con la luna en vez del sol / y que arranque en carrusel, en iphone se pues que tengan que scrollear, no? y si agregamos 4 cajitas de informacion? creo que sería mejor no? por que hay espacio en vez de tanto texto como el ver deuda por deuda o de donde sale, es más el aspecto de ponerle flechas para que el usuario lo tome. me avisas y recuerda de ser mindful con los agentes y usage»

---

**Lo que entendí** (si algo no es así, decime):
- De G1: las cajitas y las opciones en filas horizontales con su ícono («Ver los 3 pagos del mes», «¿Te cayó plata extra?»).
- De G2: el arte reducido. De noche, con luna en vez de sol.
- Deudas arranca en carrusel.
- En el SE se baja para ver las cajitas, y está bien.
- G3 queda fuera, porque no la mencionaste.

**El SE:** sí. Bajar es normal. Lo que importa es que el pago y «Ya pagué» se vean sin bajar, y en G1 se ven. Las cajitas quedan abajo.

**Carrusel primero, un costo:** el carrusel (el de E3) no trae «₡140,000 al mes» ni el grupo de compras a cuotas con su total. La lista sí. Arrancando en carrusel, eso queda a un toque.

**Las 4 cajitas, mi opinión honesta:** me gusta la idea de la flecha. Que toda la cajita se toque, con «›», es más claro que dos líneas de enlace. Pero tengo tres reparos:
1. **No sobra tanto espacio como parece.** El espacio libre que se ve es el de E2; en G1 ya lo ocupan las dos cajitas. Lo calculé con las medidas de G1 en Chromium: sin el enlace de abajo, cada cajita mide 158 px. Dos filas no caben enteras ni en el iPhone grande: la segunda termina 39 px debajo de donde empieza la barra de pestañas. Para que quepan habría que achicarlas, por ejemplo con rótulos de una línea, y eso es texto nuevo, que tenés que aprobar. Es un cálculo: no lo armé.
2. **Son cuatro cifras (dos más que ahora) compitiendo con el pago.** La simpleza es el secreto del producto. Para alguien sin educación financiera, cuatro cifras juntas pueden ser mucho. Eso solo lo dicen las pruebas con personas.
3. **La flecha sola no dice adónde lleva.** Hoy «Ver deuda por deuda» lo dice. Sin ese texto, el rótulo de la cajita tiene que bastar. Para VoiceOver se puede usar el mismo texto que ya existe, así que eso no cuesta.

Si vamos con 4, te recomiendo cuatro que ya existen en la app (sin texto nuevo):
- «Tu deuda, en horas de trabajo»;
- «Hasta que te paguen»;
- «Ahorro de emergencia»;
- «Cuánto del camino llevás».

Otra opción para la cuarta es «Gastos del año».

**La luna:** el prompt está listo para ChatGPT, abajo. Adjuntá estas dos imágenes:
- `arte/aprobadas/1-nuevas-11-dia/sunrise-day.png`
- `arte/aprobadas/2-nuevas-11-noche/sunrise-night.png`

La luna tiene que quedar donde está el sol, porque si no, el recorte de G2 la deja afuera.

(prompt en bloque de código: el de `maquetas/prompt-ventana-luna.md`)

**Antes de armar, dos preguntas, para no gastar en algo que no querés:**
1. **Base:** ¿G1 tal cual (sin arte) con las 4 cajitas, o G1 con el arte reducido de G2 arriba?
2. **Las 4 cajitas:** ¿estas cuatro, o cambiás alguna?

Con eso la arma un solo agente del modelo rápido sobre la copia de G1. Yo la mido y el revisor la revisa una vez. Sin rondas de más.
