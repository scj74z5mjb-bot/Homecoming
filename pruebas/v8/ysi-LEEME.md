# v8/ysi.cjs — «¿Y si…?», «Deslizar y ver» (spec 6v8.1 fila 33)

Prueba independiente (regla 12): la escribió quien no construye, desde la fila 33 y sin leer `v8/js/50-y-si.js` ni `v8/css/50-y-si.css`.

```
cd pruebas
NODE_PATH=$(npm root -g) node v8/ysi.cjs              # entera, unos 15–25 min
NODE_PATH=$(npm root -g) RAPIDO=1 node v8/ysi.cjs     # corta, unos 2 min
SOLO=D|L|P|A                                          # una parte (D lleva el deslizador)
MUTANTE=1..26                                         # sabotajes en tiempo de ejecución: cada uno tiene que hacerla fallar
```

- **Referencia sin la capa:** por defecto, la misma `app/index.html` sin los bloques `/* v8 · v8/js/50-y-si.js */` y `/* v8 · v8/css/50-y-si.css */` (se copia a una carpeta temporal). `SIN=ruta` usa otra.
- **v7.114:** `V7=ruta` (por defecto `/tmp/w114/app/index.html` si existe; `git worktree add /tmp/w114 b7c29897`). Solo compara las cajitas en ES.
- **MAQUETA=carpeta:** inyecta `reac.css`/`reac.js` de Diseño en lugar de la capa armada. Sirve solo para probar la prueba.
- El tope y el salto esperados se calculan en la prueba desde `S.salary` y `S.debts.filter(liveName)` con la regla del punto (5) (versión d8d123a8: sin salario, en «extra» el tope es lo que se debe).
- No comprueba nada en iPhone ni Safari, ni con lector de pantalla real ni con un teclado real encima del campo. El foco se mira por píxeles en Chromium.
