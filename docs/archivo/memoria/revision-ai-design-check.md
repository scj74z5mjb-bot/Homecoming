---
name: revision-ai-design-check
description: Revisión con la skill ai-design-check (2 nov 2026): 7 propuestas para verse menos AI, cuáles chocan con lo aprobado y qué espera a Wil
metadata:
  type: project
  modified: 2026-11-02T21:00:35.065Z
---

- Pedido de Wil 2 nov 20:36:13Z: correr la skill ai-design-check en la app para que se vea «cada vez menos AI» antes de la beta.
- Skill elegida: enmerasoftware/ai-design-check v0.10.1 (MIT, commit 2ea648cb). Solo se corrió `check --json` (solo lee). Otros comandos abren Chrome o escriben: no correrlos sin revisar.
- Página: https://claude.ai/artifact/XhStxfb5zaGUV6mq1iRpU2. Repo: claude/investigacion-finerd, docs/investigacion/2026-11-02/ai-design-check/ (563f0e7d). Copia en /mnt/project-files/diseno/ai-design-check-2nov/.
- Recomendadas: (1) rótulos de tarjeta en minúscula. Choca con spec 6m.7 y con la base v6.15, así que hay que reabrirlo. (2) Títulos serif a peso normal. Cambia la base v6.15; ojo, la letra «HC cifras» solo existe a 700.
- No recomendadas: (3) ritmo de espacios entre bloques (costo medio); (4) cajitas 16→20 px (casi no se ve).
- Chocan con lo aprobado: (5) cajas dentro de tarjetas, por 6m.2; (6) enlaces en tinta, por 6l F4/F1. También la PRO a 800 y las exclamaciones: las dos están en el spec.
- Se quedan: «Hola», los 01/02/03, la casa y el tarrito, tourTap, el rebote de las celebraciones, los emojis del PRO, los dibujos.
- «Por / día» en dos renglones es a propósito (fitPairs, 25 B y 70-Q24). No es un defecto.
- TANDA 2 (Wil 21:47Z): 1 sí condicionado («que no se vea pequeño»): va a 14 px/650 como las cajitas (la pág. 1 decía 15, error corregido); reabre 6m.7; Wil lo mira en beta-prueba, si chico → 15. 2 títulos «no me mata» = leído como no. 3 «dale» al ritmo: solo 2 huecos 22→18 (Progreso bajo el tarrito, Tu plata antes de «Anotar a mano»); la pila NO (error de medida: bordes claros). 4 y 6 se quedan. 5 explicado.
- Pidió montos centrados («revisa todo»): 19 montos sacados del código; aire 23/10 → 16/16 con 5 reglas CSS. Tarjeta abierta cmsg_0133ZathTTJuAGqCPyYETvPG3sKxUS5F17pcyte6LYxHfh.
- Números con contexto para «1,935 h»: A «56 h menos desde que empezaste» (= tarrito, hoursFloor), B meses de trabajo, C línea de 6 meses. Recomendada A. Tarjeta cmsg_0133ZathTTJuAGqCPyYETvPGWqchL7nyY2JG2smxwN8KV4. Página 2: https://claude.ai/artifact/ByLE7ShUPjwjfqAj2uvaLA (fa18c4ae).
- DECIDIDO (Wil 3 nov 01:47:36Z, cmsg_0133ZathTTJuAGqCPyYETvPGXZek4xoJtFGTLNRXnJbobL): sí a rótulos en minúscula (14 px), montos centrados, ritmo y horas con propósito (leído como A; tarjetas cerradas con A y «Sí, centrarlos»). «Hola» en negrita se queda. Cajas dentro de tarjetas: maqueta con raya y sin borde; recomendé dejarlas (es esquema, y deshace 6r.4 j, que Wil pidió el 20 oct); Wil 3 nov 03:16:45Z «sip dejemoslo» = las cajas SE QUEDAN; no corrigió la A. Paquete mandado a la directora para App (d359f38c), con el spec primero.

**Why:** que otro hilo no vuelva a proponer cambios ya marcados como choque, ni repita la revisión.
**How to apply:** el paquete aprobado va con el spec primero (reabrir 6m.7, texto nuevo de A en ES/EN) y después App; no volver a proponer las cajas sin caja salvo que Wil lo pida. Ver [[pila-dibujos-hoy]].
