---
name: revision-v787-pro-gratis
description: Revisiones xhigh de la v7.87 (6ad, anotar y quincena gratis): invariante (1 nov 00:04Z), cuenta construida (06:24Z) frase desde el 16 (10:50Z) y nota E, G por fecha (11:44Z); veredictos, B1, sondas
metadata:
  type: project
  modified: 2026-11-02T00:16:32.601Z
---

**Borrador** (1 nov 00:04Z, a94813a5). El invariante «prender o apagar el PRO no cambia "Lo que te queda" ni la quincena» se cumple. C1: la quincena con Gh no sumaba (13 de 72). Wil decidió qh − G (00:17:46Z). Informe: revision/v787-pro-gratis-invariante-revision-2026-11-01.md; tabla N1 de 10 puertas.

**Construida** (06:24Z, proto/v787 @ a52528d2, código 79838d29, contra 98d4c3f3). La cuenta está bien. En 300 estados: 0 diferencias contra el modelo y 0 entre PRO prendido y apagado; las cajitas suman «Lo que te queda» en 99 de 99; la guarda sin S.pro funciona; 0 errores. invariantes y mathcheck pasan.
- B1 (bloquea la subida, no el código): v780test (9) y v770test (7) fallan. Todo son reglas viejas que 6ad cambia, más c11, que hace clic en el centro de la tarjeta (la puerta funciona; comprobado a mano). 6ad.8 pedía ponerlas al día en el mismo commit y nombra solo 5 archivos.
- Notas: proS() en pfQAsk crea S.pro al abrir la hoja del salario (70-Q14); S.pro.q fuera de SH_KEYS; 3 claves sin uso.
- Informe: revision/v787-construida-revision-2026-11-01.md (md5 c8ff7209). Sonda: v787-construida-pruebas/ (LEEME.md).

**Frase desde el 16** (10:50Z, regla nueva de Wil 10:11:41Z «A: usar la cajita»; código 2883cd89, spec 2b880849). Está bien: 0 diferencias en 360 estados desde el 16, 0 frases engañosas (reglas A–D), del 1 al 15 igual (200). La prueba del otro agente no estaba en la rama. B1: gratis g03/g04/g05, v780 c10 y v770 t70-r10b piden la regla vieja; cambiar _g787.py, _v780.py L187 y pro_ref.py L345 a move = pl(q1, q2'), short = None con h = 2. Nota E (para Wil): desde el 16 «Pasá» puede pedir de la primera lo que la primera gastó (2 de 130; viene de qh − G); recomendé dejarlo. Informe: revision/v787-frase-quincena-16-revision-2026-11-01.md (md5 1b603353), sonda v787-frase-quincena-pruebas/.

**Nota E construida** (11:44Z; Wil «Arreglalo ok» 11:16:57Z; código ce596867, spec ef0178af). Está bien: G1 = gastos de L al 15, G2 = G − G1; 840 estados con 0 diferencias, G2 ≥ 0, suma bien, 1–15 y G1 = 0 sin cambios. B1: gratis g03/g04/g05/g11, v780 c10 y v770 t70-r10b ponen todo G en la segunda. N1: con pago el 24, la caja «Del 1 al 15» trae gastos del mes pasado (para que Wil lo vea). Informe revision/v787-nota-e-revision-2026-11-01.md (md5 13252938). Lección: bajar la rama antes de leerla (dije v7.81 en beta-prueba; era v7.86).

**Why:** App necesita las dos revisiones antes de subir la v7.87 (P079, [[gratis-anotar-p079]]).
**Publicada** (2 nov 00:16Z, beta-prueba 1d030a22): index.html = ce596867 byte a byte. gratis (102.311 comprobaciones), v780, v770 y medianoche PASAN (B1 resuelto). g11 atrapa mE1–mE3; medianoche atrapa el mutante UTC de proQuin (5 de 8). Informe revision/v787-publicada-revision-2026-11-02.md.
**How to apply:** si Wil cambia N1, el caso 1nov_00h00_cr de medianoche.py cambia. Ver [[revision-matematica-presupuesto-v780]].
