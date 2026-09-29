# ¿Dónde vive el presupuesto? Síntesis (2026-09-29)

Pedido de Wilmer: un prototipo gráfico de dónde meter el presupuesto en la app, con opciones, pros y contras.

- Página con las maquetas, de día y de noche, y un teléfono que se puede tocar: https://claude.ai/artifact/HnxC8zC8eRqSoAMxddMeC8 (privada; se comparte desde el menú de la página).
- Informes:
  - `presupuesto-donde-1-otras-apps.md`: cómo lo resuelven 20 apps.
  - `presupuesto-donde-2-evidencia.md`: evidencia de uso y de finanzas.
  - `presupuesto-donde-3-mapa-de-la-app.md`: la app y el borrador pantalla por pantalla, con medidas y tokens.

Nada de esto cambia la app ni el spec. Espera la decisión de Wilmer (regla 1).

## Las cinco opciones

| | Idea | Veredicto |
|---|---|---|
| **A** | Tarjeta «Tu mes» arriba de Tu plata. Junta «Lo que te queda» y «Cuando te pagan». Abre una hoja alta con el mes, y abajo quincena, 6 meses y pareja. | **Recomendada** para la beta, después de probarla con 5 personas. |
| **B** | Tu plata en tres partes: Este mes · Ahorro · Del año. | Segunda opción, si con A no encuentran el presupuesto. |
| **C** | Quinta pestaña «Tu mes». | No. A 320 px cada pestaña baja a 57,6 px; «Presupuesto» (79 px) no cabe. |
| **D** | Tu plata pasa a ser «Tu mes»; el ahorro, los gastos del año y el aguinaldo pasan a filas. | Más adelante, si la beta muestra que lo usan seguido. |
| **E** | Adentro de Hoy, con un asistente «Armá tu mes». | No como casa del presupuesto. Sí: «Hasta que te paguen» puede abrir la hoja de A. |

## Por qué A

- **Una sola cuenta.** Hoy la cifra de «te queda» (₡41,292 en el ejemplo) sale en Hoy, en Tu plata y en el borrador. El borrador la calcula aparte, así que si alguien lo edita, las dos cifras se separan. A usa una sola función para las cuatro pantallas.
- **Tu plata no crece:** baja de 6 tarjetas a 5.
- **Dos niveles**, pestaña y hoja, como el resto de la app.
- **El mercado va para ese lado.** Ninguna app sencilla le da al presupuesto una pestaña aparte cuando ya tiene deudas y plata.
- **La primera vez ya viene lleno**, con lo que la app sabe.
- **Costo de A:** son 2 toques y no aparece en la barra. Lo escondido se usa menos (NN/g 2016: 57 % contra 86 %). Por eso la prueba con 5 personas va antes de construir.

## Encontrado de paso

- **La quincena confunde a quien cobra al mes.** Si le pagan el 24, el borrador pone «Del 1 al 15: Queda −₡677,104» en rojo. La cuenta está bien, pero no ayuda. Propuesta: mostrar quincenas solo a quien cobra por quincena.
- **Integrar el borrador pide más trabajo:**
  - que entre al respaldo cifrado (fusión de tres vías, `okShared`);
  - textos en inglés;
  - cambiar el `confirm()` del navegador por una hoja propia.
- **Los colores de la barra** en las maquetas son `--ring-1` a `--ring-4`, los del anillo de «Debés en total», que aún esperan aprobación. Allá cada color es una deuda; en la barra sería un grupo.

## Decisiones para Wilmer

1. ¿A ahora, con D como posible evolución?
2. El nombre: «Tu mes» (recomendado), «Tu presupuesto» o «Tu plan del mes». «Tu plan» solo, no: ya es el plan de las deudas.
3. ¿Se juntan «Lo que te queda» y «Cuando te pagan» en una tarjeta?
4. Los colores de la barra.
5. La primera vez:
   - ¿Lo básico sigue como un número y partirlo es opcional?
   - ¿El armado sale desde Tu plata o como paso 6 de Armá tu plan?
6. ¿La quincena se muestra solo a quien cobra por quincena?
7. Qué es PRO. Propuesta: el mes gratis, porque toca la matemática (regla de 6e9); PRO la pareja y los 6 meses.
8. ¿Hacemos la prueba con 5 personas antes de construir?
