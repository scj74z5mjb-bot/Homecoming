# Revisor de entrega · quinta pasada · la página del artefacto («finerd y Homecoming»)

Entregable: https://claude.ai/artifact/Kw4cUxcE3Uzg1FNuaQTcmX (versión 1), generada por `pagina/build.py` desde `para-wilmer.md` y `A5-camino-por-correo.md`. Leído en `b0feefd`; durante la revisión entró `7d205a0` (`pagina/`).

**Veredicto: se puede entregar diciendo X.** Bloquea: 0. Arreglar: 5. Notas: 6.
X = «la página no está comprobada en el visor de claude.ai ni en un iPhone» (hoy solo está en el LEEME de pagina/, no en el aviso de la página) y arreglar las frases de abajo.

**Arreglar**
1. **«La 2 decide» confunde.** En la página hay tres «2»: camino 2, prueba 2 de dos minutos (versión de iOS) y «la 2» de A-pagos-solos §6. Aparece en «Lo que te pido» ítem 2 y en el pie del esquema. A-pagos-solos §6 dice que si falla la 2 se decide «buzón (rompe 6j)…», y eso ya no vale por A5. Hoy la 2 solo decide si «Pegar» (opción a) sirve en iPhone. Lo que decide el camino 2 es la prueba del correo (A5 §6.1). Además, la página no trae el contenido de las pruebas 1 y 4 de §6; Wilmer tendría que abrir el repo. Cambiá a: «Opción a: la prueba «Abrir app» decide solo si «Pegar» funciona en iPhone; la del correo decide el camino 2». Sacá la repetición de la versión de iOS (sale tres veces).
2. **Contradicción heredada.** La actualización de la página dice «lo seguro con una sola configuración es el aviso del banco por correo». Esa frase viene de para-wilmer l.5. A5 §3 y §4 dicen que el fruto seguro es el 1, y la tarjeta 2 dice «Medio-alto». Cambiá «lo seguro» por «lo que más rinde».
3. **Cautelas que se perdieron y cambian el sentido.**
   - A5 sesgos: «aunque el SMS pueda ser más común entre la gente a la que va la app». La página lo borró, y esa frase va contra la recomendación del correo sobre el SMS.
   - A5 §7 «Lo que no se sabe» no es sección. Lo central (qué entrega el disparador «Correo») solo está en el último párrafo. Ni la tarjeta 2 ni el flujo lo dicen.
   - A5 Fuentes 3: las 41 muestras de BAC son «de compras, no de pagos de deuda». La tarjeta 2 solo dice «un correo por cada compra».
   - para-wilmer l.10: «(y quizá también cada acción)» y «desde iOS 17». La página dice «pueden correr sin preguntar si se activa», más seguro que la fuente.
4. **Visor e iPhone: no comprobado.** La página no lleva `<meta viewport>` y el contrato prohíbe `<head>`. Con Chromium `is_mobile=True` y sin meta, el ancho sale 980 (`scrollWidth`=980; lo reproduje). Con meta, como imita `pagina/prueba_visor.py`, sale 390. Esa prueba es una imitación del visor (registro 7b, 2 oct). Lo del agente a viewport 390 de escritorio no ve este caso. Si el visor mete el viewport o usa iframe, no pasa nada; no lo puedo saber desde acá.
5. **Repo.** Cuando empecé: árbol limpio, HEAD b0feefd. Mientras revisaba, entró 7d205a0 (07:03, `finerd/pagina/` más una línea en ESTADO §4); `app/`, `servidor/`, `pruebas/` y el spec no cambian entre los dos commits. `pagina/LEEME.md` dice «revisado con revisor-entrega (`../escepticos/revisor-entrega-5.md`)». Ese archivo no existe (solo hay 1 a 4). Corregilo o creá el archivo. Proceso: la página ya está publicada v1 antes de esta revisión (patrón del 2 oct, ESTADO 7b). Si Wilmer no abrió el enlace, no se rompió nada.

**Notas**
- Punto 2 de tu lista: sí confunde (ver 1).
- `fonts.gstatic.com` en `preconnect` queda fuera del contrato al pie de la letra. Las fuentes vienen de ahí igual. No comprobé qué hace el visor con eso.
- `#visor img.land{max-width:none}` rompe «img max-width:100%» a propósito, para scroll dentro del visor. Probado: la página no se ensancha.
- La única coincidencia de «claude» es la rama `claude/investigacion-finerd`. Fable, opus, sonnet y haiku: 0.
- «LEEME.md dice… 65 archivos»: el número no está en el LEEME (conté 65 `.md` en b0feefd, ahora 66). «Cuatro pasadas» ya son cinco con esta.
- No se puede saber qué skills usó el agente (regla 11). El hand-off a Wilmer tiene que nombrarlos. Tampoco se define [NV].

**Esquema (punto 6).** Quedó bien. Decodifiqué la imagen: 900×1175, la línea que nombraba al asistente ya no está y debajo del último texto no queda nada. El pie reemplaza lo que decía esa línea («es un esquema, no una captura de una app»). Sugerencia: agregá «(opción a, sin servidor)», porque la imagen dice «Sin servidor. El dato nunca sale del teléfono» justo bajo la actualización que dice que el servidor sí se puede usar.

**Lo que sí está bien**
- Probé en Chromium a 390/360/320, claro y oscuro: `scrollWidth`==`clientWidth` y cero errores. El detector sí falla: con un div de 500 px dio 980.
- El visor abre y cierra 19 de 19; mirado a 390 sin cortes. Contrastes ≥4,64:1.
- Contrato CSS: tokens definidos y redefinidos en los dos bloques oscuros, cero colores literales fuera de ellos, `<title>` en la línea 1, sin alert/mailto/iframe.
- Las 19 imágenes coinciden con su archivo del repo (el esquema es el recortado), con pies que calzan con los informes. Cero «7 oct», cero tuteo, cero datos privados (los nombres en BAC y BCR son de muestra de las tiendas).
- Números, recomendaciones y las 8 preguntas coinciden con para-wilmer y A5 §4. «Lo que te pido» ítems 6 y 7 vienen de ESTADO y LEEME, no de los dos archivos.

**No pude revisar:** iPhone real, visor real de claude.ai, qué hace el visor con Google Fonts, ni que el texto de `build.py` sea igual al de la página (miré solo la página).

**Cómo llegué aquí**
- Supuse que «fiel» significa fiel a para-wilmer y A5, y los comparé línea por línea.
- Pesé más lo que cambia una decisión de Wilmer (cautelas, «la 2») que el estilo.
- Dudo del punto 4: solo reproduje el ancho 980; no sé qué hace el visor.
- Sesgo: leí con ojo de desconfiar y puede que me pase con las notas.
- No cambié archivos.

*Nota del autor (después de la pasada): los 5 «arreglar» y las notas del esquema, de «cinco pasadas», del número de archivos y de [NV] se aplicaron en `pagina/build.py`, `para-wilmer.md` y `LEEME.md`, y la página se republicó a la misma dirección (versión 2). Sobre el punto 4: el visor de artefactos pone él mismo la etiqueta de viewport (con `viewport-fit=cover`) en el esqueleto que envuelve la página; por eso la página no la lleva. Sigue sin comprobarse en un iPhone real.*
