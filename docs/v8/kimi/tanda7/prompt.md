# Tanda 7 de Kimi · dos arreglos de pruebas (sin texto nuevo ni matemática)

Base: la rama `claude/project-thread-lni42k` de Homecoming, commit 806fc426 o el que esté después. Trabajá en `kimi/tanda7` de jubilant-fishstick, con un commit por arreglo y su informe en `kimi-h7/`. Valen las reglas de la tanda 6 (`docs/v8/kimi/tanda6-prompt.md`): cada prueba tiene que poder fallar (mutante), «X de Y» antes y después, y no se toca nada fuera de «Tuyos».

**Tuyos:** `pruebas/v8/legal.cjs` y `pruebas/onbtest.py`. Nada más. No tocás `app/`, `v8/js/`, el spec ni `CLAUDE.md`.

## 1. `v8/legal.cjs`: la regla 1 mira también `privacy.html`

Hoy la regla 1 («las páginas no están en CORE de sw.js», cerca del renglón 179) busca solo `terminos\.html|privacidad\.html`. Desde 6v8.51 existe `app/privacy.html` (la política en inglés), y no se revisa.

- Que la regla 1 también falle si `privacy.html` está en `CORE`.
- Sumá un mutante, junto al 10 que ya existe: `privacy.html` metida en `CORE`. Tiene que fallar.
- Con la app de hoy tiene que pasar.

## 2. `onbtest.py`: el día de pago con la lista nativa

Desde 6v8.23 el día de pago de la bienvenida es una lista nativa, y `onbtest.py` falla en `select_option('#onbDay')` (renglones 32 y 62). Leé spec 6v8.23 y `v8/rueda.cjs`, que ya maneja esa lista, y hacé que `onbtest.py` elija el día como la persona.

- Lo que mide la prueba no cambia: solo cambia cómo elige el día.
- Mutante: una copia de la app donde el día elegido no se guarda. Tiene que fallar.
- Dá «X de Y» de `onbtest.py` antes y después.

## Lo que no va en esta tanda

- El pie «Versión del {date}» de las páginas legales (`lg_ver`, `LEGAL_FECHA = '[fecha]'` en `v8/js/51-legal.js`). Hace falta que Wil decida la fecha, y el archivo es del constructor.
