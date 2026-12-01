# K274 · Espacio del project: manifiesto antes de borrar (1 dic, 10:5x a. m. CR)

Pedido: Wil, 1 dic 16:15:13Z («es tu responsabilidad mantener el espacio de este proyecto bien administrado»), con las reglas de la directora (16:15:27Z).

## Medida antes (solo listados, sin leer contenidos)
- 43,750 archivos, 9.17 GB en /mnt/project-files.
- Lo pesado: diseno/v8-piloto 27,914 archivos y 6.23 GB (tanda1 13,318 / 2.65 GB; tanda5 4,681 / 1.28; tanda2 3,616 / 0.69; semana-16nov 2,316 / 0.66; tanda3 1,740 / 0.47; tanda4 1,018 / 0.22). revision 10,423 / 0.36. app 2,682 / 0.36. uploads 199 / 0.32. narrativa 40 / 0.22. constructor 540 / 0.09.

## Qué se borra (lista completa en `2026-12-01-espacio-manifiesto.tsv`: ruta, bytes, razón, copia)
- **a** (copia exacta en git, comprobada con `git hash-object` contra la rama): 1,933 archivos. Casi todos tienen la copia en `claude/tablero:docs/archivo/project-files/` (archivo del 16 nov).
- **b** (duplicado exacto de otro archivo que se queda): 3,966 archivos, 0.145 GB. La columna «copia» dice cuál se queda.
- **c**: nada. Los scripts del piloto (armar.js, bordes.py) no están en git.
- Total: 5,899 archivos, 0.183 GB.
- Corrección antes de borrar (11:0x a. m. CR): la primera lista tenía 7,061. En 1,162 casos el archivo que se queda de un duplicado (b) estaba también en la lista por (a). Así el duplicado no tenía copia que se quede en el project. Esos 1,162 se quitan de la lista y se quedan.

## Qué no se tocó
tablero/, constructor/, revision/, uploads/, barrido/, modelos/, legal/; todo lo que lleva «wil», «handoff», «pase-v8» o .pdf; todo archivo citado en un .md de git (fuera de docs/archivo y docs/respaldo-auto) o en la memoria del project, y lo que está en una carpeta citada (salvo un duplicado cuya copia queda en esa misma carpeta). Antes de borrar cada archivo se comprueba otra vez que existe con el mismo tamaño y que su copia sigue igual.

## Lo que pesa y no cumple ninguna de las tres
Va a la directora en lista corta. Sobre todo las capturas de diseno/v8-piloto (unos 6 GB): no tienen copia en git y no salen de un script de git.
