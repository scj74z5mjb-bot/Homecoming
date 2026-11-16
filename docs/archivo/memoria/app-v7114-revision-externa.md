---
name: app-v7114-revision-externa
description: Estado (11 nov 03:30Z) de H, L, S2, S4, maquetas M y el color de más de 6 deudas en la v7.114 (hilo App)
metadata:
  type: project
  modified: 2026-11-11T03:26:20.333Z
---

- Wil 11 nov 03:12:56Z: «Si a H y L. M dame maquetas no tomo decisiones graficas sin ver». Spec 6bq (proto/v7114 24d37833, f5510436).
- Construido en la rama proto/v7114-hl (6776d889): H aviso «No se pudo guardar en este teléfono.», L, S2, S4. Los 5 guiones de la revisión (`/mnt/project-files/revision/2026-11-11-revision-externa-v7113-guiones/`) fallan con la v7.113 y pasan. Falta la prueba de otro agente.
- El inglés «Couldn't save on this phone.» espera el sí de Wil (foto `/mnt/project-files/app/revision-externa/h-ingles.png`). Con H, la pantalla sigue mostrando el pago hasta recargar: se le dijo a Wil por medio de la directora.
- X (peso): sigue después de la beta (directora 03:15Z: sacar el arte no baja la descarga).
- Color: Wil (03:14Z) rechazó el gris para la 6.ª deuda en adelante. Quiere un color propio para cada deuda: un carrusel como el de los emojis o un selector. Pidió analizarlo con Fable («Consulta con fable»). No se construye hasta que elija. Se le dijo al agente de pruebas del color que no pruebe la regla 11.

- 04:50Z: 6bo.7 construido en proto/v7114-p006 (4391d9f6, con spec 6bo.7 regla 10 a–f); mathcheck 0 e invariantes 8/8. Pruebas del color hechas en proto/v7114-color (17bbb3cf; sin la regla 11). Pruebas 6bn 4/4 en proto/v7114 (07ae635d). Maquetas M en /mnt/project-files/app/maquetas-m/ (revisadas por Fable). Maquetas del color I1–I3 en /tmp/claude-0/sp-m/, en revisión; Fable recomienda I1 (6 colores, ninguna gris).
- J1 ya está construido como mín(sobra, falta); si Wil dice «no» a la 2 de Revisión, se quita el monto.

- Entregado: J1 K/V en /mnt/project-files/app/maquetas-m/j1/ (V recomendada, ya construida). M5-1b al 12 % de opacidad (al 22 % el texto baja de 4,5:1). Color I1–I3 en maquetas-m/color-i/ (I1 recomendada). Todo pasó por la revisión de Fable.
- M1, M2, M3, M4 y M5-2 construidos en proto/v7114-m (3a1951a6, sobre la rama del color), con spec 6bq.5b/5c en proto/v7114 (6fc0ec1a). Fable escribe las pruebas. Con M1, la hoja «Color de {deuda}» todavía muestra una tarjeta del carrusel: hay que preguntarle a Wil con foto.

- 06:45Z: J1 = «Podés ahorrar» / «You can save» (Wil 06:01Z), monto a la derecha; código fc007bd9 en proto/v7114. M5 definitivo SIN dibujos (Wil 06:31Z): M5-1 construido en proto/v7114-m (ba6589df); «Armá tu plan» y la taza se quedan (06:38Z). Sí a los 6 nombres de I2 (ya en proto/v7114-i2). Spec 233ec997, 09026d00. El contenedor se reinició 06:39Z: 4 agentes Fable retomados con los encargos en /tmp/claude-0/prompt-0..3.txt (I2, M, P006, J1).

- 09:20Z: INTEGRACIÓN en proto/v7114-int (worktree /tmp/claude-0/w7114int): v7114 + hl + p006 + p006-pruebas + p006-viejas + color + m + i2; caché homecoming-v7.114 y APP_V 7.114 (fe399f0f). Lista completa corriendo sola con /tmp/claude-0/int-run/correr.sh (resultados.tsv; termina con FIN). color.py: Fable le vuelve a poner M1 sobre los 12 colores. Arreglos de App: recorrido de Tu plata a 320 (ac91eff1), «›» de la fila Color 21 px (746acc9f, contarle a Wil), hoja de color que se deslizaba (2df0a596).

**Why:** son decisiones de Wil con hora. Un hilo nuevo no las tiene.
**How to apply:** antes de integrar la v7.114, unir proto/v7114-hl y leer este estado. Ver [[app-v7113-estado]].

## Q (11 nov 14:30:34Z, Wil «q»)
- Orden de pasos en Hoy: urgente («no cubre»/«Armá tu plan») arriba y aguinaldo debajo. Spec 6bn.8 b (proto/v7114 10697829), código en proto/v7114-q (fe325485). Falta: prueba agui_q.py (Fable), unir q a proto/v7114-int y re-correr hoytest y las de aguinaldo que esperaban «va primero».

- P005 «Este mes bajaste N h»: Wil YA dijo sí (3A) el 30 oct 01:08:38Z (base «respuestas» de https://claude.ai/artifact/YUJpXNCg35MF1zFg36Yu6U). El «no entra» de spec 6w.1 no trae sus palabras: corregir. Lo nuevo a preguntar: lugar (el tarrito fijo ya no está) y texto en inglés.

## v7.114 PUBLICADA en beta-prueba (12 nov 16:12Z)
- beta-prueba b7c29897 (merge de proto/v7114-int 7cb5675d); Netlify sirve homecoming-v7.114 sin errores. `main` NO (espera prueba de Wil).
- Corrida: 254 + 9 sueltas; 12 pruebas viejas al día con spec y mutantes; 9 rojas iguales en v7.113 (ESTADO, para v7.115). Revisión «sube»; Fable 2 vueltas (informe /mnt/project-files/revision/v7114-fable-entrega-2026-11-12.md).
- Para Wil (mandado al coordinador): J1=V citado; «›» de fila Color 21 px adentro (6m.9; foto app/v7114-entrega/flechita-color-390.png); logro que vuelve varias veces (6bq.3) — recomendé «una sola vez», espera su sí.
- LECCIÓN: un proceso con nohup/setsid muere cuando la sesión queda quieta (contenedor reiniciado 08:15Z y 09:46Z). Las corridas largas van con Bash run_in_background (tope 2 h) y se relanzan; el runner salta lo ya anotado.
- LECCIÓN: la lista de la corrida se arma con TODOS los .py de pruebas/ (no por patrón *test.py).
- Sigue: v7.115 (rama cer0ty 0fbe66c7, caché v7.115): M-2, B-1–B-3, V-1, N3 B2/B3, H5/H7/H8, 9 pruebas viejas.
