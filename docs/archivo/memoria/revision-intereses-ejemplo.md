---
name: revision-intereses-ejemplo
description: Revisión xhigh (26 oct) de los intereses de sample(): los 5 pagos propuestos son correctos; informe, qué falta para construir y cómo correr las pruebas aquí
metadata:
  type: project
  modified: 2026-10-26T16:08:56.662Z
---

- Informe: `/mnt/project-files/revision/intereses-ejemplo-revision-2026-10-26.md` (15:57Z, Opus xhigh). Pruebas y salidas en `intereses-ejemplo-pruebas/` (`indep.py` con fracciones exactas, 3 métodos; `parchar.py`).
- Veredicto: los 5 son correctos según U2 regla 1: BAC 25,569 y 22,136; Popular 98,024 y 97,020; Carro 89,200. Cada uno es la única solución entera, y hay un solo saldo de inicio que cierra en los saldos de hoy. Ningún decimal queda cerca de ,5 (el más cercano a 0.16).
- `prueba_ejemplo.py` (rama App 259bdb2) puede fallar: roja con beta-prueba, verde con la copia, roja con 4 mutantes (±₡1 y dos cambios a `payInt`). Con la copia: v725test sin ningún `ok` en falso, v759test 50/50 (solo Chromium), mathcheck con 0 diferencias.
- **Wil aprobó (26 oct 16:07:53Z, cmsg_0133ZathTTJuAGqCPyYETvPG2VGR9q5rKNehS6jerZcvYw):** «sigamos con tus recomendaciones y si tienes que mover algo, por favor hazlo». Revisión se lo pasó a la directora a las 16:09Z para que App construya; Revisión no toca git.
- Falta para construir: mover la prueba a `pruebas/` y a CLAUDE.md; nota en el spec y el sí de Wil (58 h → 56 h); 6 lugares con los números viejos (beta-prueba/v7661, v770, v770-tour, v7662-cajitas, v772-sobre-766, rama App) más la copia de `rtest.py`. El tarrito del ejemplo queda a 1 h del borde (con 55 h saldría vacío).
- Cómo correr aquí (26 oct): el Playwright de Python no viene instalado (`pip install playwright`, sin `playwright install`). Chromium está en `/opt/pw-browsers/chromium-1243/chrome-linux64/chrome`; la ruta 1194 de CLAUDE.md no existe. `v759test` necesita `MOTORES=chromium`. `rtest` usa su propia copia del ejemplo: no sirve para probar un cambio a `sample()`.
- Lección: `pkill -f "texto"` dentro de Bash también mata al shell que lo corre (sale con 144). **How to apply:** buscar el PID con `ps` y matar ese.

Ver [[revision-matematica-v767]] y [[revision-matematica-v765]].
