---
name: pila-dibujos-hoy
description: P068 pila de tarjetas en Hoy: set final de 16 dibujos (día y noche con luces), recortes y qué falta (spec y App)
metadata:
  type: project
  modified: 2026-11-02T08:53:17.254Z
---

- Wil eligió «A · Pila con bordes» (2 nov 01:58:54Z) para «Tu próximo pago» en Hoy; juego de dibujos por categoría para rotar (03:30:45Z).
- SET FINAL (Wil 07:20:58Z «Quiero j k l» y elecciones previas en DECISIONES PILA-ELEGIDOS): tarjeta t3 cuaderno, t5 A estado de cuenta, t6 B billetera, t7 C datáfono, t8 D soda, t9b E celular; préstamo p2 moto, p3 carro, p4 sala, J, K2, L2 (casas de las fotos de Wil; G, H, I fuera); cuotas cocina, c2 tele, c3 refri, c4 compu.
- Reglas de Wil: tarjeta solo en su campo (estado de cuenta, factura), nunca junto a la comida; casas josefinas sin postal ([[arte-sin-postal]]); las fotos de casas de Wil NO van al repo.
- Noche (07:22:02Z «estrellitas o la luna… menguante»): hecha con Weave (el código no dibuja), 160 cr. 8 lunas crecientes (t8, c3, t9b, p2, J, K2, L2, c4) y 6 menguantes; la cocina perdió los circulitos del calendario. Wil 08:38:43Z «…y listo» = se quedan así (mi lectura, dicha).
- Luces (08:38:43Z; «hoy» = A, tarjeta 08:39:25Z, 40 cr, quedan 2.477,9): lamparita en t3 y t5, lámpara colgante en t8, lámpara de mesita junto al sillón en p4. Versiones viejas en weave/noche/v1/.
- RECORTES (object-position y): de noche t3 56 %, t5 45 %, t8 30 % (para que se vea la lámpara); de día t3 78 %, t5 62 %, t8 66 %. La app necesita recorte por tema. Resto en maq_pila.py (R8).
- Archivos: repo rama `claude/investigacion-finerd`, docs/investigacion/2026-11-01/pila-e-icono/ (maq_pila.py WEAVE=8 NOCHE=1, weave/noche, prompts-luces.json, runs-ronda3.json). PNG 2400 px en /mnt/project-files/diseno/pila-icono-1nov/weave/noche/. Página https://claude.ai/artifact/9eZEuYrJZjJMxxGF5w5Be7 (v10).
- Error que se escapó en la v9: dije que las lunas de la soda y la refri eran menguantes; son crecientes (lo halló el revisor la segunda vez). Lección: verificar la forma de cada luna con un recorte ampliado, no con la miniatura.
- APROBADO TODO (Wil 09:18:33Z «listo aprobado todo»). Pausa por uso 100 % (09:19Z); retomar 13:00Z. Handoff: docs/investigacion/2026-11-01/pila-e-icono/HANDOFF-2026-11-02.md (copia en /mnt/project-files/diseno/pila-icono-1nov/). WebP listos en final/dia y final/noche + final/recortes.json. ROTACIÓN: «Cada mes» (tarjeta 09:28:19Z), cuotas por nombre (tele, refri, compu). 13:42Z retomé; propuesta de spec SPEC-PROPUESTA-pila.md (commit 904d35f9, revisor Fable high, arreglos sin 2.ª vuelta: el pago sale a la DERECHA +5°, se mueve al cerrar la hoja de shPay, mes 0–11). Mandada a la directora para App. 4 preguntas DECIDIDAS como la recomendada (Wil 18:40:03Z «Estoy de acuerdo», lectura de la directora): máx. 2 bordes, tamaño lo mide App, mismo dibujo si mismo tipo, deshacer sin animación. Uso semanal 18:39Z: 6 % (Fable 8 %).

**Why:** el siguiente hilo de Diseño no debe volver a preguntar lo ya elegido.
**How to apply:** leer esto antes de tocar la pila; cada gasto de Weave lleva su tarjeta ([[weave-luz-verde-sin-preguntar]]).

- 3 NOV: Wil 03:49:57Z «no quiero imágenes repetidas» + 03:52:11Z PERMISO ABIERTO de Weave («cuantos créditos desee»). Hueco: cuotas sin nombre. Hice 11 de día (110 cr, quedan 2.367,9): c5–c9 cuotas sin aparato, t10–t12, p7–p9. Ids y recortes en docs/investigacion/2026-11-03/pila-mas/runs.json (e1063e88); PNG en /mnt/project-files/diseno/pila-mas-3nov/. Página https://claude.ai/artifact/9UqHddRU17NH25HqRhby1w (1779fe17). Wil 04:24:19Z: casi todas bien; pulpería más tica y mesita sin tarjeta → p8b (A, recomendada) / p8c, t12b (30 cr, quedan 2.337,9; c5fd6b42). DECIDIDO: pulpería A (04:40:44Z) y entran los 11 («11», 04:43:44Z). Paquete revisado y MANDADO a App por la directora (pila-mas/final/, 59e1f731; quedan 2.207,9 cr).
