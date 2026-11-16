---
name: hojas-y-pantallas-29oct
description: 29 oct, inventario de todas las hojas de v7.80.1 desde el código, regla hoja o pantalla, tour del PRO y 4 decisiones a Wil (1B 2A 3A 4A recomendadas)
metadata:
  type: project
  modified: 2026-10-29T16:22:07.355Z
---

Pedido de Wil 29 oct 15:27Z–15:39Z: la hoja «Cuánto va a cada grupo» se cerró al hacer scroll; revisar toda la app, pantallas completas, tour del PRO, hojas sin cajitas («dijiste que revisaste todas»: el barrido del 21 oct estaba incompleto).

Página: https://claude.ai/artifact/AZDMhUpT1ApyaVVi49dktH. Repo rama Diseño `docs/investigacion/2026-10-29/navegacion/` (b363b996). Fotos de día y noche: /mnt/project-files/diseno/navegacion-29oct/ (inventario/, maquetas/).

Herramienta: `scripts/inventario.py` falla si una función con openSheet no tiene caso, si un caso abre otra hoja (pila) o si un lugar `openSheet(` queda sin abrir. Base de la «galería de estados» (salvaguarda 4). 45 funciones, 47 lugares, 61 versiones: 20 a pantalla completa, 35 hoja, 16 a rehacer en cajitas, 22 sin cajitas que son formularios/elegir/stickers/Ajustes.

Decisiones: Wil 17:50:34Z «todas… tal como recomendaste… la 1… la B» = 1B 2A 3A 4A (DECISIONES NAV-*). Pidió antes de construir revisar pequeña o grande: https://claude.ai/artifact/8oi9Ci5jzYPRL8BXawJxXT (20 pantalla, 35 hoja; cambian Ya pagué, pago extra, Gasto del año a hoja y ¿Y si…? a pantalla; 5 dudosas). APROBADA 18:21:59Z («hagámoslo y luego decidimos»; puede mover alguna después). Paquete a App vía directora: /mnt/project-files/diseno/navegacion-29oct/PARA-APP.md (rama Diseño f525153d). Esfuerzo: este hilo en high (directora 17:52Z). Antes: 1 camino (B 6–7 días recomendado; A 2–3; C 10–15); 2 «Más» y «Cambiar lo que te llega» a pantalla completa (choca con A102 del 27 oct); 3 «Lo que trae el PRO» y textos del tour (4 pasos, paso 4 Pegar); 4 formularios sin cajitas (A no). Causa probable del cierre: arrastre >90 px con scrollTop 0 y teclado iOS; no comprobado en iPhone.

**Why:** Wil perdió lo escrito y no confía en «revisé todas».
**How to apply:** lo construye App con la respuesta de Wil; antes de decir «todas», correr inventario.py. Relacionado: [[pro-necesita-recorrido]], [[todo-con-cajitas-poco-texto]].
