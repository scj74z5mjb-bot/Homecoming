# Bienvenida viva en loop — notas de investigación (8 oct 2026)

Marcas: [V] fuente primaria leída · [V*] leída con herramienta que resume · [R] solo resumen del buscador · [I] inferencia · [NV] no verificado.
Pasos usados se cuentan al final. Hosts bloqueados en un solo bloque al final.

## 0. Lo que ya existe en el repo (leído, [V repo])
- Casa v7.40: fondo `house-fondo-day/night.png` 1448×1086; piezas chair/bush/agave recortadas por diferencia contra `house-sin-piezas-day.png` (ChatGPT). CSS: `hcRock` 3,2 s ±3°, `hcSway` 4,6 s skewX ±1°, `hcSway2` 3,8 s ±2° con -1,1 s de desfase; `infinite`; `@media (prefers-reduced-motion:reduce){.house-r .hp img{animation:none}}` y además regla global `*{animation:none!important}`. No hay pausa por `visibilitychange` para la casa (el listener existe solo para sync, dayCheck y SW).
- `.onb-art{max-width:340px}`; arte 4:3 → 340×255 a 390 px; casa dibujada 1,92:1 → ~203 px de alto a 390.
- Piezas descartadas: `mecedora-descartada.png`, `plantas-descartada.png` (1491×1055, ni siquiera mismo lienzo): ChatGPT las entregó más grandes y corridas.
- F1 §7 idea 2 (escena por hora) y 5 (puerta que se abre al tocar Empezar, ~10 KB, 0,3–0,6 s). F5 §2: escena 1 «la casa y su calle» con bus y pulpería; vertical 4:5 NO cabe (Empezar sale de pantalla en 375×667 y 360×740). F5 §7: Rive/Lottie, piezas registradas, prueba apilar-y-restar con umbral (>0,3 % píxeles con dif >24 = falla) + prueba de mover cada pieza. F7 §3: piezas PNG/WebP + código es lo más barato; Rive runtime ~1,67 MB iOS; Lottie con raster → dotLottie.
- F5 §10 sesgo regional: cerros sin nombre; Caribe sin estación seca; Puntarenas+Limón+Guanacaste 27 %.
- F1 §4: evitar como protagonista rana, tucán, perezoso, volcán, playa; auténtico y poco gastado: casa de barrio con corredor, pulpería, yigüirro discreto.

## Preguntas (se llenan abajo)
