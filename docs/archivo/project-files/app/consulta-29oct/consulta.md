# Consulta de diseño · 29 oct 2026

Pedido de Wil (hilo de App, 00:27:31Z): dónde va la tarjeta del presupuesto en Tu plata, y si el tarrito y los stickers de Progreso sirven.

Dos lecturas por separado:
- **App** (el grande), con el skill `design:design-critique`.
- **Un agente Fable sin contexto**, esfuerzo high, lanzado 00:31Z (tool_use toolu_011JF9xLkQmxZLTjFY2cbBPe; terminó en 78 s). Recibió solo las fotos y una descripción neutra, sin mi opinión. Usó `design:design-critique` y `design-skills:design-critique`. No leyó código.

Fotos: Chromium a 440 × 956, sin comprobar en iPhone. `B-tarjeta-abajo-*.jpg` es la maqueta de ayer recortada y reordenada: no está construida.

## 1. Dónde va la tarjeta del presupuesto
**Los dos: abajo** de «Lo que te queda» y de «Por día / Hasta tu día de pago».

- **Dos «queda» seguidos.** Arriba, lo primero es «₡279,100 te quedan de ₡800,000» y después «Lo que te queda ₡250,000». Una persona sin educación financiera no sabe cuál es «su» plata.
- **Primero el resumen y después el detalle.** Con 4B, todo lo que gastás baja «Lo que te queda». Ese número es la respuesta. El presupuesto es el detalle de «Lo básico», que es la segunda fila de «Tu mes».
- **Igual que las otras pestañas.** Cada pestaña abre con su dibujo y su número grande. Arriba rompe eso solo en Tu plata y solo con el PRO.
- **Prender el PRO.** Abajo, lo de arriba no se mueve y aparece una tarjeta nueva. Arriba, todo lo que conocés baja una pantalla. Eso es lo «abrupto» que sentiste.
- **Lo que se pierde:** el presupuesto ya no es lo primero que se ve. Medí la maqueta a 440: el título, el ₡279,100 y el comienzo de Casa y Comida se ven sin bajar. No medí 390, 360 ni 320, y en esas pantallas hay que bajar más.

Lo que encontró Fable y yo no había visto:
- «Lo básico hasta tu día de pago … te quedan de» repite la palabra de «Lo que te queda». Propone otro título, por ejemplo «En qué se te va lo básico». Es texto nuevo, así que necesita tu sí.
- En «Gustitos · te pasaste» la barra violeta llena parece «completo», no «te pasaste».

## 2. Progreso: el tarrito y los stickers
**El tarrito se queda (los dos estamos de acuerdo).** Es el único lugar donde «horas a casa» se ve como avance. Fable propone mostrar más grande la meta cercana («Faltan 117 h para un mes de trabajo») que el 3 %, porque un 3 % desanima.

**Stickers:** Fable propone achicarlos a «Tu último logro» con un enlace al álbum. Con lo que gana ese lugar, propone una línea de la deuda bajando mes a mes. Su razón: la gente paga una vez al mes, y 26 insignias pierden fuerza con el tiempo. Esto lo dice de memoria y no lo verificó: Hamari y otros 2014, «Does gamification work?».

**Mi opinión, distinta en el cuándo:** no quitaría nada ni agregaría el gráfico antes de la beta.
- Los 26 stickers ya están hechos con Weave, y vos los aprobaste.
- El gráfico es una función nueva. Lleva spec, cuenta, revisión y pruebas, y la beta ya se corrió una vez por el PRO.
- Esto se contesta mejor con datos de gente real que con nuestra opinión. El plan de pruebas con 5 personas (`docs/investigacion/PLAN-PRUEBAS-BETA.md`) puede preguntar si abren el álbum y si el tarrito les dice algo.
- Si a la gente le da igual, después de la beta cambiamos el carrusel por la línea de la deuda.

Errores de texto que se ven hoy en Progreso (arreglo chico, con tu sí):
- «56 h / horas a casa» repite la unidad.
- «Faltan 117 h para Un mes de trabajo» lleva mayúscula a mitad de frase.

## Lo que se sabe y lo que es opinión
- Fable cita de memoria y sin verificar:
  - Kivetz, Urminsky y Zheng 2006: la gente se esfuerza más cerca de la meta.
  - Gal y McShane 2012: cerrar cuentas chicas predice salir de la deuda.
  - Hamari y otros 2014: las insignias pierden fuerza con el tiempo.
- Las tres son revistas académicas con revisión de pares (Journal of Marketing Research y la conferencia HICSS). Sus muestras son de Estados Unidos y Europa, no de Costa Rica. Yo tampoco las abrí.
- Lo demás es opinión de diseño de dos modelos. Ninguno vio la app en un iPhone ni a una persona usándola.
