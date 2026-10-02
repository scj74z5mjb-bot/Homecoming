## Lo que no revisé

- No corrí la suite entera de `CLAUDE.md`. Corrí lo que pide este encargo (`v751test`, las F, `mathcheck`, `cuotastest`) y `achtest`, que es la prueba vieja que tocó la unión. Las demás las corrió el integrador sobre `3ddf8d4` o `e1bc9ed`.
- No probé en un iPhone ni miré capturas.
- El recorrido que salta al bajar (lo que Wilmer pidió hoy con los dos videos) sigue sin código: el spec 6l G está en la rama, pero nadie lo construyó todavía. No es parte de la unión, pero es lo siguiente que Wilmer va a mirar.

## Skills

- **`code-review`**, en nivel bajo, sobre los commits a mano de la unión (`7b5485b..3ddf8d4`). Devolvió «(none)», sin defectos de ejecución. Aplica a medias: no ve la resolución de los conflictos dentro del merge, no corre la app y no cruza con el spec. Esa parte la cubrí con la fusión de tres vías recalculada, las pruebas y las mutaciones. Su única nota (que `date_dm` quedara sin uso) no se sostiene: `r_lead` la sigue usando.
- **No aplicaban:** `artifact-design`, `dataviz` y los de documentos. El encargo pide un Markdown de trabajo en el scratchpad, sin página ni gráficos.

## Cómo llegué aquí

- **Qué supuse:**
  - que «pisado» se mide contra el texto del spec 6l, no contra lo que pidió la tarea; por eso B1 bloquea aunque la tarea pidiera esa fecha;
  - que una prueba F escrita para la pantalla de v7.51 se puede adaptar en cómo llega a la pantalla (selector, hoja, texto del aviso), si no se toca lo que mide.
- **Qué pesé más:**
  - recalcular la unión yo mismo (fusión de tres vías del archivo, por función, por pedazo y por clave del diccionario), en vez de confiar en `resolve.py` y en los mensajes de commit;
  - que cada prueba adaptada siga fallando con el defecto (8 mutaciones);
  - correr F2 también sobre el prototipo y sobre v7.51, para separar lo que trajo la unión de lo que ya venía.
- **Dónde tengo dudas:**
  - B1 es una decisión de producto disfrazada de defecto de unión. Si el orquestador o Wilmer prefieren el año siempre, deja de bloquear, pero primero tiene que cambiar 6l F4 (regla 1).
  - El salto de M1 lo atribuyo a la prueba, por el registro de llamadas y porque falla igual sin la unión. No lo miré en un iPhone, donde no hay Playwright: ahí no debería pasar.
  - Las mutaciones son ocho, no todas las posibles. Los otros 30 arreglos los cubro con la prueba que pasa y con su código presente, no con una mutación.
- **Sesgos posibles:**
  - soy el mismo modelo que escribió los dos carriles, v7.51 y la unión, y puedo leer las intenciones con la misma lente;
  - tiendo a creerle a una prueba que pasa. Por eso las mutaciones y la comparación con los dos padres.
