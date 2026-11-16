# K053: «el plan no termina» en planes largos que sí terminan

Maqueta solo para entender. No cambia matemática ni texto aprobado.

**El caso** (de Revisión, D1): un préstamo de ₡3,000,000 con «No la sé» (la app usa 36.48 %) y cuota de ₡80,000. Un microcrédito de ₡800,000 al 51.51 % con cuota de ₡40,000. Pago al mes: ₡121,000. Los intereses del primer mes son ₡125,540, más que el pago.

**Qué pasa de verdad:** el total sube 44 meses, hasta ₡3,976,630. Después baja, y recién en el mes 175 (14 años y medio) queda por debajo de los ₡3,800,000 del principio. Termina en 278 meses (23 años), con ₡29,803,268 de intereses. Lo comprobé con una cuenta aparte de la app: da lo mismo que Revisión.

**Hoy y Deudas son iguales en A, B y C.** Dicen «Tu pago no cubre los intereses» y «así la deuda crece». Eso es cierto. La frase falsa, «el plan no termina», sale solo en ¿Y si…? (plata extra, me sube el salario y gasto sorpresa). Armá tu plan ya usa otra: «la deuda no termina de bajar: los intereses le ganan».

Las imágenes muestran ¿Y si…? con «Si me cae plata extra» de ₡50,000, a 440 px, de día.

- **A, lo de hoy.** Dice «el plan no termina». Es falso: termina en 23 años. Lo bueno es que empuja a subir el pago. El riesgo es que la app dice algo falso, y además no deja ver qué hace la plata extra.
- **B, cambia solo el texto.** Dice «la deuda no empieza a bajar». Es casi cierto: en este caso empieza a bajar recién en el mes 45. No toca la matemática, así que el riesgo es bajo. Necesita tu sí y el inglés. Lo que no arregla: ¿Y si…? sigue sin mostrar cuánto ayuda la plata extra, y no dice que el plan termina en 23 años.
- **C, cambia la regla.** El aviso sale solo cuando el plan de verdad nunca termina. La persona ve «terminás en 278 meses (unos 23 años)». También ve que ₡50,000 una sola vez le recortan 147 meses y le ahorran ₡17,721,023 de intereses. La cuenta aparte da lo mismo: 131 meses en vez de 278. Los riesgos son estos:
  - toca el motor de cálculo y `mathcheck.py`, así que tiene que pasar por Revisión y por las pruebas;
  - un plan de 23 años puede parecer normal, y la persona puede no subir el pago;
  - hay que decidir desde cuántos años un plan cuenta como «termina»; hoy el tope es 100 años;
  - la frase de los meses es texto nuevo;
  - el paso 2 de Armá tu plan dejaría de pedir que subás el pago y aceptaría los ₡121,000;
  - Hoy y Deudas seguirían diciendo «así la deuda crece» mientras ¿Y si…? dice «terminás en 278 meses»: dos mensajes que se contradicen.

**Lo que más pesa:** subir el pago un poco al mes ayuda más que la plata de una vez. Con ₡1,000 más al mes (₡122,000) el plan baja de 278 a 152 meses. Con ₡5,000 más baja a 108 meses. La app ya dice cuánto hay que subir.

En 8,000 casos buscados a propósito, 166 caen aquí, todos de 95 meses o más. Como se buscaron a propósito, ese número no dice cuántas personas lo verían.

En la imagen, las horas suponen un salario de ₡650,000.

Archivos: A.jpg, B.jpg, C.jpg y las tres juntas en ABC.jpg.
