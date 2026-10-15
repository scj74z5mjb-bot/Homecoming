# Aperturas en WebKit (revisión 8, arreglo 6)

Cada archivo es una corrida de `guiones/wk_ciclo.sh` (30 aperturas, un proceso por apertura con `guiones/wk_abre.py`, basado en la prueba del revisor). Se rota por 390×844 noche, 390×664 día, 320×568 noche, 375×667 noche, 390×844 día y 360×740 noche. Cada apertura espera 6 s. WebKit de Playwright en este contenedor (Linux), no Safari de iOS. Las corridas se hicieron de a una, sin otras pruebas a la vez.

| Archivo | Qué se abrió | Caídas |
|---|---|---|
| `wk-97667226.txt` | la Q de la noche anterior (con mix-blend-mode y título con blur) | 10 de 30 |
| `wk-b8578841.txt` | con los arreglos 1–5 | 9 de 30 |
| `wk-sinmezcla.txt` | + brillo ya compuesto, sin mix-blend-mode | 6 de 30 |
| `wk-1050.txt` | + sin mezcla, capas a 1050 px | 7 de 30 |
| `wk-sinmascara.txt` | + sin mezcla, sin mask-image | 9 de 30 |
| `wk-camaraquieta.txt` | + sin mezcla, cámara quieta y sin will-change | 5 de 30 |
| `wk-sindecode.txt` | + sin mezcla, sin img.decode() | 5 de 30 |
| `wk-sinimagenes.txt` | + sin mezcla, sin ninguna imagen del barrio | 3 de 30 |
| `wk-PF-sin-barrio.txt` | la PF (sin el barrio), control | 0 de 30 |
| `wk-sinmezcla-sinblur.txt` | sin mezcla y sin el blur animado del título | 0 de 30 |
| `wk-97667226-sinblur.txt` | la Q de la noche anterior, solo sin el blur del título (con mezcla) | 0 de 30 |
| `wk-24839f54.txt` | el arreglo 6 tal cual (sin blur, con mezcla) | 0 de 8: la corrida se cortó con el reinicio del contenedor; ver `wk-*-tras-reinicio.txt` |

Las caídas llegan siempre entre 0,9 y 1,15 s de abrir (`tmp/wk_diag.py` del scratchpad: sin lazo de resize), cuando el título está entrando con `filter: blur()`. Sin las imágenes igual se cae; sin el blur, nunca.

## Después del reinicio del contenedor (15 oct, 05:20–05:35 UTC)

| Archivo | Qué se abrió | Caídas |
|---|---|---|
| `wk-97667226-tras-reinicio.txt` | la Q de la noche anterior | 6 de 30 |
| `wk-24839f54-tras-reinicio.txt` | con los arreglos 1–6 (sin el blur del título) | **0 de 30** |
| `wk-sinmezcla-tras-reinicio.txt` | sin mix-blend-mode (con el blur) | 6 de 30 |
| `wk-1050-tras-reinicio.txt` | sin mezcla y capas a 1050 px (con el blur) | 9 de 30 |

En total, con el blur: 16 de 60 (la Q de hoy), 12 de 60 sin mezcla, 16 de 60 a 1050 px. Sin el blur: 0 de 98 (30 + 30 + 38).
