---
name: revision-v7114-6bo7-codigo
description: Revisión del código de 6bo.7 «¿Ya pagaste?» (4391d9f6, 11 nov 2026): K1–K3, decisiones a–f, las 28 rojas de p006test y trampas de esas pruebas
metadata:
  type: project
  modified: 2026-11-11T05:33:03.181Z
---

Informe: `/mnt/project-files/revision/v7114-6bo7-codigo-revision-2026-11-11.md` (con la vuelta 2; md5 7601a2b7), guiones en `revision/v7114-6bo7-guiones/`.

- Cuenta bien: regla 8 en 83 de 83; cuenta interna de la regla 9 en 85 de 85. Mutantes Ma (sin a) y Mb (sin b) fallan 4 de 8 cada uno.
- Pantalla mal (App arregla, no va a Wil): K1 Alta, modo cubierto o asignado: «te ahorrás» y fechas por deuda rebotan el día del adelanto (`tlData` usa `plan()`, `minVsPlan` usa `E=ds`). K2b Media, `cuoEndOf` sin `balAdv`. K3 Alta, `d1State` `r.A` con el saldo de hoy: una deuda en ₡0 pide otra vez su fila.
- Para Wil: falta su sí a 6bo.7 (spec l. 5613). K2a: «faltan N» de cuotas baja el día del adelanto (recomendé que sí baje).
- p006test 56 de 84: 27 rojas son de la prueba o de nombres del contrato, 1 es la decisión d (t18).
- `v793/ak.py` `tarjetas` queda roja por 6bo.9 punto 3: hay que actualizar la prueba.
- Vuelta 2 (74f4c561, 05:56Z): K1, K2b y K3 dan 0 de 85; regla 8 da 83 de 83. Corrí 9 pruebas viejas con `APP` y todas salieron en verde.

**Why:** las pruebas de P006 se escribieron antes del código. Varias fallan por su propio arnés, y entonces no prueban nada.
**How to apply:** en p006, `foto()` cierra la hoja de «Sí»: tomar la foto antes. `textos_pestanas` lee `innerText` de una copia fuera de la página y pierde los renglones. Antes de culpar a la app, revisar con `ypRows().behind` si la regla 3 d esconde la tarjeta. t15 corre las pruebas viejas contra `../app` si no recibe `T15_APP`. `meses`, `camino`, `quincena16`, `super` y `pctdown` solo leen `APP`. El `SOLO=` de t15 se pasa a las pruebas de adentro, y entonces no corren nada. Para `v759test`, usar `MOTORES=chromium`; para `v7109test`, usar `GIT_DIR` del repositorio.

Ver [[revision-v7114-agui-6bo]].
