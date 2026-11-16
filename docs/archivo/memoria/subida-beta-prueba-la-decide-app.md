---
name: subida-beta-prueba-la-decide-app
description: Wil (17 oct) delegó en App la decisión de subir a beta-prueba: se sube solo si todas las pruebas pasan, sin tarjeta
metadata:
  type: feedback
  modified: 2026-11-04T06:05:00Z
---

Wil, hilo de App, 17 oct 03:33:52Z: «Creo que deberíamos dejar de estar preguntando si la subimos o no… subámosla si crees que ya estás, si crees en serio 100% que está pasando todas las corridas y todas las pruebas. Si no, ni no se sube ya… Entonces toma la decisión.»

**Why:** las tarjetas de subida gastan tiempo, créditos y tokens; prefiere que no se suba nada sin consolidar a que se le pregunte.

**How to apply:** para `beta-prueba`, App decide sin tarjeta. Condiciones: suite completa leída valor por valor (salir con 0 no alcanza), revisiones de la matemática sin bloqueo, y `app/` de la unión igual a lo probado. Si algo no pasa, no se sube y no se pregunta: se arregla primero. Esto NO cubre `beta` (el enlace de Wil, ver [[version-web-para-wil]]) ni reglas de cálculo nuevas ni cambios de lo aprobado, que siguen con tarjeta. Primera vez: v7.62, unión 8d6919e, aviso A069.

**Condiciones que se suman (30 oct 04:02Z, coordinador, tras la falla A116 de la v7.81):**
- Salvaguarda 5 (VIEJA, la cambió Wil el 4 nov, ver abajo): antes de cada push a beta-prueba, buscar en la lista la prueba de Wil de la versión ANTERIOR, o su «seguí», y citar el mensaje o la fila. Si no está, no se sube: o se espera, o el «probá esto» nuevo cubre también la anterior y se pregunta. La v7.81 (a5db3b64) se subió sin la prueba de la v7.80.2.
- Dos revisiones antes de subir: Fable con effort high, y una del modelo grande aparte de quien construyó. Anotar de cada una la hora UTC, el tool_use id, el modelo y el esfuerzo. Lo que se arregla después de la revisión vuelve a revisarse o se dice que no se revisó.

**4 nov 06:04:09Z, Wil (cmsg_0133ZathTTJuAGqCPyYETvPGDZ24PEA1Y6yYm3tnxPzHM8):** «no esperés mi seguí, lleguemos hasta que ya tengamos la versión final final super finalísima y le pasamos la revisión gigante adversarial… y de ahí yo doy mi listo para que podamos promover esto a prod». Salvaguarda 5 ya NO aplica: cada versión con pruebas y dos revisiones en verde se sube a beta-prueba sin esperar. Después de la versión final va la ronda adversarial grande y el «listo» de Wil para producción. Sigue igual: matemática nueva y cambios a lo aprobado con pregunta; `main` y `beta` no se tocan; cada versión lleva su lista «probá esto».
