---
name: revision-k063-inventario
description: Revisión xhigh del inventario K063 sobre la v7.111 (7 nov 2026): cifras que faltan, 10 pruebas rojas con la app sin cambio, cifras sin prueba en verde
metadata:
  type: project
  modified: 2026-11-07T09:20:51.811Z
---

Pedido de App 7 nov 07:25Z (vía coordinación). Informe: `/mnt/project-files/revision/k063-inventario-revision-2026-11-07.md`; corredor y registros en `…-guiones/` (`mut.py`: copia de la app, un cambio que sale una vez, control por comando).

- Las 11 cifras nuevas de la v7.108 a la v7.111 (#intCard, filas de Progreso Y2, int_end, int_guess, int_from, hoja Q, minUp, «Ya pagué» con red) tienen una prueba que mata su mutante.
- 10 pruebas están ROJAS con la v7.111 sin cambio (Chromium 1194): achtest y v784/pago_extra (buscan #paysCard), v766 t66-dia (K065: pagos de este mes con fecha futura; probado con pordia.py), v794/al (#intCard .big con margen 0), v782 c06/c07/c22, v7702 t05/t11, v764 q20 y q17, cazatest (±₡1 en el paso 5, inferido K064), v759 u2-11 (Deshacer se fue a la hoja).
- Sin prueba en verde: el monto del .ics; «N h» del tarrito y «Te faltan N h»; plata extra «Bajó/Horas»; «h menos / meses de trabajo»; la hoja «Por día»; «¿Pagaste todo?»; «Tus logros»; los textos de los logros; «¿Por qué?» del paso 4 (M27).
- El mutante del reparto `floor`→`round` vive en la v7.111: casi equivalente con 6bh.3, inferido.

**Why:** la regla de Wil es que cada cifra tenga una prueba que pueda fallar. Una prueba roja con la app buena no avisa de nada.
**How to apply:** al revisar la v7.112 o la puesta al día de las pruebas, volver a correr `ctl.json` con `mut.py` (PAR=3, se recupera de los registros si se reinicia el contenedor). Chromium en /opt/pw-browsers/chromium-1194. Ver [[revision-v7111-intereses]], [[app-v7111-estado]].
