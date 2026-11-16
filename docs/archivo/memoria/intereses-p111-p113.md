---
name: intereses-p111-p113
description: Intereses del año (P111) y ahorro del plan frente al mínimo (P113): reglas aprobadas 6 nov, gratis, en la beta; falta muestra y sí
metadata:
  type: project
  modified: 2026-11-06T05:55:09.436Z
---
- Wil 6 nov: las dos partes son gratis y entran en la beta (05:49:49Z «las dos entran de una»). Aprobó las reglas a las 05:52:06Z (cmsg_0133ZathTTJuAGqCPyYETvPGLf7A6Q1a7WUwJjqfGCFvpY): «ya cuando tengamos la muestra lista me avisas para verlas, aprobar y construir».
- Reglas en spec 6bf (rama proto/v7106, e0a9cc1b): P111 = año calendario, solo `interest` de pagos anotados (sin pólizas), deudas quitadas cuentan, céntimos y un redondeo; filas con fitRound. P113 = plan como «¿Cuál me conviene?» (simulate con rollover) contra cada deuda sola con su dueMin de hoy, sin pasar lo libre; ahorro = resta de los dos números mostrados; sin número si el plan no termina o una deuda no termina con el mínimo.
- Lugar, diseño y textos (ES/EN) esperan la muestra: /mnt/project-files/app/intereses-muestra/ (números de la cuenta aparte pruebas/v7106intereses_ref.py en numeros.json). Propuesta: fila en Progreso tras «Historial de pagos» que abre una hoja con las dos partes.
- No programar hasta el sí de Wil a la muestra. Después: Revisión Opus xhigh y la referencia al colón.
- Ver [[app-v795-estado]].
- 6 nov 08:25Z coordinación: NO subir P111/P113 visibles hasta el sí de Wil a la muestra (contradice la nota de 06:04; manda lo conservador). En proto/v7107 la fila sale solo con window.HC_INTERESES===true (dd663259); hoja de ahorro y tip37 sí suben. Con su sí: quitar esa condición.
- Muestra con el código real a 440×956: /mnt/project-files/app/intereses-muestra/v7107/ (LEEME, fotos, guion muestra107.py).
- Error que se escapó a dos revisiones y a v7106test: un comentario /* */ dentro de un template literal salía como texto en la hoja (1ea590db). Lección: las pruebas de números no leen el texto; pedir control de «/*», «${», undefined y NaN en el texto visible (v7107igual).
- 6 nov 16:42Z (coordinación): Wil aprobó los 9 textos de Diseño para la hoja de intereses (ES y EN corregido), reemplazan C3/C5/C8 de v7.108; y «Y en Progreso» (P117). Con Diseño proponer dónde queda «Deshacer el último pago». Todo después de cerrar v7.109; nada sube sin fotos y sí de Wil. Textos: pedirlos al hilo de Diseño (cmsg_0133ZathTTJuAGqCPyYETvPGCc5LfRYcF6Djkwt5SjPmTJ).
- Textos de Diseño: /mnt/project-files/diseno/intereses-progreso-6nov/LEEME.md (título «Tus intereses», «Terminás» como línea gris bajo cada fila, texto si ahorro ₡0). Progreso = Y: sin tarrito fijo, intereses arriba, Historial como fila. Diseño los mete al spec primero. Bandera HC_INTERESES sigue (sin sí definitivo).
- 6 nov 16:43:26Z: Wil dio SÍ DEFINITIVO a P111/P113 con los textos de Diseño; la nota final se esconde cuando alguna deuda no termina con el mínimo. Quitar la bandera solo cuando pasen prueba de otro agente, Revisión y Fable (después de cerrar v7.109).
- Spec de Diseño para App: rama claude/investigacion-finerd @ 36e89ee4, docs/investigacion/2026-11-06/intereses-progreso/SPEC-PARA-APP.md (6bf.6 hoja, 6cb Progreso Y). «Deshacer el último pago» propuesto al final de Historial (Wil decide). Ojo: recorrido 6az apunta a #jarHero y #stkCard: revisarlo con Y.
- 6 nov 17:36Z: Wil eligió Y2 en Progreso (tarjeta cmsg_0133ZathTTJuAGqCPyYETvPGTn3rahTRJzqZe8epgYY2SK): solo «91 h» en grande, Ahorro de emergencia en dos filas, «Siguiente paso» solo «faltan ₡X». Spec SPEC-PARA-APP.md 6cb.1/6cb.2 @ 0f00f1ee (claude/investigacion-finerd). Después de v7.109; fotos y sí antes de subir.
