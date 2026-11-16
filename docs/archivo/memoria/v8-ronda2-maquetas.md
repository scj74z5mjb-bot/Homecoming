---
name: v8-ronda2-maquetas
description: Maquetas v8 «Corredor» y «Vidrio», ronda 2 (12 nov 2026): qué se hizo, medidas, qué no mejoró, dónde están y cómo regenerarlas
metadata:
  type: project
  modified: 2026-11-12T02:23:08.764Z
---

- Hecha por el agente de Opus, revisada por Fable (12 nov). Cubre las 4 pestañas, «Ya pagué», la hoja de una deuda, noche, 320 px y el extra «Corredor sin crema» (Hoy y Deudas).
- Dato que manda: Hoy = próximo pago; Deudas = «Debés en total»; Tu plata = «Lo que te queda»; Progreso = horas a casa. Un solo botón albaricoque por pantalla.
- Medidas (440 px, ejemplo «base», 7.114 contra las maquetas): textos en negrita o de color sin bajar Hoy 19→13, Deudas 14→6, Tu plata 17→10, Progreso 20→12; cajas con borde 4/3/7/4→0; dato principal ÷ texto que le sigue 0,98→2,43. Sistema: 7 tamaños, 3 radios, 4 pesos (la 7.114 muestra 11, 8 y 7).
- NO mejoró: cantidad de tamaños de letra sin bajar, largo de página (Deudas ~1.950 px), montos repetidos (₡520,000 tres veces en Deudas; ₡800,000 tres veces en Tu plata; «Lo que te queda» dos veces seguidas). Eso pide cambio de contenido y lo decide Wil.
- Fuera de Hoy, «Corredor» y «Vidrio» son casi iguales.
- Arreglos de la supervisión: desvanecido bajo la píldora de pestañas (`.app::after`, variable `--cr-pie`); hoja oscura de «Vidrio» al 96 % de opacidad, porque el texto de la página se leía a través. El desenfoque en Chromium falla en la zona de las pestañas y en capturas con `clip`: no confiar en él para la legibilidad.
- MOSTRADA a Wil el 12 nov 02:32Z con 9 fotos (el hilo lleva 17 adjuntos de 24; tope de 6 por mensaje). Opinión dada: «Corredor» completo y conservar el crema. ESPERAN VOTO dos tarjetas: dirección (cmsg_0133ZathTTJuAGqCPyYETvPG2vj58RZ84T21BfF8DZq3iz; opciones «Corredor completo», «Corredor con Ya pagué oscura», «Vidrio completo», «Otra ronda con las dos») y crema (cmsg_0133ZathTTJuAGqCPyYETvPGGbVvFnzw1jNdbCEbpE5vt7; «Con crema», «Sin crema», «Ver sin crema en más pantallas»). Sin voto no se arma la ronda 3.
- Archivos en `/mnt/project-files/diseno/v8-piloto/`: `MEDIDAS.md`, `SISTEMA.md`, `ronda1/`, `ronda2/` (18 hojas `r2-*.png`, `paginas/`, `capturas/`, `datos/`). Regenerar: `node armar-corredor-css.js` (arma `corredor.css` desde `fuente/`), `node armar.js` (78 capturas, unos 13 min; pide la 7.114 servida en 127.0.0.1:8114; el servidor se apaga solo, levantarlo antes con `cd w114/app && python3 -m http.server 8114 --bind 127.0.0.1` desde un worktree de la 7.114), `node hojas2.js`. NO correr `construir.js`.
- No comprobado en iPhone ni en Safari (desenfoque, `:has()`, áreas seguras).
- Pendiente después del voto: dónde va el arte (propuesta: Hoy sin deudas y arriba de las hojas de detalle) y los montos repetidos, con maqueta.

**Why:** evita rehacer la ronda o repetir medidas.
**How to apply:** leer `MEDIDAS.md` y `SISTEMA.md` antes de tocar las maquetas. Ver [[v8-rediseno-direccion]].
