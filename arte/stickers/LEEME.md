# Stickers de logro (Astra)

Aquí van los PNG que genera Astra con `arte/prompts/stickers-astra.md`.

- Nombres: `stk-01.png` … `stk-26.png` (dos dígitos). El número dice a qué logro va (tabla en el spec, sección 6i).
- 1024×1024, fondo transparente, nada tocando los bordes.
- Pueden llegar por lotes; no hace falta tener los 26.

Para meterlos en la app, desde la raíz del repo:

```
pip install Pillow
python herramientas/integrar_stickers.py --revisar   # solo revisa
python herramientas/integrar_stickers.py             # revisa e integra en app/index.html
```

Si un archivo falla la revisión, el script dice cuál y por qué, y no integra ninguno.
Después de integrar: subir el caché en `app/sw.js`, correr las pruebas y anotar la versión en el spec.
