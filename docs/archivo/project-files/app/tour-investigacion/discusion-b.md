# Discusión · B lee a A

17 oct 2026.

## 1. En qué coincidimos

- Video no. Paso a paso corto y en contexto.
- El tour de Hoy queda en 3 tarjetas.
- El deslizar sale del tour: se enseña en Deudas, una sola vez, con la fila real que se corre sola y vuelve, más una frase.
- El gesto es un atajo. «Ya pagué» sigue a la vista en otros lugares.
- Con «reducir movimiento», la fila queda corrida y quieta. VoiceOver no usa el gesto.
- Falta probar el choque con «atrás» en el iPhone (no comprobado).
- Lo decide la prueba con 5 personas. Casi toda la evidencia es de EE. UU. y Europa.

## 2. En qué diferimos y quién tiene mejor evidencia

**Qué tarjeta sale de Hoy.** A saca «Hasta que te paguen»; yo saco «Tu plan está en Deudas». Ninguno de los dos tiene un estudio. Apple dice no explicar los componentes estándar, y la barra de pestañas es uno: eso me apoya. El argumento de A también es bueno: esa tarjeta ya se puede tocar, y una pista dentro del recibo es ayuda en contexto (NN/g, Apple). Empate. Mantengo la mía con poca seguridad: «Hasta que te paguen» es un monto calculado, y si se lee mal es plata mal entendida. Propongo probar las dos con las 5 personas.

**La frase fija bajo la lista.** A deja la frase hasta que la persona deslice o la toque. Yo la cierro al deslizar o con «Listo». Quien nunca desliza vería la de A para siempre. Eso choca con lo que pidió Wilmer («después quede limpia», «¡pup!»). La evidencia no decide; decide lo que pidió Wilmer. Mantengo la mía y tomo de A que tocar la frase también la cierra.

**Cuándo sale la demo.** A dice «la primera vez que Deudas se muestra con una deuda». Pero según el spec 6m.4, Deudas arranca en carrusel, y el deslizar solo existe en la **lista**. Mi momento es el correcto: la primera vez que se ve la lista. Las protecciones de A son mejores y las tomo todas: después de los consejos de la pestaña, 1 s de espera, cualquier toque cancela, nunca con una hoja abierta ni con los carretes rodando, y nunca más después del primer deslizar real.

**¿Sirve una animación sola?** A se apoya en Apple (WWDC21, «Discoverable design») y en Material («hint motion»), que recomiendan insinuar el gesto con una animación. Yo tengo el único experimento controlado, CHI 2025: las pistas animadas no mejoraron el descubrimiento, ni siquiera lentas (33 y 22 personas). Es mejor evidencia que una guía, pero midió pistas en transiciones, no una demo con frase. Conclusión: la demo sola no basta; la frase tiene que invitar a probar con el dedo.

**Datos móviles.** A dice que Costa Rica sale cara: USD 2,17 por GB (2022). Yo dije que es la más barata de Centroamérica como porcentaje del ingreso (2021). Miden cosas distintas y ninguno abrió la fuente primaria. Retiro «no son tan caros como suponíamos». La conclusión no cambia: el peso importa.

**Chameleon.** A dice que el 72–74 % termina tours de 3–4 pasos. En el informe 2024 yo encontré 33,5 % en promedio y 21,6 % con 5 pasos, y no hallé el 72 % en ningún informe. Son datos distintos del mismo vendedor. Solo sirve la dirección: más pasos, menos gente termina.

**Un dato a revisar en A:** los autores del estudio ISS 2019. A pone «Pook, Malacria, Casiez, Chevalier». Mi búsqueda en la ACM dice Pong y Malacria.

## 3. Qué cambio y qué mantengo

**Cambio:**
1. Tomo las protecciones de A para la demo y sus tiempos (44 px; 0,3 s de ida, 0,6 s quieta, 0,3 s de vuelta).
2. Tomo el aviso de A: la regla global de «reducir movimiento» en `index.html` apagaría la demo, así que la versión quieta hay que construirla aparte.
3. Tomo la prueba de A: «anotá que pagaste la tarjeta». Le sumo mi pregunta: ¿alguien tuvo miedo de borrar la deuda?
4. Tomo lo de Progreso: el consejo sale con el primer pago, no con la pestaña vacía.
5. Retiro lo de «datos baratos».

**Mantengo:**
- La demo, solo en la lista.
- Ninguna frase fija.
- Mi tarjeta de Hoy, pero propuesta como prueba A/B y no como certeza.
