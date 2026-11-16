# Auditoría del 14 nov 2026 (regla 6 y choques entre ramas) · guiones
Todo se corre desde el repo, con las ramas bajadas. Solo leen: no unen, no hacen commit, no suben nada.
- De dónde salen los archivos: `git show origin/claude/tablero:docs/PENDIENTES.md > PENDIENTES.md`; `avisos.md` = `git show origin/<rama>:docs/avisos.md` de claude/dreamy-faraday-wt46rh, claude/investigacion-finerd y claude/tablero, uno detrás del otro.
- `extrae.py PENDIENTES.md hechos3.json avisos.md`: las filas «hecho» con sus commits (existen o no), avisos y mensajes. Igual al del 1 nov.
- `hechos3.json`: las 155 filas «hecho» de `claude/tablero` @ a295ee69.
- `ramas_frase.py hechos3.json`: commits de una frase con «beta-prueba» que no están ahí, y pares «rama @ hash» que no cuadran.
- `choques.sh rama1 rama2 [rama3]`: unión de prueba de cada par (`git merge-tree`); qué archivos chocan y los bloques de `app/index.html`, sin la línea WEBP.
- `corre.py <árbol> <salida.jsonl> pruebas…`: corre pruebas en paralelo (PAR=3, TOPE=900 s; V7_APP = la app v7.114 para las v8 que comparan).
- `sonda_cuotas.py app.html…`: un adelanto (cuota de diciembre anotada el 28 nov) visto el 1 dic; lee «Tus cuotas» y «Pagos de este mes».
- `sonda_deudas.py app.html…`: un adelanto puesto a mano en `S.payments` (deuda «Tarjeta» del ejemplo de siempre, 28 nov, mes de diciembre; no pasa por la hoja de pago, así que el saldo no baja) visto el 1 dic en la pestaña Deudas; lista lo que dice «pagado el».
- `nuevas.py hechos2.json hechos3.json`: las filas «hecho» nuevas desde el 1 nov (111) y las viejas con texto cambiado (13).
- `barrido.py PENDIENTES.md rama…`: la marca INCOMPLETO / PARADO en las 5 primeras líneas de cada .md, en todas las carpetas de esas ramas; cuenta por rama y distintos.
- `modelo.sh rama…`: commits con el nombre de un modelo en `Co-Authored-By`, por fecha de autor desde el 31 oct 20:46Z (K033).
- `sonda_cuotas_real.py app.html…`: el adelanto anotado por la hoja de pago de la app (28 nov, mes de diciembre) y leído el 1 dic; es un estado que una persona puede tener.
- Carpeta del project: `find /mnt/project-files/{app,diseno,revision,tablero,narrativa,v8-construir,fable-cierre,investigacion}/ -maxdepth 4 -name '*.md' -newermt 2026-11-01` y la misma marca en las 5 primeras líneas.
- Las sondas y `corre.py` usan Chromium en `/opt/pw-browsers/chromium-1243/chrome-linux64/chrome` (el del contenedor) y piden rutas absolutas a la app.
- `compara_perdidas.py base.json otra.json…`: compara corridas de `pruebas/v8/sinperdidas.cjs` (el v8 solo contra la unión, o la unión con `V7=` la v7.114 y con `V7=` la v7.116); lista las rutas con pérdida que cambian.
