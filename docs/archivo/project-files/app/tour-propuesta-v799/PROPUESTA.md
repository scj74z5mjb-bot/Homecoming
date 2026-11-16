# El recorrido de cada pestaña: qué se queda, qué sale y qué cambia (borrador para Wil)

4 nov 2026. Pedido de Wil (15:50:42Z): «el tour de progreso está malo, no toma en cuenta los cambios que ya hemos hecho, hay que rehacerlo. Revisa todo el tour de cada una de las páginas y lo consultas con fable antes de mostrármelo». Aquí también va el recorrido del PRO del paquete de navegación (P045, paso 4; textos aprobados 3A), para no hacer el trabajo dos veces.

Fotos: `fotos/` (v7.98, datos de ejemplo, 440 × 956, de día). Cada paso tiene su foto `pestaña-N.png`, y cada pestaña entera, `pagina-pestaña.png`.

**Nada de esto está en el código.** Los textos nuevos llevan la marca **[nuevo]** y esperan tu visto bueno, en español y en inglés.

## Hoy: 4 pasos. Se queda igual
| Paso | Ilumina | Texto | Propuesta |
|---|---|---|---|
| 1 | «Tu deuda, en horas de trabajo» | «Lo que debés, dividido entre lo que ganás por hora. Cada pago trae horas de vuelta a casa.» | Se queda |
| 2 | La tarjeta «Tu próximo pago», con «Ya pagué» | «Cuando pagués, tocá aquí» / «La app no ve tu banco. Así baja tu deuda aquí.» | Se queda |
| 3 | «Hasta tu día de pago» | «Es un cálculo: lo que te queda hasta tu día de pago.» | Se queda |
| 4 | La pestaña Deudas | «Abajo están las 4 pantallas. En «Deudas» ves a cuál le toca primero y cuándo terminás.» | Se queda |

Hoy no tiene nada viejo. El paso 2 dice «La app no ve tu banco»: sigue siendo cierto con «Pegar lo del banco», porque lo pegás vos. «Ahorro de emergencia», «Se va primero» y «Tus próximos pasos» no salen en el recorrido. Para mí está bien así, porque son 4 pasos y Hoy es lo primero que se ve.

## Deudas: 3 pasos. Se queda igual
| Paso | Ilumina | Texto | Propuesta |
|---|---|---|---|
| 1 | «Tu plan» | «Cuánto pagás al mes, si seguís así.» | Se queda |
| 2 | «Lo de más va a Tarjeta. Terminás…» | «A cuál le toca primero» / «Todas reciben sus pagos. Cuando una se termina, va a la siguiente.» | Se queda |
| 3 | La lista, con la demostración de deslizar | «Atajo para «Ya pagué»» | Se queda |

Con una sola deuda, el paso 2 es «Probá sin miedo» (¿Y si…?). Con ₡0 de más no sale «A cuál le toca primero» (spec 8e, 14 A). Los dos casos se quedan.

## Tu plata: 2 pasos. Se quedan, con una pregunta sobre «Pegar lo del banco»
Los 2 pasos se quedan: «Lo que te queda» y «Tu mes». El paso 1 ilumina también «Por día» y «Hasta tu día de pago», y el texto ya habla de «por día».

**Con lo básico y el salario anotados** (como en el ejemplo, con o sin el PRO; spec 6ad.3), el paso 1 usa el texto largo: «…menos lo que anotaste en «Otros» y lo que te pasaste. Tu ahorro de emergencia está en Progreso.» Es así a propósito, porque desde la v7.87 «Lo que anotaste» también sale sin el PRO. Se queda.

**El recorrido del PRO no cambia, ya está aprobado** (3A, 29 oct, en español y en inglés; P045 paso 4). Sale una vez, cuando se guardan los montos de los grupos por primera vez (spec 6u.4.7). No reemplaza al recorrido de la pestaña:
| Paso | Ilumina | Texto aprobado (ES / EN) |
|---|---|---|
| 1 | La tarjeta de los grupos | «Tus grupos. Cada cajita con punto de color es un grupo. El número es lo que te queda hasta tu día de pago.» / «Your groups. Each box with a colored dot is a group. The number is what you have left until payday.» |
| 2 | La cajita de Comida, con el puntito que late | «Anotá un gasto. Tocá el grupo y escribí cuánto gastaste. Se resta solo.» / «Log a purchase. Tap the group and type what you spent. It's subtracted for you.» |
| 3 | «Cambiar» los montos | «Cambiá los montos. Acá decidís cuánto va a cada grupo y de qué color.» / «Change the amounts. Here you choose how much goes to each group and its color.» |
| 4 | «Pegar lo del banco» | «Pegá lo del banco. Cuando pagás con tarjeta, el banco te manda un mensaje o un correo. Copialo, tocá acá y pegalo en el cuadro. La app saca el monto y el comercio.» / «Paste from your bank. When you pay by card, your bank sends you a text or an email. Copy it, tap here and paste it in the box. The app picks out the amount and the store.» |

- Para construirlo, el motor del recorrido tiene que aprender a hacer latir otra cosa además de «Ya pagué» (paso 2). Es trabajo de código, sin texto nuevo.
- El spec 6u.4.7 dice 3 pasos. Lo aprobado son 4, así que el spec se pone al día antes del código.
- **«Pegar lo del banco» es gratis** (spec 6ad.1): sin el PRO, el botón también está en Tu plata, y ningún recorrido lo explica. Depende de tu tarjeta de hoy:
  - si lo **escondemos** en la beta, el PRO queda con 3 pasos y ningún recorrido lo nombra;
  - si lo **dejamos**, propongo un paso 3 en Tu plata sin el PRO, con el mismo texto del paso 4 del PRO (sin texto nuevo). El botón solo existe con el salario y lo básico anotados; sin eso, el paso no sale.

## Progreso: está malo. Se rehace con 4 pasos
**Qué falla hoy** (fotos `progress-1.png` y `progress-2.png`):
- **Paso 1, «Tu tarrito»:** ilumina solo el dibujo. Las horas («56 h horas a casa»), «Faltan 117 h…» y la barra «Cuánto del camino llevás» quedan afuera del marco. El texto sí es cierto: el tarrito se llena hasta el siguiente logro de horas (8, 40, 173, 346, 519, 1038 y 2076 h), y cada uno trae su sticker.
- **Paso 2, «Si te equivocaste»:** ilumina «Deshacer el último pago», que está al final de la página. La tarjeta queda flotando sobre media pantalla gris vacía.
- **No salen** «Tu lista» (v7.82) ni el ahorro de emergencia, que pasó de Tu plata a Progreso. Tu plata dice «Tu ahorro de emergencia está en Progreso», pero el recorrido de Progreso no lo muestra.

**Propuesta:**
| Paso | Ilumina | Texto |
|---|---|---|
| 1 | La tarjeta del tarrito entera: dibujo, horas y barra | Se queda el texto de hoy: «Tu tarrito» / «Se llena con las horas que traés de vuelta, hacia tu siguiente logro. Cada logro trae un sticker.» |
| 2 | «Tu lista» | **[nuevo]** «Tu lista» / «Tus deudas en el orden de tu plan, y cuándo terminás cada una.» · EN: «Your list» / «Your debts in your plan's order, and when you finish each one.» |
| 3 | La tarjeta «Ahorro de emergencia» entera, con «Agregué» y «Usé» | **[nuevo]** «Tu ahorro de emergencia» / con lo básico anotado: «Cuando metás o saqués plata del ahorro, anotalo aquí. Las marcas son 1, 2 y 3 meses de lo básico.»; sin lo básico: «Cuando metás o saqués plata del ahorro, anotalo aquí.» · EN: «Your emergency savings» / «When you add or take money from your savings, record it here. The marks are 1, 2 and 3 months of your essentials.»; without essentials: «When you add or take money from your savings, record it here.» |
| 4 | «Deshacer el último pago» | Se queda el texto de hoy: «Si te equivocaste» / «Tocá «Deshacer el último pago». El saldo vuelve a como estaba.» Se arregla para que la tarjeta no quede flotando. |

- El paso 4 se queda porque nada más lo explica: «¿Cómo funciona esta pantalla?» abre este mismo recorrido.
- Sin pagos anotados: el paso 4 es el de hoy, «Tu álbum», que ilumina la fila «Tus logros». Se queda.
- Sin deudas: el paso 2 no sale.
- «Historial de pagos» no tiene paso: se explica solo con su título.

## Lo que se arregla en todos, sin texto nuevo
- Que ningún paso deje la tarjeta flotando sobre un espacio vacío. Se prueba a 320, 390 y 440, de día y de noche.
- La prueba la escribe otro agente desde el spec. Falla con la v7.98.

## Para decidir (Wil)
1. Progreso: los 4 pasos, con 3 frases nuevas (paso 2, y paso 3 con y sin lo básico), en español y en inglés.
2. ¿Le volvemos a mostrar el recorrido de Progreso, una vez, a quien ya lo vio (vos y la beta)? Si no, solo se ve con «¿Cómo funciona esta pantalla?».
2b. Lo mismo con el del PRO: quien ya guardó los montos de los grupos antes de que exista (vos y la beta) no lo vería nunca solo. ¿Sale una vez la próxima vez que abran Tu plata con el PRO?
3. «Pegar lo del banco» en los recorridos: depende de la tarjeta de hoy (esconderlo o dejarlo).
4. Hoy, Deudas y Tu plata se quedan igual. El PRO va como lo aprobaste el 29 oct.

## Notas
- Las fotos son de la v7.98. La v7.99 no cambia las pestañas: solo las hojas con teclado y la bienvenida.
- Va al spec en una sección nueva antes del código. Cambia 6u.4.7 (de 3 a 4 pasos) y 6z.1 («ningún paso apunta al ahorro»).
- Revisión de Fable (high): `/mnt/project-files/revision/tour-propuesta-revisor-2026-11-04.md`. Esta versión ya arregla lo que encontró.
