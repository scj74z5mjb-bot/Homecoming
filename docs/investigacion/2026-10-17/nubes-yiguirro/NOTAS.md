# Nubes y yigüirro de la calle (17 oct, Weave, 2K, 5 créditos cada corrida)

Pedido: tanda única, 6B (nubes y pájaros), Wilmer 16:46:52Z; corrida autorizada por Wilmer a las 17:34:38Z: «Genéralo todo con cada detalle, no importa los créditos, hay como 4000 créditos para generar, utiliza los que sean necesarios.»
Salidas en `/mnt/project-files/diseno/weave-17oct/` (hojas `*-verde.png`, piezas recortadas en `piezas/`, muestras `calle-*.jpg`). Pruebas de arte: nada entra a la app sin spec y visto bueno de Wilmer.
Referencias subidas a Weave (17:38Z): la calle de día (`docs/investigacion/2026-10-14/casa-weave/casa-lado-final.png`) y de noche (la de la Q; copia en `weave-17oct/calle-noche-base.png`).
Herramientas (código que integra, no dibuja):
- `separar_piezas.py`: quita el verde como `recortar_verde.py` y guarda cada pieza de la hoja aparte (no borra las piezas sueltas, que en una hoja son las poses).
- `armar_calle.py`: pone las piezas sobre la calle. Las nubes van detrás de cables, postes y techos (solo se pintan donde la escena es cielo; las estrellas cuentan como cielo). Los pájaros van encima; el del cable se apoya en la fila que mide el script.

## Corridas
| Hoja | Corrida | Hora (UTC) | Adjuntos |
|---|---|---|---|
| `yiguirro-posado-verde.png` (6 poses) | ee33274a-3f71-4b0f-bcb6-58031c1ea771 | 17:38 | calle día, calle noche |
| `yiguirro-vuelo-verde.png` (6 cuadros) | 1f08099b-9c18-436e-84cb-d4f5b0cb15e2 | 17:38 | calle día, calle noche |
| `nubes-dia-verde.png` (5 nubes) | b6f98dbd-01cc-4456-8411-ae407a4fe527 | 17:38 | calle día |
| `nubes-noche-verde.png` (las mismas 5) | 6f0437bf-4edd-420d-bc96-c30cd8fb76cb | 17:40 | nubes día, calle noche |
| `yiguirro-cable-verde.png` (descartada: cable inclinado y oscuro, no se puede borrar) | 92ac9e28-12d2-4d55-a7a8-5664af65b199 | 17:40 | calle día, posado |
| `yiguirro-cable2-verde.png` (cable A: 6 poses, cable fucsia) | 41e3efa4-3a81-4465-a054-fe74a677c36c | 17:42 | calle día, posado |
| `yiguirro-cable3-verde.png` (cable B: 5 poses; pidió 4 nuevas y repitió poses) | d76c4c4d-5a9f-4752-92c6-99458c9c7115 | 17:44 | calle día, posado |
| `yiguirro-cable-noche-verde.png` (cable A de noche) | 87bcb424-69ca-414b-b9a7-7f9cc0cbb3d4 | 17:46 | cable A, calle noche |

Total: 8 corridas, 40 créditos. Saldo después de la última: 3594 (Wilmer usa Weave también fuera de Homecoming; el saldo bajó más que estas corridas).

## Lo que pasó
- Weave tomó la hoja `posado` como base de las hojas del cable y repitió sus poses aunque el prompt pedía poses nuevas (cable B: «Do not copy the poses»). Para poses de verdad nuevas habría que correr sin esa hoja de adjunto, a riesgo de que el pájaro cambie.
- Cable fucsia: el cable de marcador se borra con un modelo de mezcla (fondo + fucsia) en `separar_cable.py`; el .json de cada pieza guarda la altura y la inclinación del cable para apoyarlo sobre el real (`armar_calle.py` gira el pájaro lo que haga falta, 4–5° en la muestra).
- El fondo de la hoja de noche salió verde oscuro (31,179,55), no #00FF00: los dos recortadores ahora miden el verde de las esquinas.
- De noche los pájaros no vuelan (decisión mía en la muestra; se puede cambiar).
- Muestra animada del vuelo: `animar_vuelo.py` (cuadros 1-2-3-2-1-4-4, 70 ms). Página: `pagina/`.

## Prompts
Los prompts exactos están en `PROMPTS.md`; abajo, el resumen de cada uno.
- posado: hoja de 6 poses del yigüirro (Turdus grayi), anatomía y colores reales (dorso café oliva, pecho arcilla, rayitas finas en la garganta, pico ocre, anillo ocre, patas rosado café), estilo de la calle (tinta #252B3A, rellenos planos, textura como el perro), fondo #00FF00.
- vuelo: 6 cuadros de perfil volando a la derecha (alas arriba, medio, abajo, planeo, despega, aterriza), mismo estilo.
- nubes día: 5 cúmulos (grande, mediana, mediana-pequeña, pequeña, alargada), relleno #F6F1E7, sombra plana #DBE5F1, contorno de tinta.
- nubes noche: misma hoja recoloreada (#4A5578, sombra #2E3656, borde de luna #E9DCC4), sin redibujar.
- cable A y B: el mismo pájaro sobre una raya horizontal fucsia #FF00FF que hace de cable; dedos que la envuelven.
- cable noche: cable A recoloreado como la escena de noche, borde de luna en cabeza y lomo, fucsia y verde intactos.

## Revisión independiente (17 oct, 17:54Z a 18:07Z) y arreglos
Revisor `revisor-entrega` (revisión independiente). Arreglado:
- El GIF saltaba ~35 px en el cuadro 2: se alineaba por la columna más a la derecha, que ahí es la punta del ala. Ahora por la punta del pico (píxel ocre). `chk_vuelo.py` (a 700 px sobre fondo liso): salto máximo 9,8 px con el arreglo; 218,4 px con la versión vieja (falla, como debe). El GIF de 110 px se revisó a ojo: el chequeo no encuentra el pico a ese tamaño.
- De noche la nube se comía el contorno del poste: el corte de cielo de noche es más estricto (15), lo que no es cielo crece 2 px y el borde se suaviza 0,8 px. Solo de noche: de día dejaba un halo celeste (segunda revisión).
- Página: `meta charset`, la caja de respaldo ya no se ve vacía, «29 piezas» (no poses), textos que no calzaban, y una sección nueva con el encuadre del teléfono.
- Las escenas base se copiaron a `/mnt/project-files/diseno/weave-17oct/calle-dia-base.png` y `calle-noche-base.png`.

## Para App (cuando escriba el spec de la bienvenida)
- En la Q a 375 × 667 la calle se ve de los techos para abajo (filas 630 a 1792 de la escena; la escena entera la haría crecer unos 100 px de pantalla): el cielo, los cables y las nubes quedan fuera. Lo decide Wilmer (tarjeta en el hilo de Diseño). `armar_telefono.py` arma las dos muestras.
- A tamaño real el yigüirro mide unos 12 px de pantalla a 375 de ancho.
- En la Q las estrellas son capas aparte que titilan (`barrio-estrellas-a.png` y `-b.png`): una nube en el lugar de la muestra quedaría debajo de 532 de 1739 px de la capa a y 781 de 1463 de la b. Hay que taparlas o mover las nubes.
- Weave dibujó inclinado el cable falso en A1–A3 y B1, B3–B5 (−19° a 15°): puestas sobre un tramo derecho quedan giradas. Las que entran casi derechas: A4–A6 y las de noche 4–6; B2 queda girada unos 7°.
- B no tiene versión de noche. Los pájaros de día y de noche están en otras poses y otros lugares: en el fundido de día a noche (0,8 s) se verían dobles si no se apagan antes.
- La luna no está protegida en `armar_calle.py`; hoy ninguna nube cae sobre ella.
- Wilmer (17 oct, 18:45:27Z, hilo de Diseño), solo como idea: «siento que they pop up a little bit más allá en que toda la imagen, pero vamos a ver qué tal». Quiere verlos puestos en la bienvenida antes de decidir. Si resaltan, se puede bajar la saturación o adelgazar la línea con código, sin otra corrida. Diseño le avisa cuando estén en la bienvenida.
