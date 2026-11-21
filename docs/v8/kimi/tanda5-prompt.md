Hola, Kimi. Esta es la tanda 5 de la app de finanzas personales de Costa Rica. Es corta y **no toca la app**: medís y escribís pruebas. Todo está en este repo, `scj74z5mjb-bot/jubilant-fishstick`.

**Tu rama nueva es `kimi/tanda5`, y sale de `kimi/tanda4` en `9f3f628`.** Revisión está revisando la tanda 4. Si Revisión te pide un arreglo de la tanda 4, ese arreglo va primero, en `kimi/tanda4`, y después seguís aquí.

**Te queda poco uso.** Por eso la tanda va en piezas cerradas, de la más importante a la menos. Terminá una pieza, hacé su commit y su push, y recién entonces empezá la siguiente. Si se corta a la mitad, lo que ya subiste sirve igual. La pieza que quede a medias lleva «INCOMPLETO» en la primera línea de su informe y dice qué falta.

Son tres partes:

- **Parte A · La garantía en la v8 (K063).** Toda cifra que la app enseña tiene una prueba en verde que falla si la cifra se rompe. Es una condición para abrir la beta.
- **Parte B · Dos pruebas con fallas abiertas de tu tanda 4.** Separar las fallas viejas de las que trajo la unión. Solo medir.
- **Parte C · Las sondas viejas de `pruebas/rev761/` (K078).** Que vuelvan a correr y a medir.

## Reglas de toda la tanda

1. **No cambiés nada de la app ni del spec.** No tocás `app/`, `v8/`, `docs/`, `CLAUDE.md`, `netlify/` ni `servidor/`. Tampoco cambiás las pruebas que ya existen. Todo lo tuyo va en carpetas nuevas: `pruebas/k063v8/` (las pruebas) y `kimi-g/` (los informes). Si una prueba vieja necesita un cambio, lo dejás como `kimi-g/parches/<nombre>.diff`, sin aplicar, y lo explicás. La única excepción son las sondas de la Parte C.
2. **Los mutantes van en una copia.** Para romper una cifra, copiás `app/index.html` a `app/mutante-<algo>.html`, cambiás la copia y le corrés la prueba. La copia se borra al terminar, aunque la prueba falle (`finally`). La copia va dentro de `app/` para que encuentre el arte y el `sw.js`. Nunca cambiás `app/index.html`.
3. **La matemática no se toca.** Si hallás una cifra mala, no la arreglás: la anotás con el caso, lo que dice el spec (línea) y lo que muestra la app.
4. **Cada prueba nueva tiene que poder fallar.** Mostrás el control (la app sin cambio, en verde) y al menos un mutante que la pone en rojo. «X de Y» en cada corrida, con las Y nombradas. «Todas pasan» no sirve.
5. **Un commit por pieza**, con mensaje en español que diga qué y por qué. Push a `kimi/tanda5` y a ninguna otra rama; nunca `--force`.
6. **Una prueba de navegador a la vez.** Solo Chromium, salvo que puedas instalar WebKit.
7. **Nada de servicios de afuera** (CircleCI, GitHub Actions u otros), igual que en la tanda 4. No agregués `.circleci/` ni `.github/`.
8. Ningún archivo lleva el nombre de un modelo de IA. Todo en español. Sin datos personales.
9. **No adivinés lo que es de otro.** Si no sabés qué cifra es la correcta, lo anotás; no lo decidís.

# Parte A · La garantía en la v8 (K063)

**Qué es.** El dueño, 6 nov: «nuestra garantía para el usuario es que no importa que, probamos la matemática y ellos van a poder confiar en nosotros», y «la garantía no la tomes subjetiva o solo marketing, es algo que we have to abide». La regla que salió de ahí: **toda cifra visible tiene una prueba en verde que puede fallar.** La beta no abre hasta tener el inventario con su prueba.

**Lo que ya hay.** `fuentes-filas/k063-inventario-v7.md` es el inventario de App sobre la v7.107: 79 cifras, cada una con sus mutantes y si la prueba MUERE o VIVE. Leé primero su «Cómo leer la tabla» y usá el mismo método y las mismas palabras. Las pruebas `pruebas/k063test.py` y `pruebas/k063/hueco10.py` cubrieron los huecos de entonces. La v8 cambió mucho desde la v7.107: pantallas nuevas («El camino a casa» en Deudas, las barritas con porcentaje de Tu plata, «Tus horas» en dos páginas, «unos {m} meses de trabajo» en Hoy, «¿Y si…?» con deslizador, «Lo básico» sin grupos con su número), y salió el PRO como algo aparte.

**Qué medís.** La app de tu rama (`kimi/tanda4` en `9f3f628`), con datos de ejemplo y con al menos un estado tuyo (deudas en colones y en dólares, una compra a cuotas, una deuda pagada). Para cada cifra que se ve:

- dónde está (pantalla u hoja, y el texto o la clave del diccionario que la rodea);
- de qué función sale;
- qué prueba que ya existe la cubre: corré esa prueba con la cifra rota en una copia (regla 2) y anotá MUERE o VIVE, con el control;
- si ninguna prueba la mata, escribís una en `pruebas/k063v8/`, con su control y su mutante. Compará la cifra con una cuenta tuya hecha desde el spec, no copiando la función de la app. Si una cifra es la misma en dos pantallas (por ejemplo, el total de Hoy y el de Deudas), la prueba pide que sean iguales.

**Las piezas, en este orden** (una pieza = un commit y un push):

- **A1 · Hoy**, con sus hojas.
- **A2 · Deudas**, con «El camino a casa», la hoja de cada deuda y «Tus cuotas».
- **A3 · Tu plata**, con «Tu mes», las barritas y «Lo básico».
- **A4 · Progreso**, con el ahorro, «Tus logros» y el historial.
- **A5 · Armá tu plan**, pasos 2 a 5, y «Cambiar mi pago».
- **A6 · ¿Y si…?** y «Me cayó plata extra».

Cada pieza deja `kimi-g/k063/A<n>.md` con una tabla: cifra, dónde, función, prueba, MUERE o VIVE, prueba nueva si hizo falta. Al final de cada pieza: cuántas cifras, cuántas cubiertas antes, cuántas cubriste vos y cuántas quedan sin cubrir, con la razón. Al terminar todas, `kimi-g/k063/INFORME.md` junta los números.

# Parte B · Dos pruebas con fallas abiertas de la tanda 4

Empezá la Parte B solo si la Parte A quedó entera.

Tu informe de la tanda 4 deja dos pruebas con muchas fallas: `pruebas/v765/t65-wi.py` (899 de 1111) y `pruebas/v8/sinperdidas.cjs` (32 de 45 y 511 de 626). Para la unión con la rama de la v8 hace falta saber cuáles fallas ya estaban y cuáles trajo la tanda 4.

- **B1 · `t65-wi.py`.** Corrélo con tu `kimi/tanda4` y con la v8 de antes de tu unión: `a999865`, el primer padre de tu commit de unión `d5cb658` (sacalo con `git worktree`). Para cada caso que falla: ¿falla en los dos, o solo en la tanda 4? Agrupá por causa, con un caso de ejemplo por grupo.
- **B2 · `sinperdidas.cjs`.** Lo mismo. Ojo: esa prueba compara contra la v7.114 (`V7=`), y el `CLAUDE.md` explica qué perdona por regla. Esta prueba no la cambiás (regla 2 de la tanda 4: es del constructor).

`kimi-g/fallas/INFORME.md`: por prueba, «X de Y» en las dos versiones, los grupos y cuáles son nuevos de la tanda 4. No arreglás nada.

# Parte C · Las sondas viejas de `pruebas/rev761/` (K078)

Empezá la Parte C solo si la Parte B quedó entera.

Las sondas `nombres.py` y `quitadas_azar.py` de `pruebas/rev761/ronda2/` a `ronda5/` (ocho archivos) se caen con «este mes»: esperan textos de antes y no tienen `assert`. Vigilan que la app nombre bien las deudas que reciben lo de más (8e.3 H3) con deudas quitadas.

- Que lean los textos de hoy. Buscá cada texto en el diccionario de la app (`I18N`), no lo escribás a mano.
- Que fallen de verdad: `assert` o salida con código 1, y «X de Y».
- Sin bajar la vara: lo que medían antes lo siguen midiendo. Si algo ya no se puede medir, decí por qué.
- Un mutante por archivo, que la ponga en rojo. Por ejemplo, que «Lo de más va a…» nombre una sola deuda cuando son varias.
- Estos ocho archivos son los únicos de la tanda que cambiás aunque ya existan. Un commit por ronda.

`kimi-g/k078/INFORME.md`: por archivo, qué cambiaste, «X de Y» antes y después, y el mutante.

# Cómo subís

Al terminar cada pieza: commit, push a `kimi/tanda5` y una línea en `kimi-g/INFORME.md` con la pieza, el commit y «X de Y». Si se te acaba el uso, lo último que subiste es la entrega.
