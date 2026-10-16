# Stickers de logro

Aquí van los PNG de los 26 stickers. Los 01 a 08 los generó Astra con `arte/prompts/stickers-astra.md`; los 09 a 26, el chat de Diseño con el modelo de imagen de Weave (15 oct 2026, visto bueno de Wilmer; spec 6i, «09 a 26»; prompts en `docs/investigacion/2026-10-15/weave/NOTAS.md` de la rama de Diseño).

- Nombres: `stk-01.png` … `stk-26.png` (dos dígitos). El número dice a qué logro va (tabla en el spec, sección 6i).
- Cuadrados, de al menos 1024×1024 (Astra entregó 1254, Weave 2048), fondo transparente, nada tocando los bordes.
- Pueden llegar por lotes; no hace falta tener los 26.

Para meterlos en la app, desde la raíz del repo:

```
pip install Pillow
python herramientas/integrar_stickers.py --revisar   # solo revisa
python herramientas/integrar_stickers.py             # revisa e integra en app/index.html
```

Si un archivo falla la revisión, el script dice cuál y por qué, y no integra ninguno.
Después de integrar: subir el caché en `app/sw.js` (si la versión ya se publicó), correr las pruebas y anotar la versión en el spec.
