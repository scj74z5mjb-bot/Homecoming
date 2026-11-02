# Revisión ai-design-check (2 nov 2026)

Pedido de Wilmer (2 nov, 20:36Z): correr la skill `ai-design-check` en la app y ver qué cambios proponer para que se vea menos AI.

- Skill: enmerasoftware/ai-design-check v0.10.1 (MIT), commit 2ea648cb. Solo se corrió `check --json` (solo lee) sobre una copia de app/ de beta-prueba v7.91 (117f21db).
- `check-index.json`: salida del revisor automático (20 hallazgos). `medidas.json`: huecos, radios y rótulos medidos a 440 px.
- `herramientas/`: capturas (`shots.py`, `shots2.py` con las maquetas en CSS), recortes (`crops.py`), medida de «Por / día» (`pordia.py`), captura de la página (`pagshot.py`). Se corren con la ruta de una carpeta que tenga `app/`.
- `pagina/`: la página de propuestas con antes y después.
- Revisión independiente hecha; sus 10 hallazgos arreglados (maqueta de radios solo con cajitas; propuesta 6 marcada como choque con 6l F4/F1; qué comandos de la skill leen o escriben; 53 + 4 + 38 reglas; tourTap; alcances de 1, 2 y 3).
- Nada se construye sin el sí de Wilmer. Choques con lo aprobado: 1 (spec 6m.7 y v6.15), 5 (6m.2), 6 (6l F4/F1).
