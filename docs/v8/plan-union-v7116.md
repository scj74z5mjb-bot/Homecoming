# Plan de la unión: la v7.116 entra a la rama de la v8

18 nov 2026. Lo escribe el constructor de la v8 (rama `claude/project-thread-lni42k`), con lo que pide Revisión en `revision/2026-11-18-kimi-tanda2/INFORME.md` §5 y §7 y con los choques de Kimi (`externo/kimi`, `revision-kimi/paso-v7116-v8.md`, commit 044b9b4f).
La v7.116 vive en `proto/v7116` (ad93abd5 a las 04:09Z del 18 nov). App manda el hash de partida antes de unir; este plan no une nada.

## Antes de unir

1. App manda el hash. Se comprueba con `git merge-tree` qué archivos chocan. Los esperados son `app/index.html`, `app/sw.js`, `docs/HOMECOMING-v7-SPEC.md` y `pruebas/`.
2. La v8 no toca el código base de `app/index.html`: las capas viven en `v8/js` y `v8/css`, y `herramientas/armar_v8.py` las mete. Entonces se une la base de la v7.116 y después se arma otra vez la capa (`armar_v8.py`, `--comprobar`).
3. La caché sube una vez después de unir.

## Lo que hay que revisar a mano en las capas

| Capa | Qué hace hoy | Qué cambia con la v7.116 | Qué hacer |
|---|---|---|---|
| `24-tasa-en-blanco.js`, `31-poliza-cuota.js`, `56-tasa-real.js` | envuelven `debtSave` | 6ca conserva la tasa guardada al editar; 6bu.11 trae `ins_bad` con «installment» | leer la `debtSave` nueva; que el orden de las envolturas no reemplace una tasa vieja al abrir y guardar (choque 9 de Kimi); quitar el inglés de `ins_bad` de la capa 31 si la base ya lo trae (choque 8) |
| `52-tu-plata.js`, `57-tasa-una-vez.js` | envuelven `startTour` y `endTour` | 6bx.5 cambia `endTour` (avisos en fila, nada sobre una hoja) | leer las funciones nuevas y volver a correr `rec39/probar.cjs`, `rec39/auditar.cjs`, `tasaunavez.cjs` y `tourtest.py` |
| `58-recorrido-pasos.js` | reemplaza `tourBack` | 6bx.5 | lo mismo |
| `25-dos-copias.js` | llama a `load()` cuando otra pestaña guarda | 6cc: `load()` aparta datos dañados (`.danado`, `.danado2`) y frena el respaldo | definir qué manda: una copia sana no puede pisar el dato dañado ni prender el respaldo antes de tiempo (choque 12); correr `doscopias.cjs` y las pruebas de 6cc |
| `19-cuotas-pagado.js` | usa `paidOn()` si existe; si no, su copia | la v7.116 trae `paidOn()` (6bt) | quitar la copia y usar la de la base; un solo formato en las cuatro listas y «Tus cuotas» (choque 6); correr `cuotaspagado.cjs` |
| `67-ajustes-vista.js` | Ajustes «Tus números a la vista» | 6bx.4: Ajustes ya no abre como hoja | nada en la capa; nota en 6v8.40 punto 7 (ya escrita) |

## Las pruebas

- **Comparar contra la v7.116, no contra la v7.114.** `sinperdidas.cjs`, `atras.cjs` y `recorrido.cjs` usan `V7=` la v7.114 (`git worktree add /tmp/w114 b7c29897`). Después de unir, `V7=` la v7.116. Si no, los arreglos de la v7.116 salen como pérdidas.
- Las pruebas de 6bu.19 escriben días que la lista nativa de la v8 (6v8.23) no deja escribir: hay que pasarlas por la lista.
- 6bv (la meta de lo de más con `more0`) y 6bu.8 (la fila de cada deuda con `dueMin`) miran frases y filas que el camino de Deudas (fila 31, 6v8.31) quitó. Hay que decidir dónde se comprueban: la parada resaltada, el paso 5 y «¿Y si…?» (choques 4 y 5). Lo decide Diseño o Wil; no se adivina.
- La captura de 6bx.3 (la marca de la bienvenida sin botón) mira la bienvenida vieja. Con la escena de la v8 se comprueba la semántica (sin `role=button`, sin foco), no los píxeles (choque 11).
- `atras.cjs` se corre después de unir (choque 3).

## Lo que entra y lo que no

- **116-Q57 entra en la v8** (Wil, 18 nov 04:43:15Z). Spec 6v8.42 punto 2: antes de construir, el caso medido de App, cuál cuenta manda, prueba de otro agente y revisión de la matemática.
- **El «₡1 más» de 116-Q57 entra con la unión**, sin trabajo de la v8: está en la base de la v7.116 (`endsNow`, 3580e412; spec 6bu.9, edeccd52). Ninguna capa de `v8/js` nombra `endsNow`, `clears`, `monthEnd`, `simulate`, `wBudget`, `bAmt` ni `wMore5` (grep del 18 nov). El camino (capa 18) copia las filas de `#splitCard` que pinta la base. Después de unir se corren `pruebas/v7116/k104_k105_todo.py` (n2 y u57) y `bu_todo.py` t16 contra la rama unida. Trabajo nuevo de verdad: solo el desacuerdo de fondo entre «Terminás» y `clears` (6v8.42 punto 2).
- **116-Q54 va después de la beta** (Wil, 18 nov 04:43:15Z), salvo que resulte sumamente raro y casi no cueste. Spec 6v8.42 punto 1.

## Lo que no se sabe todavía

- Cuánto tarda la unión: depende del hash de App y de cuántas pruebas viejas de la v7.116 miran pantallas que la v8 cambió. Se mide al tener el hash.
- Si el arreglo de 116-Q57 cambia `simulate` o solo cómo se pinta la fila.
