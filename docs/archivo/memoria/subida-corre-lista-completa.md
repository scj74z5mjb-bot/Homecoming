---
name: subida-corre-lista-completa
description: Antes de cada subida a beta-prueba se corre TODA la lista de pruebas de CLAUDE.md (no una selección); reporte «X de Y en verde» con cada roja y su motivo
metadata:
  type: feedback
  modified: 2026-11-07T09:22:45.319Z
---
Coordinador, 7 nov 09:22Z. Se dio después de que la Revisión (inventario K063) encontró 10 pruebas en rojo con la v7.111. App había reportado «todas pasan», pero solo había corrido 42 carriles elegidos, y achtest, que está en la lista de CLAUDE.md, quedó fuera.

**Why:** una selección esconde pruebas rotas. Además una prueba roja con la app buena no avisa de nada, y eso deja cifras sin protección ([[garantia-matematica-obligatoria]]).

**How to apply:**
- Antes de subir, correr todas las pruebas de la lista de CLAUDE.md, más las de pruebas/v71NN/.
- Reportar «X de Y en verde» y nombrar cada roja con su motivo.
- No decir «todas» si fue una selección.
- Una prueba desactualizada se pone al día, con mutante que muera. No queda roja.

Ver [[subida-beta-prueba-la-decide-app]].
