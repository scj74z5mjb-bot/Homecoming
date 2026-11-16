---
name: garantia-matematica-obligatoria
description: Regla de Wil 6 nov: «probamos la matemática» es obligatorio; ninguna cifra visible sube sin prueba que pueda fallar
metadata:
  type: feedback
  modified: 2026-11-06T06:09:07.165Z
---
Wil 6 nov 06:07:54Z (cmsg_0133ZathTTJuAGqCPyYETvPGUHXo3cA4Knr651fuJjaqKu): «la garantía no la tomes subjetiva o solo marketing, es algo que we have to abide».

- Ninguna cifra que la app muestra sube a beta-prueba sin una prueba en verde que pueda fallar: mathcheck + referencia independiente + Revisión xhigh.
- Ninguna diferencia conocida (como K038, ₡1 con céntimos) se libera sin el sí de Wil.
- Si hay cifras visibles sin prueba, hacer la lista y cubrirlas.

**Why:** la promesa del producto es que la gente puede confiar en los números.
**How to apply:** antes de cada subida, citar qué prueba cubre cada cifra nueva o cambiada. Un margen de redondeo se mide antes de decirlo (lección del 6 nov, ₡614). Ver [[app-v795-estado]] e [[intereses-p111-p113]].
- Registrada en DECISIONES.md §0 (claude/tablero d4cae768; copiada a proto/v7106 cc915911). K063 (App + Revisión): inventario de cada cifra visible con su prueba y la evidencia de que falla; frena la puerta de la beta.
- K063 hecho 6 nov: /mnt/project-files/app/k063-inventario.md (79 cifras, 137 mutantes); huecos 1–7 cubiertos por pruebas/k063test.py (proto/v7107 fcb33e34, 16 mutantes rojos); modelosindependientes arreglado (6062b8b0, era la prueba). Queda hueco 10: pruebas que solo comparan con la versión anterior.
- CONGELADA HASTA LA BETA V8 (14 nov 16:20Z, P142): ninguna fórmula ni cambio de cálculo nuevo sin el sí explícito de Wil como excepción; arreglos de errores sí. En curso, fuera del congelamiento: montos enteros, saldo que baja dos veces, «Por día», % de Tu plata, horas 40/173, USD como ₡.
