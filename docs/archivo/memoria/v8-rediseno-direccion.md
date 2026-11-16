---
name: v8-rediseno-direccion
description: Rediseño v8 (P127, desde 11 nov 2026): decisiones de Wil con sus palabras, direcciones «Corredor» y «Vidrio» y reglas del trabajo
metadata:
  type: project
  modified: 2026-11-12T02:22:59.201Z
---

- Hilo «Rediseñar Homecoming para la v8» (cmsg_0133ZathTTJuAGqCPyYETvPGMzE4gvJSxRoYCGKDKA8nUd; fila P127). Wil 11 nov 22:20Z: la app «se ve muy AI-esque», «le falta dirección».
- DECISIONES DE WIL: (11 nov 22:58Z, tarjeta) la beta sale con la 7.114 y la v8 va después. (22:58Z) todo el trabajo de la v8 en ese hilo: un agente de Opus construye, Fable supervisa. (22:59Z) mezcla de referencias, no copia. (23:26Z) filosofía de Apple: orden primero, «no tiene que ser glass». (23:30Z) CRITERIO: «es orden lo que siento que le falta a homecoming y demasiada competencia interna». (12 nov 00:43Z) «Wow. Corredor y vidrio definitivamente… exploremos esas dos a profundidad. Enamorado.» «Puerta» descartada; el sticker del perro «está sumamente atravesado» (quitado de Hoy). (00:54Z) quiere UNA opción sin crema como extra; las dos direcciones mantienen su línea con crema; el fondo es bajar la competencia y «equilibrarlo correctamente». (12 nov 03:54:05Z) ELIGIÓ «Vidrio completo» contra la recomendación de Fable (Corredor): verlo con crema y sin; le gusta el difuminado; tarjetas a la altura de Corredor; de noche sin división en la barra de arriba; fondo dinámico que se mueve lento = prototipo aparte, no para la beta (pide nativa). Riesgos de Vidrio explicados en hilo cmsg_0133ZathTTJuAGqCPyYETvPGFKwNZ87nuG5gZ89NmWaELF: texto sobre texto, contraste que cambia con el fondo animado, hojas oscuras de día, Safari y rendimiento sin probar. (03:58:13Z) Wil: la app debe decidir sola si el teléfono aguanta la animación, no quitarla a todos. Respuesta: la PWA no puede leer modelo ni procesador; medir cuadros por segundo al arrancar + modo de bajo consumo + «reducir movimiento» (en nativa sí hay modelo y estado térmico). SOLO PARA LA APP NATIVA (Wil 03:59:35Z: «es para cuando estemos nativos»).
- Reglas de Wil (11 nov 22:23Z): la rama de la 7.114 es la fuente de verdad; no usar la 7.113 para restaurar; **nada de commits, push ni reset sin pedírselo**. Código de la v8: solo en rama propia, nunca en la de App ni `beta-prueba`, y después de publicar la 7.114. Recomendado a Wil: construir en un hilo nuevo con pase escrito.
- Direcciones: «Corredor» (franja índigo, un dato gigante de 68 px por pestaña, hoja crema que sube, bloques planos sin borde, vidrio solo en la barra de pestañas) y «Vidrio» (mismo marcado; resplandor de pantalla completa, bloques de vidrio, hojas oscuras).
- Estado y medidas de las maquetas: [[v8-ronda2-maquetas]]. Referencias: [[v8-referencias-figma]].
- Nada está en git. Ninguna frase ni cifra cambia en las maquetas; lo que pida texto o contenido nuevo espera el sí de Wil.

**Why:** un hilo nuevo repetiría la auditoría o volvería a proponer lo descartado.
**How to apply:** nada de la v8 se construye sin maqueta aprobada por Wil. Ver [[revision-ai-design-check]], [[cajitas-revision-5nov]].
