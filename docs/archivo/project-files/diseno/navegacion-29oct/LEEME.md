# Hojas y pantallas de Homecoming (29 oct 2026)

Pedido de Wil (29 oct 15:27Z a 15:39Z): la hoja «Cuánto va a cada grupo» se cerró al hacer scroll y perdió lo escrito; quiere revisar toda la app, pantallas completas donde haga falta, un tour del PRO y saber por qué siguen saliendo hojas sin cajitas.

## Qué hay acá
- `pagina/hojas-y-pantallas.html` y `pagina/img/`: la página de decisión (inventario con filtros, regla hoja o pantalla, tour del PRO, 3 caminos con días, 4 decisiones).
- `pagina/inv.json`: una fila por versión de hoja (61) con veredicto de cajitas y destino.
- `inventario.json`: salida cruda de `scripts/inventario.py` (medidas de cada hoja y cobertura de lugares).
- `scripts/`:
  - `inventario.py <index.html> <carpeta>`: abre cada hoja de la app a 440×956, de día y de noche, y saca foto. Falla (código 1) si una función que llama a `openSheet` no tiene caso, si un caso abre otra hoja (se mira quién llamó por la pila) o si un lugar `openSheet(` del código queda sin abrir. Se vio fallar sin el caso de shMove y con 3 lugares sin cubrir.
  - `datos.py <carpeta de fotos>`: arma `inv.json` y las miniaturas con la regla (pantalla completa si pide más de un dato, si el teclado de 378 px la tapa, si pasa del 60 % de la pantalla o si es una lista que crece) y 8 correcciones a mano.
  - `maq_pro.py <index.html> <carpeta>`: maquetas sobre la app real (Lo que trae el PRO, Cuánto va a cada grupo como pantalla, Comida, tour de 4 pasos).
  - `armar.py` + `armar_head.txt` + `cuerpo.html` + `armar_tail.txt`: arman la página. `check.py` la mide a 420 y 980 px.
- La app inventariada es `beta-prueba` v7.80.1 (ce42b63d). Se saca con `git show origin/beta-prueba:app/index.html`.

## Números
45 funciones abren hojas desde 47 lugares; 46 cubiertos y 1 excluido (syncPair: necesita el servidor del respaldo, apagado en la beta). 61 versiones: 20 pasan a pantalla completa (17 funciones), 35 siguen como hoja (24), 1 ya es pantalla, 5 apagadas. 16 se rehacen en cajitas; las otras 22 sin cajitas son formularios, botones para elegir, stickers y Ajustes (lista en la página).

## Revisiones
Dos revisores independientes. El primero: 8 hallazgos. El segundo: 9. Todos corregidos en esta versión.

## No comprobado
Nada está probado en un iPhone ni en el visor de claude.ai. El teclado (378 px) sale de una captura. Los días de cada camino son estimación.

## Fotos de noche
En la carpeta del project `diseno/navegacion-29oct/`: `inventario/` (151 fotos), `maquetas/` (20) y `primera-version/` (lo de las 15:49Z, reemplazado).
