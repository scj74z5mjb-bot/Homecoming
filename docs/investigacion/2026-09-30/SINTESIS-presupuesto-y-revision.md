# Síntesis del 30 de setiembre: dónde vive el presupuesto (A contra D) y revisión del código

Junta tres cosas:

1. la investigación de A contra D (`presupuesto-A-vs-D-investigacion.md`);
2. las 39 personas simuladas que probaron los prototipos;
3. los 10 revisores de código R1–R10 (`revision-codigo/`).

No cambia nada del spec ni del código. Todo lo que dice «decide Wilmer» espera su aprobación (regla 1).

Faltan dos revisiones que siguen corriendo: la de la app en inglés y la de meter letras en los campos. Se agregan cuando terminen.

---

## 1. A contra D

- **A:** una tarjeta «Tu mes» dentro de Tu plata.
- **D:** la pestaña misma se llama «Tu mes».

### Lo que dijeron las personas simuladas

- 39 informes: 32 prefieren D y 7 prefieren A.
- **Ese número exagera.** Mi prototipo tenía errores que perjudicaron sobre todo a A. R1 y R7 confirmaron que no son de la app:
  - la Tarjeta BAC fija en ₡55,500, que hacía que ₡305,000 «no cuadrara»;
  - el aguinaldo fijo;
  - filas de A que se veían tocables y no hacían nada;
  - el texto «del 24 al 23».
- **No son personas.** Son el mismo modelo haciendo de personas. Sirven para hallar tropiezos obvios, no para medir preferencias.

### Lo que se repite, y vale para A y para D

- **El ahorro se lee mal.** «₡60,000» se lee como lo ahorrado, cuando es lo que se aparta al mes.
- **El ahorro tiene dos nombres:** «Apartá para imprevistos» y «Ahorro de emergencia».
- **Palabras que no se entienden:** «mínimos», «tu plan» y «+ ₡84,500 más». Con préstamos la gente dice «cuota».
- **«Salario» y «el 24» no calzan** con quien cobra por quincena, por semana, pensión o ingreso variable.
- **Quieren una orden con verbo y monto en Hoy.** No quieren sumar a mano.
- **Un número que no cuadra quita la confianza** en toda la app.
- Letra gris pequeña.

### Veredicto

**Híbrido.** Construir A de forma que pasar a D sea solo cambiar nombre y orden, y decidir con la beta pequeña antes de la beta amplia.

Umbrales propuestos (son criterio del agente investigador, no datos):

- **Pasar a D** si 2 o más personas no encuentran el desglose en A **y** 3 de 5 abren el mes cada semana.
- **No pasar a D** si 2 o más no encuentran el ahorro en D, o dicen que D se siente pesado.

Opción para medirlo: un contador local de cuántas veces se abre el mes. No se envía a ningún lado. **Decide Wilmer.**

---

## 2. Revisión del código (R1–R10, v7.49)

Encontraron 70 hallazgos (uno de R2 es una observación de texto). Casi todos están reproducidos con script; los PLAUSIBLE están marcados en cada informe.

Verifiqué por mi cuenta tres de ellos:

- **R8-01:** corrí el parser. «¢150.000», «CRC 150.000» y «150.000 colones» se guardan como 150.
- **R2-02:** leí el código. `monthRegular` usa el mes de la fecha del pago.
- **R10-01:** revisé la captura. El engranaje queda cortado a 320 px con letra al 150 %.

Lo que salió limpio:

- **Seguridad:** no hay XSS, aunque se saltara la validación.
- **Idioma:** 779 claves en español y 779 en inglés, con los mismos `{x}`.
- **Contraste:** ningún gris baja de 4,5:1.
- **Motor:** `simulate` coincide con `mathcheck.py`.

### 2a. Graves: cambian números o pierden datos (todos necesitan spec)

| Id | Qué pasa | Por qué necesita decisión |
|---|---|---|
| R2-01, R2-02 | Un pago cuenta en el mes de su fecha, no en el mes de la cuota. Si pagás el 30 la cuota del 5, la app la sigue pidiendo; anotarla otra vez baja el saldo dos veces. | Hay que guardar a qué mes va cada pago (`p.for`) y preguntar cuando la fecha cae en otro mes. Es texto y comportamiento nuevos. |
| R1-01 | Un pago menor que el mínimo cuenta como «pagado» y «a tiempo»: ✓, la racha sube y Hoy dice que no hay nada más. | Decidir qué es un pago parcial y qué se dice. |
| R8-01, R8-02 | «¢150.000» se guarda como 150. Un saldo mal escrito en «Cambiar» deja la deuda en 0 y regala stickers para siempre. | Espera el plan de la revisión de campos (`campos/PLAN.md`). El arreglo sin texto nuevo es posible: no guardar lo que no se pudo leer. |
| R3-01 | Si Safari bloquea el almacenamiento, la app dice «Pago registrado» y pierde todo sin avisar. | Hace falta un aviso nuevo. |
| R3-03 | Datos con forma rara dejan la pantalla en blanco para siempre. | Decidir qué ve la persona: empezar de cero guardando una copia, o un aviso. |

### 2b. Se pueden arreglar sin cambiar nada visible

El arreglo no agrega texto ni cambia el diseño, o hace cumplir una regla que el spec ya tiene.

- **Robustez**
  - R4-03 / R8-04: guardar una hoja de algo que el otro teléfono borró ya no tira error.
  - R4-01: «Deshacer» del ahorro deshace solo lo propio.
  - R4-02: traer lo último antes de «Sacar a los otros teléfonos».
  - R1-02 / R3-04 / R5-03: restaurar un archivo rechaza montos vacíos y nombres que no son texto, con los errores que ya existen, como en v7.45.
- **Reglas que el spec ya tiene**
  - R7-04 y R3-06: recargar no saca de la bienvenida (CLAUDE.md, Diseño).
  - R7-01 / R3-05: recargar en Armá tu plan recupera la deuda en edición.
  - R7-05: una hoja abierta desde Ajustes vuelve a Ajustes (6e8).
  - R7-03: atrás cierra la hoja de la bienvenida (6e7 A).
  - R7-02: tocar tema o idioma en Ajustes no borra lo escrito.
  - R7-06: la confirmación bloquea la hoja de abajo.
- **Fechas**
  - R2-04: «vence el 31» pasa a ser el último día en meses cortos.
  - R2-03: Hoy se actualiza si cambia el día con la app abierta.
  - R2-08: el aviso del aguinaldo vuelve cada año.
  - R2-09: fecha con formato en Progreso.
  - R8-05: el día de pago con decimales se redondea igual en todas partes.
- **Regla 7** (mismo texto, sale del diccionario)
  - R2-10 y R6-06: frases armadas en el código.
  - R6-01 / R10-05: `aria-label` de Tema y Ajustes.
- **Accesibilidad sin cambio visual**
  - R10-03: el aviso se anuncia y después se esconde.
  - R10-04: los diálogos tienen nombre.
  - R10-06: se anuncia qué opción está elegida.
  - R10-08: reducir movimiento también en el salto.
  - R7-08: foco y Escape.
- **Archivos**
  - R5-01: caracteres de control fuera del .ics.
  - R5-02: `\r` entre comillas en el CSV del presupuesto.
  - R6-09: horas del CSV iguales a las de la app.
  - R6-08: idioma del manifiesto.
- **Service worker**
  - R9-01: buscar versión nueva al volver a la app.
  - R9-02: tiempo límite con señal mala.
  - R9-05: no reescribir 5 MB en cada apertura.

### 2c. Necesitan decisión de Wilmer (texto, diseño o regla)

- **Pagos y racha**
  - R2-05: agregar una deuda borra la racha hacia atrás.
  - R2-06: fecha de fin en Armá tu plan.
  - R2-07: monto del recordatorio.
  - R1-04: no hay texto de «atrasado».
  - R1-03: diferencias de ±₡1 con decimales.
- **Idioma**
  - R6-02: «Todas mis deudas» queda en el idioma de la bienvenida.
  - R6-03: nombres de ejemplo en español con la app en inglés.
  - R6-04: el porcentaje se escribe de tres formas.
  - R6-05: nombres de archivo.
  - R6-07: 26 claves sin usar. No se borran sin permiso (regla 2).
- **Diseño**
  - R10-01: el engranaje se sale con letra grande.
  - R10-02: el recibo se corta con letra grande.
  - R10-07: chips de moneda de 34 px.
  - R7-07: filas del recibo tocables.
  - R2-12: «del 24 al 24».
- **Datos y validación**
  - R3-02: dos pestañas se pisan.
  - R3-07: formato del CSV.
  - R8-03, R8-06 a R8-10: validación de montos. Espera `campos/PLAN.md`.
- **Respaldo:** R4-04, cancelar quema el código.
- **Peso y red**
  - R9-03: presupuesto.html sin internet.
  - R9-04: el mapa WEBP bloquea el arranque; se une a la decisión de peso que ya está pendiente.
- **Textos y otros:** R5-01 y R5-02 solo si se quiere avisar al rechazar.

---

## Cómo llegué aquí

- **Supuse** que la regla 1 aplica a todo lo que la persona ve, también a los mensajes de error. Por eso la lista 2b es corta y la 2c es larga.
- **Puse en 2b los arreglos que hacen cumplir una regla que el spec ya tiene**, aunque cambien algo en pantalla. Ejemplos: recargar no saca de la bienvenida, y la hoja vuelve a Ajustes. Wilmer puede no estar de acuerdo con esa lectura.
- **Pesé más** lo que cambia números o pierde datos (2a) que lo visual. La matemática es lo más importante (regla 10), y un número que no cuadra quita la confianza: eso es lo que más repitieron las personas simuladas.
- **Dudas:**
  - La mayoría de los hallazgos los reprodujeron los revisores en Chromium, no en un iPhone.
  - Yo verifiqué personalmente solo tres.
  - El 32 a 7 no mide nada real.
- **Sesgos:**
  - Las personas simuladas y los revisores son el mismo modelo que yo, así que sus errores se parecen.
  - Tengo interés en quitarle peso a los errores de mi propio prototipo. Por eso los dejé escritos arriba.
