---
name: revision-v7114-agui-6bo
description: Revisión (11 nov 2026) del aguinaldo de la v7.114 (6bn, 48424533) y de la regla 6bo «¿Ya pagaste?» antes del código (346f4e39)
metadata:
  type: project
  modified: 2026-11-11T04:27:00Z
---

Hilo nuevo de Revisión (el viejo llegó al tope de adjuntos; handoff en `/mnt/project-files/revision/HANDOFF.md`).

- **6bo** (`v7114-6bo-regla-revision-2026-11-11.md`, entregado 11 nov ~01:22Z): regla incompleta, 2 altas (A1 «Al día» se pierde si pagás antes; A2 la fecha de la hoja borra `mes`) y 4 medias. Recomendé no construir 6bo.7 hasta cerrar A1 y A2.
- **6bo vuelta 2** (`v7114-6bo-regla-vuelta2-revision-2026-11-11.md`, 893f7028, 01:31Z): A1–A6 cerradas. Nuevas: B1 Media (logros sorpresa por fecha: «Dos de un solo», «Diciembre con plan» además de «Madrugador»), B2 Media (guarda de `monthEnd` l. 3396 por fecha), B3 Baja (ejemplo de 8c sin pago al mes; error mío). Resumen para Wil corregido (85 palabras). No hace falta otra vuelta antes del código; sí después (casos 1–23 + mutantes).
- **6bo vuelta 3** (`…-vuelta3-…`, fd4adfc9, 01:34Z): B1–B3 cerradas; resumen de 85 palabras exacto; G1 arreglado en app (1b32780c), 3 de 3 = C15; faltan prueba de G1, P1, P2.
- **6bn.7/6bn.8/6bn.9** (pedido 02:13Z; 71b0bb94 y arreglos 2cad764c; informe ya junto en `v7114-aguinaldo-revision-2026-11-11.md`, publicado 02:57Z, md5 3f511816): referencia `ref9.py` + control `dif6bn9.py` 1,452 de 1,452 sin fallas; 21 casos a mano; mutantes 5/5. Abiertos: J1 Media (rótulo «Lo que sobra» muestra `sobra`; con el tope se mueve `min(sobra,falta)`; 90 de 297), P3 Alta `v7114/aguinaldo.py` ROJA (todas las dif son «restando»; app bien), P4 Alta sin pruebas 6bn.7/8/9, W1 decir a Wil 3 cambios tras su «Ok perfecto» 02:11:46Z (sin deudas, monto, «The rest»), N3 foco, N4 `round(saldo)` deja la deuda sin cerrar (21 de 1,330). G1/G2/P1/P2 cerrados. Viejas en c6bdaa5c: 62 de 62, 59 verdes, 3 rojas que no son fallas de v7.114 (v751 R2-08=P2; igual7112 = 5 estados de 6bn.2; v796/as igual en v7.113). Con 2cad: 10 de 14 verdes; 4 rojas = P3 (aguinaldo.py, v764 q18, v766 t66-sug esperan reparto pre-«restando»; igual7112 125 estados de 6bn.8 + clave ing_sug_left). Informe final publicado 04:27Z (md5 5f3967d0). W1 para Wil mandado al coordinador 04:30Z: 1 sin deudas (rec. sí), 2 número = min(sobra,falta) (rec. sí; no = sin número; J1 depende de esto), 3 «The rest» (rec. sí: «What you have left» ya es «Lo que te queda»). Lista de App para J1/P3/P4 en el mismo mensaje.
- **Aguinaldo 6bn** (`v7114-aguinaldo-revision-2026-11-11.md`, parcial 01:24Z; faltan pruebas viejas, corriendo tras reinicio del contenedor): 3 de 3 pruebas nuevas fallan con v7.113 y pasan con v7.114. Control `dif6bn2.py` + `analiza.py` (1,032 estados, reglas R1–R6) limpio; H6 igual 20 de 20.
  - G1 Media: `toFund` (`Math.round(3×básico−ahorro)`) tiene el empate de ,5 de 6bn.1; 1,926 de 1,001,363; arreglo `cents()` da 0.
  - G2 Media, decide Wil: con `moreNobody` (el plan termina todas este mes) el aguinaldo igual dice «A {deuda}» (36 de 1,032); ¿Y si…? no. Recomendé B: sin fila «A …».
  - P1: mutante m2b (sin `x&&` en `wiNeed`) pasa las 3 pruebas nuevas; H6 sí se arma (hoja de Deudas guarda pago del mes 0).
  - P2: `v751/r2-08.py` sigue R2-08 vieja (pasa v7.113, falla v7.114).

**Why:** las pruebas de App dejan fuera a propósito los empates que la app falla (aguinaldo.py l. 277) y dicen «no se arma» sin probarlo. Un control diferencial con estados reales y mutantes de una línea halla eso.
**How to apply:** en cada vuelta, leer los docstrings de las pruebas nuevas buscando exclusiones; correr cada mutante con la prueba ENTERA, no un SOLO; correr las pruebas viejas que codifican la regla que cambió (r2-08 para 6bn.3). `run.py` marca `"ok": false` de datos como falso: leer el log. Citar líneas de código con `app/index.html` ENTERO: la copia sin `const WEBP=` (l. 942) corre todo en 1 (me pasó el 11 nov).

Ver [[revision-v7113-6bl]], [[app-v7113-estado]].
