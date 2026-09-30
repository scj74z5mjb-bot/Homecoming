# Simplificar Homecoming · fases 1 y 2: qué medimos y qué dice la evidencia

2026-09-30 · versión medida: v7.50 (entre v7.40 y v7.50 no cambió ningún texto ni el recorrido, así que es lo que leyó la beta tester).

14 agentes:
- 4 midieron la app;
- 4 volvieron a medir por su cuenta (las 4 mediciones quedaron «confiables con correcciones»);
- 4 investigaron;
- 1 escéptico y 1 crítico de completitud revisaron todo.

Nadie propuso textos nuevos todavía. Solo español; `presupuesto.html` quedó fuera.

Punto de partida: `00-sesion-beta-tester.md`.

---

## 1. Lo que está bien medido (números ya verificados)

### Cantidad
- **Antes de hacer nada, una persona nueva lee 553 palabras:** bienvenida 276, Hoy 177, las 4 tarjetas del recorrido 100. Los consejos de las otras pestañas suman 143 más.
- **Hasta anotar el primer pago:** unas 1.290 palabras, 22 pantallas y 22 decisiones (perfil de la tester).
- **Hoy a 320 px** mide 3,7–4,3 pantallas de alto. Al abrir se ven 31–35 de 172–177 palabras.
- **Hoy casi no cambia con el uso:** tiene 177–199 palabras el día 1, el día 90 y el día 365.
- **Progreso con la persona nueva:** 467 palabras. El 79 % es la lista de 26 logros, en una caja con su propio desplazamiento. Con los datos de ejemplo llega a 8–10 pantallas a 320 px. En 2 años de uso: 12–15 pantallas.
- **Elegir camino:** 160–186 palabras, 73 % en gris. Con las dos hojas «¿Qué es?» abiertas llega a 419–445. Con los datos de ejemplo, las dos opciones dan lo mismo y la app dice «Elegí cualquiera».
- **Armá tu plan, paso 1:** 8 cajas para una tarjeta y 9 para un préstamo, con 89–132 palabras. El botón para seguir nunca se ve sin desplazar. Estas son las «muchas cajas» que vio la tester.

### Letra y color
- **89 % de las palabras está bajo 16 px** y 40 % bajo 14 px. El tamaño más usado es 13 px.
- La app fija la letra en 16 px: **no sigue el tamaño de letra que la persona elige en el iPhone.**
- **66–80 % del texto es gris** (#53596A). Pasa el mínimo de contraste (4,5:1) pero nunca llega a 7:1, lo recomendado para vista de persona mayor.
- En Hoy compiten 11 cifras al abrir. El número grande («1,935 h») queda debajo de otro en negrita, y a 320 px no se ve ninguno.

### Palabras
- **Las frases son cortas y fáciles:** 7 palabras en promedio; los índices de legibilidad en español dan «fácil» en todas las pantallas.
- **El problema no es la gramática. Es cantidad, tamaño, gris y palabras de banco sin explicar.**
- De 24 términos, 14 aparecen antes de explicarse. Los que más se repiten: plan, intereses, gastos básicos, mínimos, tasa.
- **«Mínimo»** se explica en 1 sola pantalla (paso 1 de Armá tu plan, y solo si la deuda es tarjeta). Aparece en 11. Un mismo préstamo se llama «cuota del mes», «cuota», «mín.», «Pago mínimo» y «justo los mínimos»: 5 nombres en 4 pantallas.
- **«Plan»** tiene 4 significados y aparece 3 veces en la bienvenida, antes de que exista un plan.
- **Horas:** 4 nombres (de tu vida, de tu trabajo, de vuelta a casa, tiempo), escritos de 10 formas. «Casa» también quiere decir «todas las deudas en cero».
- **El ahorro de emergencia** tiene 4 nombres y la tester lo ve nombrado unas 20 veces sin que nada le diga para qué sirve.
- **Elegir camino:** 4 nombres para 2 caminos (bola de nieve, avalancha, la más pequeña, la más cara). «Más cara» quiere decir «tasa más alta», y eso solo se aclara un toque más adentro.
- **«Día de pago»** significa dos cosas: cuándo te pagan (recorrido) y cuándo vence una deuda (hoja de la deuda).

### Lo que le pasó a la tester, explicado
- **Idioma.** Con el teléfono en inglés, la app sale en inglés.
  - «Español» está al final de la bienvenida, en gris de 15 px. No se ve sin bajar a 320, a 375 ni a la altura de Safari (664 px). En la app instalada se ve cortado.
  - Después de «Begin» no hay forma de cambiar a español: el engranaje está escondido y la única salida es volver atrás hasta la bienvenida.
- **Recorrido.**
  - «Saltar» y «Siguiente» sí son grandes (16 px, 50 px de alto) y tienen buen contraste. Pero quedan hasta 550 px lejos de lo que iluminan.
  - La capa oscura **no bloquea los toques**: debajo quedan 5–8 botones activos.
  - **Tocar una pestaña (Hoy o cualquier otra) cierra el recorrido sin aviso**, lo marca como visto y no vuelve nunca, ni recargando. Solo se vuelve a ver con «¿Cómo funciona esta pantalla?», un enlace de 23 px de alto.
  - Esto calza exacto con «tocó Hoy y volvió a la misma pantalla».
- **No saber que la pantalla sigue.** No hay ninguna señal de que sigue abajo. A la altura de la app instalada, el borde corta «Tus próximos pasos» por la mitad, justo como ella lo contó.
- **Su caso.**
  - La pregunta 3 habla de «salario neto» y «cargas sociales». Ninguna pantalla del primer uso nombra la renta ni la pensión, y la pregunta no acepta «no sé».
  - En Costa Rica, cerca de 39 % de los mayores de 65 no tiene pensión y 37 % de quienes trabajan son informales (dato del resumen del buscador; la fuente original estaba bloqueada).
  - Cuando la deuda es informal, la app le dice «hablá con el banco».

## 2. Lo que dice la evidencia (filtrada por el escéptico)

**Sólido:**
- La letra pequeña y gris les cuesta a los mayores. Lo dicen NN/g con 123 personas de 65+, la sesión con la tester y vos con vista 20/20.
- Mostrar menos ayuda a quien maneja poco los números. En México y Perú (Banco Mundial 2017, unas 1.700 personas), con una hoja corta, elegir el préstamo más barato pasó de 42 % a 65 %, y ayudó más a quien sabía menos. Otro estudio en 11 idiomas: un texto 70 % más corto se entendió igual.
- Un número sin referencia («115 h») es difícil de juzgar. Una marca de «bueno o malo» al lado ayuda a quien maneja poco los números.
- Preguntas que obligan a hacer cuentas de cabeza aumentan el abandono, sobre todo con menos escolaridad.

**Con cuidado:**
- **«Sin recorrido al entrar»**. El estudio (NN/g, 70 personas) es de apps sencillas, y otros dicen que en apps complejas y en mayores el tutorial sí ayuda. Lo que funcionó con la tester fue que alguien le mostrara con datos. La conclusión segura es: un recorrido corto, que no se rompa, pegado a lo que ilumina, y que se pueda volver a ver. No es «quitarlo».
- **Esconder explicaciones**. Esconder lo que casi todos necesitan baja la comprensión: la gente contesta más rápido pero con menos aciertos. Lo que se esconde tiene que ser lo que pocos necesitan.

**No te lo creás:**
- «Máximo 110 palabras por pantalla». Sale de 25 personas muy letradas en computadora, en 2005. **Ningún informe tiene un número de palabras defendible.**
- «48 de 90 no sabían desplazar». Casi todas esas personas nunca habían usado un celular.
- «La tabla de pagos alarga Progreso». Con los datos de la bienvenida, lo largo es la lista de logros, no la tabla.
- Las 39 personas simuladas. Son el mismo modelo que yo, no evidencia.
- **Casi toda la literatura es de Estados Unidos y Europa.** Lo más cercano a nosotros: México, Perú y la encuesta de SUGEF-CAF 2023.

## 3. Lo que falta antes de proponer (crítico de completitud)

1. **5–10 minutos con Wilmer** sobre la sesión:
   - qué teléfono y si fue en Safari o con la app instalada;
   - si era de noche;
   - qué ejemplo le cargó;
   - dónde vio «mínimos». En las 3 preguntas no aparece en ninguna versión: tuvo que ser en Deudas o después.
2. **Una línea base con personas reales.** `PLAN-PRUEBAS-BETA.md` no mide recorrido, desplazamiento, idioma, letra ni Progreso.
3. **Palabras ticas.** Cómo le dice la gente de aquí a «mínimo», «cuota», «saldo», «tasa». Nadie lo tiene.

Hay 164 claves de texto (1.813 palabras) que ningún agente llegó a ver en pantalla: consejos del día, respaldo, Armá tu plan cuando no alcanza, ¿Y si…?.

## 4. Qué cambia para la fase 3

La medición cambió el problema. Ya no es «demasiado texto» en general:

1. **Letra y gris.** Afecta toda la app y es lo mejor apoyado. Es diseño: tokens y tamaños, con tu aprobación.
2. **El primer uso.** Idioma visible, preguntas que calcen con quien no tiene salario, un recorrido que no se rompe al tocar, y una señal de que la pantalla sigue.
3. **Un nombre por cosa.** Un solo nombre para el pago al mes, el mínimo o cuota, las horas, el ahorro y los dos caminos. Explicado la primera vez que aparece, no después.
4. **Una cosa grande por pantalla** en Hoy, Progreso y elegir camino. Lo demás, a un toque, pero sin esconder lo que casi todos necesitan.

Un recorte parejo de palabras por sí solo no arregla lo que le pasó a la tester. Casi todo lo que la trabó es orden, tamaño y nombres.

## Archivos

| Archivo | Qué es |
|---|---|
| `m1-inventario-*` | palabras, letra y gris por pantalla |
| `m2-repeticiones-*` | cuántas veces y con cuántos nombres sale cada concepto |
| `m3-primer-uso-*` | el recorrido de la tester, paso a paso |
| `m4-lectura-*` | legibilidad, frases y términos |
| `r1` a `r4` | investigación: mayores, apps, primer uso, revelación progresiva |
| `r5-esceptico-informe.md` | qué no creer |
| `r6-completitud-informe.md` | qué falta, uso continuado, estados raros |

Cada informe de medición tiene su verificación al lado; cuando no coinciden, manda la verificación. Scripts y capturas quedaron en el contenedor, no en el repo.

## Cómo llegué aquí

- **Pesé más** los números verificados que los del primer medidor. Donde hubo diferencias (Progreso «más denso», «mínimo» explicado en 7 pantallas, palabras detrás del recorrido), usé la cifra del verificador.
- **Pesé más** lo que calza con el relato de la tester que lo que solo sale de la literatura.
- **Mi sesgo:** yo escribí buena parte de estos textos. Eso me empuja a pensar que el problema es más de diseño que de redacción. La medición lo apoya, pero tenelo en cuenta.
- **Dudas:**
  - Todo se midió en Chromium con otra letra que la del iPhone.
  - Las alturas de Safari y de la app instalada son aproximadas.
  - No sabemos qué teléfono usó ella.
