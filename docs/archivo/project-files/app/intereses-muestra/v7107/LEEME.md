# Muestra de intereses (P111 y P113) con el código real

Estas fotos salen de la app de verdad (rama `proto/v7107` @ a5113d13), no de una maqueta. Se usaron los «Datos de ejemplo», el reloj fijo en el 6 de noviembre de 2026 a las 10:00 y una pantalla de 440×956 (tu iPhone). También hay fotos a 320 para ver que nada se sale.

**Todavía no se ve en beta-prueba.** La fila está escondida hasta que digás sí. Para estas fotos se prendió con una bandera que solo existe en las pruebas.

## Qué mirar
- `progreso-440-dia.jpg`, `-noche`, `-en`: la fila «Intereses en 2026 › ₡331,949» en Progreso, debajo de «Historial de pagos».
- `hoja-440-dia.jpg`, `-noche`, `-en`: la hoja.
  - Arriba va lo que pagaste en intereses este año, con una fila por deuda.
  - Después, «Lo que te ahorrás con tu plan»: ₡2,340,015.
  - Después, las filas «Con tu plan ₡4,125,247» y «Solo el mínimo ₡6,465,262», y cuándo terminás con cada uno.
- `hoja-440-no-termina.jpg`: con solo el mínimo, una tarjeta no termina nunca. La hoja lo dice y no muestra ahorro.
- `hoja-440-no-terminan-dos.jpg`: lo mismo con dos deudas.
- `hoja-440-lo-mismo-sin-pagos.jpg`: no hay pagos anotados este año y tu pago es igual al mínimo. Arriba sale ₡0 con «Todavía no anotaste pagos este año.», y abajo la frase «tu plan paga lo mismo que el mínimo».
- `*-320-*`: lo mismo a 320 px.

## Qué cambió desde la maqueta de las 06:05
- La maqueta tenía números copiados a mano. Estas fotos tienen los números que calcula la app.
- Se agregó el caso de ahorro ₡0, con su frase.
- Corregí un error que encontré al sacar estas fotos: un comentario del código salía como texto en la hoja. Ya no sale. Una prueba nueva revisará que no vuelva a pasar.
- Bajé la frase de ₡0 para que quede a la misma distancia de las filas que el ahorro en grande (18 px).

## Los números
- Los mismos de la cuenta aparte (`pruebas/v7106intereses_ref.py`): este año ₡331,949; con tu plan ₡4,125,247 en 41 meses; solo el mínimo ₡6,465,262 en 63 meses; ahorro ₡2,340,015.
- `mathcheck` da 0 diferencias. La Revisión xhigh dio verde en dos vueltas.

## Lo que necesito de vos
1. ¿Aprobás el lugar, el diseño y los textos (ES y EN)? Están en el spec, 6bf.3.
2. Las notas de la Revisión que quedan para vos:
   - **C3:** «los intereses le ganan al pago» sale también cuando lo que gana es la póliza.
   - **C5:** la hoja no dice que el número sale de la tasa que anotaste.
   - **C8:** la nota dice «Desde hoy», pero el plan cuenta desde el inicio del mes.

Con tu sí, se quita la bandera y sube.

## Medido (Chromium, letra del contenedor)
- No hay nada fuera de la pantalla a 440 ni a 320: el ancho del contenido es igual al de la pantalla en cada foto.
- No hay errores de consola.
- Los detalles están en `res.json`, y el guion para repetirlo en `muestra107.py`.

**No comprobado en el iPhone ni con la letra de Apple.**
