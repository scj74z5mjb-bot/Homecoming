---
name: revision-v8-velocidad-pwa
description: Medición de carga, PWA y memoria de la v8 (14 nov 2026, 0ed1af8c): 2 bloqueos (C1 peso, P1 sw.js); método y guiones
metadata:
  type: project
  modified: 2026-11-14T11:25:00.956Z
---

Informe: `/mnt/project-files/revision/2026-11-14-v8-velocidad-pwa.md`; guiones en `revision/2026-11-14-v8-velocidad-pwa-guiones/` (carga/, pwa/, datos/, cada una con HALLAZGOS.md). Revisado por revisor-entrega (11:22 UTC), arreglos de texto hechos.

- **C1 bloquea:** index.html 13,4 MB (8,7 MB brotli), 83 % es `const WEBP=`; un solo `<script>` (línea 2322 a 7084) → pantalla oscura hasta bajar todo: 50,2 s en 4G lento (1,44 Mbps/562 ms) a 4×. La v7.115 de beta-prueba ya tardaba 47,4 s. La bienvenida no usa WEBP. Sin WEBP (piso): 6,2 s; 480×360: 20,7 s. Propuesta: arte a archivos, WEBP como mapa de rutas. Decide Wil.
- **P1 bloquea:** sw.js:15–18, la carrera de 3 s se resuelve con los encabezados, no el cuerpo: tras cada publicación, en blanco hasta bajar todo. `pruebas/v751/r9-02.py:23` atrasa encabezados, nunca probó «baja lento».
- Antes de `homecoming-v8.0`: P5 (APP_V=CACHE no está en la lista de CLAUDE.md; existe en u4_contanos.py:796) y P6 (spec sin «vista2»). Lista de cambios en el informe.
- Datos: 50 deudas + 2 años = 611 K caracteres (11,7 % de la cuota de Chromium). Lento por logros (`onTimeStreak`, 32 % CPU) y `monthPayments` ×23 por dibujo; `simulate` 0,5 ms. Puede esperar.
- Método: servidor que imita Netlify (brotli, ETag/304, max-age=0); red por CDP; CPU 4× = sustituto de Android medio. La red de CDP NO frena los pedidos del SW. Con los datos de ejemplo el recorrido abierto (tourI) bloquea la actualización: cerrarlo antes. `page.$()` sin dispose() retiene la vista vieja (falsa fuga).
- No medido: Safari/iPhone (no hay WebKit), Android real, Netlify real. Falta `playwright` de Python en el contenedor (las pruebas r9-* no corren).

**Why:** el arreglo de C1/P1 y la próxima medición no tienen que rehacer el método.
**How to apply:** tras el arreglo, volver a correr `carga/serie_a.sh` y `pwa/t4_senal_mala.cjs` sobre la rama nueva. Ver [[v8-construir-rama]] y [[revision-v8-seguridad-accesibilidad]].
