# v7.72 · la bienvenida viva en la app (spec 6n)

Qué hay aquí:
- `bienvenida.css`, `bienvenida.js`: lo que se pone en `app/index.html` (CSS de la calle; `bzEscena` con las capas y las funciones `bz*` de la Q).
- `portar.py`: pone esos dos bloques y las ediciones chicas en `renderOnb`, `render`, `renderWiz` y «Borrar todo». Ediciones exactas: si un anclaje no aparece las veces que espera, sale con error y no escribe nada. Si ya está puesta, sale con error.
- `sacar_de_la_q.py`: arma `bienvenida.css` y `bienvenida.js` desde `codigo-q-con-cielo-qc10.txt` (sale igual byte por byte; comprobado el 20 oct).
- `codigo-q-con-cielo-qc10.txt`: el código de la bienvenida de la Q con cielo `da45823b` (la de Diseño en 9e6e57a), sacado con `extraer_codigo.py` de Diseño. Ojo: el que está en la rama de Diseño con el mismo nombre es el de qc8 (carro de 720, 12 + 1 cuadros), no este.

## Volver a poner la bienvenida encima de otra versión (la unión de App)
```
python3 -I herramientas/v772/portar.py app/index.html
cp <esta rama>/app/stk/barrio-* app/stk/        # 49 archivos (sin el labio desde el 20 oct); pruebas/v772/arte-md5.txt dice el md5 de cada uno
cd pruebas && python3 v772test.py               # y onbtest, primerusotest, v740test
```
Si `portar.py` sale con error, es que App cambió una de esas líneas: hay que mirar cuál y cambiar el anclaje, no forzar.

## Rearmar todo desde Diseño (solo si Diseño cambia la Q)
```
SP=<carpeta> REPO=<copia de claude/investigacion-finerd> bash $REPO/docs/investigacion/2026-10-13/Q/guiones/preparar_base.sh
python3 -I <carpeta>/pub/armar_pub.py                           # Q publicable 593c911a
cp -r <carpeta>/maq-Q-pub <qc> && ARRIBA=techo python3 -I $REPO/docs/investigacion/2026-10-17/bienvenida-app/cielo_q.py <qc>/index.html
cp $REPO/docs/investigacion/2026-10-17/bienvenida-app/stk/* <qc>/stk/      # md5 de <qc>/index.html: da45823b (pide scipy)
python3 -I $REPO/docs/investigacion/2026-10-17/bienvenida-app/extraer_codigo.py <qc>/index.html   # escribe codigo-q-con-cielo.txt al lado del script
python3 -I herramientas/v772/sacar_de_la_q.py <ese codigo-q-con-cielo.txt> herramientas/v772
```
Nada de esto imprime la línea `const WEBP=`.
