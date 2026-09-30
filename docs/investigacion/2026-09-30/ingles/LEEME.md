# La app en inglés: prueba con 40 agentes (v7.49)

Se probaron 10 áreas. Cada una pasó por cuatro agentes:

1. un tester;
2. un adversario, que trató de refutar cada hallazgo;
3. un crítico, que buscó lo que el tester no miró;
4. un sintetizador, que volvió a correr los hallazgos medios y altos.

Cada archivo `NN-área.md` es la síntesis de un área. Los scripts y las capturas quedaron en el contenedor, no en el repo.

**Resultado:** 100 hallazgos, sin contar los descartados.

- Por severidad: 1 alto, 27 medios y 72 bajos.
- 87 cambian texto, diseño o comportamiento, así que los aprueba Wilmer (regla 1). 13 no cambian nada visible.
- Muchos no son del inglés: pasan igual en español. Cada síntesis lo dice.

Verifiqué yo, en el código, dos de los medios:

- **03-deudas-plan-T1.** `justPaid` se pone en `true` al pagar y nunca vuelve a `false`. Después de pagar, «Next up» y «Extra money came in» desaparecen de Hoy hasta recargar, en los dos idiomas.
- **10-diseno-320-noche-T1.** `openSheet` no reinicia el scroll. Una hoja abre donde quedó la anterior, con el título escondido.

## Por tema, de lo más importante a lo menos

### 1. Montos escritos «a la inglesa» (se juntan con la revisión de campos)

- **06-T1 (alta):** «900K» o «1.2M» en el salario de Ajustes se guardan como ₡900 o ₡1.2, y regalan 5 logros para siempre.
- **01-T1:** «25k» y «25 mil» en la bienvenida se leen como ₡25.
- **01-C1:** «$2,000» se guarda en colones, y la app dice que el salario está mal.
- **06-C3:** «I paid» con un cero de más cierra la deuda y anota ₡5,580,000 de intereses.
- **06-C1:** 1730 horas al mes se aceptan sin aviso.
- **06-C2:** «1st and 15th» como día de pago queda en 31.
- **06-T3:** una tasa escrita con palabras se guarda como 0 %.

Todos salen de `num()` y de la falta de validación. Espera `campos/PLAN.md`.

### 2. Moneda en dólares u otra

Decisión de fondo: ¿la beta ofrece $, € o £, o solo ₡?

- **05-C1 / 09-T4:** ¿Y si…? abre con 300000 y 450000 aunque la moneda sea $. Dice «The other $293,999 is yours» y da un falso «never finishes».
- **02-C1:** pagar $499.70 de $500 deja una deuda fantasma de $0.30. Sale como «$0», no da el logro y el mes siguiente no aparece para pagarla.
- **07-C1, 08-C2:** «I don't know» usa el tope de la otra moneda. Con € o £ dice «máximo legal de Costa Rica».
- **08-C1, 05-C5, 03-T5:** los textos dicen «colón» y ponen ejemplos con ₡.
- **09-T1, T2, T3, T5, T6, C2, C3:** diferencias de $1 entre pantallas. También «Short by $0», «$-0» y «about $0 a day».

### 3. Todo pagado o sin deudas: no hay estado final

Hace falta un estado «libre de deudas» en el spec.

- **02-C2:** Hoy dice «Nothing else to do» y a la vez «Build your plan».
- **03-C1:** «Review my plan» termina en un paso 5 con solo «Back».
- **03-C2, 03-C3, 05-C2, 08-C4:** siguen apareciendo el orden de ataque, «That money goes to —» y «Across 0 debts».
- **05-C3:** con el 100 % pagado, el tarrito queda en 955 de 1,038 horas y la celebración nunca llega.
- **09-C1:** dice «100% of the way» cuando todavía se debe, y «0%» después de pagar.

### 4. Se pueden arreglar sin cambiar nada visible

- **03-T1:** `justPaid` vuelve a `false` después del primer render.
- **10-T1:** `scrollTop=0` al abrir una hoja.
- **01-C2, 10-T2, 10-C2:** el recorrido tapa lo que ilumina a 320×568 y en horizontal. Arreglo: desplazar la pantalla hasta que lo iluminado se vea.
- **01-T4:** tocar el tema borra el error de la bienvenida.
- **05-T3:** los stickers de código tienen la etiqueta cortada por la forma.
- **06-T6:** el día de cobro abre el teclado decimal.
- **07-T3:** con el servidor caído, la app dice «Offline». Esto tiene texto, así que es dudoso ponerlo aquí.

### 5. Logros y consejos que dicen algo falso

- **05-T1:** los logros pendientes están en pasado («You recorded your first payment»).
- **05-C4:** «Early bird» se gana con un pago atrasado.
- **04-C1:** Tu plata felicita por un pago que no se hizo.
- **05-T8:** si un pago gana dos logros, solo se anuncia uno.
- **05-T9:** «semanas» cuenta bloques de 7 días desde el 1 de enero.

### 6. Textos en inglés

Unos 40 hallazgos bajos: calcos del español, «basic expenses» contra «essentials», «Marchamo» contra «car tax», plurales, «Your plan built», «20 December», y «me» contra «we».

Las propuestas exactas están en `08-textos-ingles.md` y en las otras síntesis. Conviene revisarlas con una persona que tenga el inglés como lengua materna antes de aprobarlas.

## Cómo llegué aquí

- **El orden por tema es mío.** Puse primero lo que cambia plata o regala logros. Después, lo que dice algo falso. Al final, el idioma.
- **Lo que tomé de los agentes sin verificar.** Los sintetizadores dicen haber vuelto a correr los hallazgos marcados con `rechecked`. Yo solo verifiqué dos en el código.
- **Sesgo del modelo.** Los 40 agentes y yo somos el mismo modelo. El juicio de «inglés natural» es de un modelo entrenado sobre todo con inglés estadounidense. Una persona anglohablante de otra región, o una tica bilingüe, puede opinar distinto.
