---
name: v8-paginas-en-curso
description: v8, 13 nov 2026 03:50Z: estado de las páginas por familia para el voto de Wil (votadas: dibujos, bienvenida menos la casa, Armá tu plan, hojas sobre hojas, confirmación, aviso, hojas oscuras de día; Ajustes agrupado con grupos que se abren y «Preferencias»; hojas con campos y atajo «Anotar» votados)
metadata:
  type: project
---

Hilo «Rediseñar Homecoming para la v8». Todo en `/mnt/project-files/diseno/v8-piloto/`. Cada página: `<familia>/pagina/` con el html, su json (todo el texto), `imagenes/` y `TARJETA.md`. Se arma con `r10/pagina3.py` y `t1/paneles.py` del scratchpad.

- VOTADO 13 nov 01:41:50Z: dibujos, «Sin dibujo en ninguna hoja» (11 hojas; sale también el recibo del gasto del año y la calculadora; spec 6bq.5b punto 5 cambia primero).
- VOTADO 13 nov 01:42Z: bienvenida (https://claude.ai/artifact/PRUmbsB8KrWrcjh8i3dju6). La casa de la primera pantalla: «Cambiar algo» (falta que Wil diga qué; se le preguntó; NO construir esa pantalla). «Sin el reloj de arena». El resto (nombre, 4 preguntas, «Tus horas»): «Sí, así».
- AJUSTES VOTADO 13 nov 01:57–01:59Z (PASE fila 22): agrupado, sin la llave (Wil 01:45:08Z), grupos que se abren y se cierran, al entrar «Solo «Tus números» abierto»; nombres «Tus números», «Preferencias» (NO «La app»: Wil preguntó qué usar en vez y eligió «Preferencias»), «Tus datos», «Ayuda»; EN «Your numbers», «Preferences», «Help». Frase `set_demo_hint_own`: «…Descargar respaldo, en Ajustes» (EN «in Settings»). Páginas: agrupado https://claude.ai/artifact/QP6SupuxdPz2uNysqWtQii, grupos que se abren https://claude.ai/artifact/8LnD23HpotGv14BuEB5ihA (`tanda2/ajustes/pagina-plegable/`). MAQUETA PROBADA 03:30Z (54 de 54, 17 de 17, 49 de 49; `MEDIDAS-ajustes.md` «Grupos que se abren») y pasada al hilo que construye 03:48Z.
- VOTADO 13 nov 01:42:33Z: Armá tu plan (https://claude.ai/artifact/YZKJqnJ7QLVtFwM7cCMyo9), «Sí, así».
- VOTADO 13 nov 01:46Z, hojas sobre hojas (https://claude.ai/artifact/TJEdx2YJEWoCyfEATAWccK): «Sin hoja sobre hoja, con dos «Atrás»» (gasto del año, «¿Querés ahorrar?» y grupo del PRO pasan a pantalla; `PANT` 17 → 20), «Confirmación crema, encima (como hoy)», «Aviso con filo claro».
- VOTADO 13 nov 01:52:26Z, tarjeta «Dejarlas oscuras, como aprobé»: Wil preguntó si hoja oscura sobre pantalla clara «no debería pasar»; se quedan oscuras de día y de noche. Caja clara DENTRO de hoja oscura = defecto, falta barrer las hojas.
- HOJAS CON CAMPOS VOTADO 13 nov 03:29:09Z «Sí, así» (https://claude.ai/artifact/3HzDsFDaQbikmbLUvbJVeP; PASE fila 23): las dos hojas sin dibujo y la regla de seis líneas para las demás hojas con campos. 342 casos, 162 diferencias todas el dibujo.
- «ANOTAR» (W8) VOTADO 13 nov 03:29:46Z «Atajo ya, repetidos después» (PASE fila 24; maqueta `tanda2/anotar/`; página https://claude.ai/artifact/V5FqAwLa2eoQyHi3xwdHXp). Wil 03:28:27Z: «Me gusta un solo anotar… nos ayuda a colapsar un montón de Anotar que se ha tirado por toda la aplicación». Aprobado: acceso «Anotar», hoja «¿Qué querés anotar?» (EN «Log», «What do you want to log?»), línea chica; NO quita botones. LE DEBO, dibujado y con voto: qué botones repetidos se quitan, nombres más claros para las filas, y las frases `wi_extra_how` y `plan_split_left`. Cambia D10 (3 y 17 oct).

Todo lo votado está en `PASE-V8.md` filas 14 a 24 y pasado al hilo que construye. Regla de espacio: [[todo-con-su-espacio]].

**Why:** páginas a medio entregar con decisiones de diseño que no están en otro lado.
**How to apply:** cada página pasa por `revisor-entrega` antes de ir a Wil; máx. 4 preguntas por tanda, en tarjeta, con los mismos nombres que las imágenes; fechas de decisiones de Wil se comprueban en el spec antes de escribirlas (en la bienvenida puse «octubre» y era 10 nov). Ver [[v8-arte-y-orden]], [[v8-piezas-sueltas]], [[v8-construccion-y-familias]].
