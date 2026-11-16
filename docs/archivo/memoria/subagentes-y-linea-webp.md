---
name: subagentes-y-linea-webp
description: Todo prompt de subagente que toque app/index.html lleva el filtro de la línea const WEBP= escrito; un subagente Sonnet imprimió fragmentos el 20 oct
metadata:
  type: feedback
  modified: 2026-10-20T02:58:49.941Z
---

Cada prompt de subagente que lea `app/index.html` lleva escrito el filtro: `grep -v "^const WEBP="` o leer con Python sin imprimir esa línea. Lo pide la directora (20 oct, 02:58Z).

**Why:** el 20 oct, un subagente Sonnet que medía el peso de la app imprimió con un `grep -o` dos fragmentos cortos de esa línea, de menos de 100 caracteres. Fue solo en su transcripción, no en el repo. Decirle «no la imprimas» no alcanzó, porque `grep -o` sobre todo el archivo la toca igual.

**How to apply:** poner la orden y el comando exacto en el prompt. También pedirle que nunca use `grep -o` ni `cut` sobre el archivo entero sin el filtro. La línea cambia de número con cada versión (665 en la v7.64): filtrar por texto, no por número. Ver [[revisores-con-su-tipo-de-agente]].
