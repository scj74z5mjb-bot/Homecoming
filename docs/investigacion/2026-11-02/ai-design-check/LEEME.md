# Revisión ai-design-check (2 nov 2026)

Pedido de Wilmer (2 nov, 20:36Z): correr la skill `ai-design-check` en la app y ver qué cambios proponer para que se vea menos AI.

- Skill: enmerasoftware/ai-design-check v0.10.1 (MIT), commit 2ea648cb. Solo se corrió `check --json` (solo lee) sobre una copia de app/ de beta-prueba v7.91 (117f21db).
- `check-index.json`: salida del revisor automático (20 hallazgos). `medidas.json`: huecos, radios y rótulos medidos a 440 px.
- `herramientas/`: capturas (`shots.py`, `shots2.py` con las maquetas en CSS), recortes (`crops.py`), medida de «Por / día» (`pordia.py`), captura de la página (`pagshot.py`). Se corren con la ruta de una carpeta que tenga `app/`.
- `pagina/`: la página de propuestas con antes y después.
- Revisión independiente hecha; sus 10 hallazgos arreglados (maqueta de radios solo con cajitas; propuesta 6 marcada como choque con 6l F4/F1; qué comandos de la skill leen o escriben; 53 + 4 + 38 reglas; tourTap; alcances de 1, 2 y 3).
- Nada se construye sin el sí de Wilmer. Choques con lo aprobado: 1 (spec 6m.7 y v6.15), 5 (6m.2), 6 (6l F4/F1).

## Tanda 2 (2 nov, respuestas de Wilmer 21:47Z)
- `pagina2/`: rótulos medidos (a 14 px como las cajitas; la primera página decía 15 y estaba mal), montos centrados (19 montos sacados del código; 23/10 px → 16/16), ritmo (solo 2 huecos de 22 → 18; lo de la pila era un error de medida), números con contexto (A = mismo número del tarrito, B = meses de trabajo, C = línea de 6 meses).
- `herramientas/montos.py` y `huecos.py` miden por tinta (`tinta.py`); `rotulos.py` mide los rótulos; `shots3.py` hace las maquetas (CSS ROT, CEN, RIT y la inyección CTX).
- `montos-mk2.json` = medida con el CSS CEN de shots3.py. `huecos-base.json` sin maqueta.
- Revisión independiente hecha; sus 7 hallazgos arreglados.

## Decisiones de Wilmer (3 nov, 01:47:36Z)
- «Hola» en negrita: se queda. Títulos a peso normal: no.
- Rótulos de tarjeta en minúscula, incluido «Tu próximo pago»: sí (14 px/650, como las cajitas; reabre spec 6m.7).
- Montos centrados: sí (CSS CEN de shots3.py).
- Horas con propósito: sí. Leído como la opción A, «56 h menos desde que empezaste» (el mismo número del tarrito, hoursFloor). Es texto nuevo: va al spec en ES y EN.
- Ritmo: 2 huecos de 22→18 («dale» del 2 nov).
- Cajas dentro de tarjetas: preguntó cómo se vería. Maquetas con dos salidas (raya o fondo sin borde). Recomendación: dejarlas, porque es un cambio de esquema y deshace 6r.4 j (pedido de Wilmer del 20 oct). Espera que Wilmer lo confirme.
