# Tanda 6 · Anexo H9 en dólares · «Terminás antes» con lo que se ve (spec 6bu.22)

Este anexo es parte de la tanda 6, como `k123.md`. No cambia el prompt de la tanda. Valen todas sus reglas, salvo la excepción de la regla 3 que se explica abajo.

**Cuándo:** después de la Parte 0, en cualquier momento de la tanda. Es una pieza cerrada: un commit y un push a `kimi/tanda6`, y su informe `kimi-h/h9-dolar.md`.

**Por qué va antes de la beta:** Wil eligió «Antes de la beta» en la tarjeta de Revisión «¿Cambiamos «Terminás antes» para que cuente los dólares que se ven?» (21 nov 17:48:44Z), y pidió que te llegue ya. El detalle de Revisión está en `/mnt/project-files/revision/2026-11-21-h9-dolar/`: `TARJETA.md`, `h9-dolar-lado-a-lado.png`, `guiones/` y `salidas/`.

## Qué leer

- **6bu.22 entero** en `docs/HOMECOMING-v7-SPEC.md`, en especial «Reparto de lo mostrado» y el párrafo nuevo «La simulación usa lo que se ve». Manda el spec, no este anexo. Si los dos dicen cosas distintas, anotalo en el informe y seguí el spec.

## El cambio (excepción a la regla 3: matemática)

En `shWhatIf`, rama `k==='raise'` (en la unión, `app/index.html`, la línea que empieza con `else if(k==='raise'){const amt=S.salary*wiPct(`), hoy dice:

```js
const R=simulate(S.debts,S.budget+half,S.method);
```

Pasa a simular con `plan`, el número que muestra «Va al plan»:

```js
const R=simulate(S.debts,S.budget+plan,S.method);
```

`plan` ya está en la misma línea: `Math.floor(Math.round(amt)/2)`.

**Y en la misma línea, «Terminás después»** (spec 6bu.22, pregunta 1 de la referencia; Wil, 21 nov 18:30:48Z, «Sí, antes de la beta»): si `R.months` es mayor que `P.months`, en lugar de `wiSame()` va la cajita `[t('wi_later'), wiMo(R.months − P.months)]`, en el mismo lugar que `wi_sooner`. `wiSame()` sale solo cuando son iguales. Así quedó en la imagen que vio Wil (`/mnt/project-files/constructor/2026-11-21-h9-tarde/`):

```js
const R=simulate(S.debts,S.budget+plan,S.method);const n=Math.max(0,P.months-R.months),tarde=Math.max(0,R.months-P.months);out=!P.ok||!R.ok?t('wi_no_plan'):C([[t('wi_more'),money(amt)],[t('wi_plan'),money(plan)],[t('wi_yours'),money(tuyo)],...(n>0?[[t('wi_sooner'),wiMo(n)]]:tarde>0?[[t('wi_later'),wiMo(tarde)]]:[])])+(n>0||tarde>0?'':wiSame());
```

Esas dos cosas son lo único que cambia. Si `half` queda sin uso, lo quitás de esa línea. Actualizá el comentario del final de la línea: hoy dice «simulate conserva half».

- Va en el código base de `app/index.html`, que en esta tanda es tuyo. Después rearmá con `herramientas/armar_v8.py` y comprobá con `--comprobar`.
- `simulate`, `rank`, `monthPayments`, `payInt`, «Más al mes», «Va al plan» y «Para vos» **no se cambian**.
- No hay texto nuevo: «Terminás antes» (`wi_sooner`), «Terminás después» (`wi_later`), `wiSame()` y `wi_no_plan` ya existen.

## Pruebas (regla 6: cada una tiene que poder fallar)

1. **`pruebas/k6/h9dolar/terminas.cjs`** (node, Chromium): en ¿Y si…? › «Me entra más», «Terminás antes» y sus meses contra **la referencia aparte**.
   - **La referencia no la escribís vos.** La escribe Revisión, en un contexto nuevo, desde el spec, como `pruebas/k6/h9dolar/ref_h9.py` (o `.cjs`). Te la pasa el hilo de Kimi.
   - Si la referencia no llegó cuando terminás, dejá la prueba lista para leerla y escribí en el informe «INCOMPLETO: falta la referencia».
   - Casos mínimos:
     - el de la tarjeta: salario $1,700, 1 %, una tarjeta de $2,031 al 24 %, pago al mes $150 → «Más al mes» $17, «Va al plan» $8, «Para vos» $9 y «El mes en que terminás todo no cambia.», sin «Terminás antes»;
     - un caso en dólares donde `plan` da un mes **más** que `amt/2` (de los 22 de `salidas/realistas-99.txt`) y uno con 2 meses de diferencia (de los 3);
     - `plan` = 0 («Más al mes» $1): los meses del plan de hoy y `wiSame()`;
     - con el aumento el plan termina más tarde: `mas_tarde_colones` (21 → 22 meses, «Terminás después 1 mes») y `mas_tarde_dolares` (40 → 42, «Terminás después 2 meses») de la referencia;
     - colones: 20 casos al azar que dan lo mismo que antes del cambio (control);
     - ES y EN.
   - Mutantes que tienen que fallar: una copia con `S.budget+half` otra vez, y una sin «Terminás después» (`wiSame()` cuando el plan termina más tarde).
2. **Pruebas que leen «Terminás antes» con un aumento** (Revisión las nombra; no las comprobó una por una): `v7116/h9_mas.py`, `v765/t65-wi.py`, `rev761/ronda3|4|5/ysi_azar.py` (tuyas en esta tanda) y `v8/ysi.cjs` (del constructor: si falla por este cambio, no la tocás; dejás el cambio como `kimi-h/parches/ysi-h9.diff` y lo explicás). Corrélas antes y después y dá «X de Y». Si un esperado cambia, citá el renglón del spec que lo cambia.
3. **Sin bajar la vara** (regla 7): `mathcheck.py` e `invariantes.py`, «X de Y» antes y después.

## Lo que queda fuera

- «Pongo un pago extra», «Si me pagan» y las demás preguntas de ¿Y si…?: no cambian.
- K124 (parte F de la tanda): sigue después de la beta.

## Después

Revisión revisa la matemática en un contexto nuevo antes de que el constructor una. Hasta entonces la pieza no está hecha.
