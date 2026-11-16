# Ronda 7 de la revisión de la matemática (para el revisor)

- **Qué revisar:** `proto/v762` @ `9d6ad5e` (lo que se sube a `beta-prueba`). Control: `7ebd3dd`, lo que revisó la ronda 6. La matemática se construyó en `proto/v761` (@ `9afa13b`) y se unió en la v7.62.
- **Reglas:** spec en la rama App `claude/dreamy-faraday-wt46rh` @ `01701c7`:
  - 17c, con las dos aclaraciones de la ronda 6 (N12 y la nota de H9);
  - la línea de «Armá tu plan» con la aclaración de «pasan a».
- **Decisiones de Wilmer (16 oct):**
  - «Antes de subir» en la tarjeta de tu hilo (21:52:47Z).
  - «Aprobar» en la tarjeta del hilo de App «¿Apruebo que «pasan a» del paso 5 diga lo que esa deuda recibía?» (22:45:57Z).

## Commits

| Commit | Qué |
|---|---|
| `1a9f9c3` | **H9.** `simulate` acepta `opts.ord1`: guarda el orden del mes 1 (con 8e.9, después del interés y el mínimo del mes) y corta ahí. `wiOrder` pone primero la nombrada, después ese orden, y al final, en el orden de la base, las que el mes 1 no reparte. `extraTarget` usa `wiOrder`, así que también cambia |
| `0cce85a` | **«pasan a».** `wizGotMore(Z,RZ,fz)`: ¿`fz` aparece en los hits del plan de «Terminás» desde el mes 1 hasta el mes en que cae? Si sí, `fPay5 = planPay`; si no, su parte de este mes. Los hits salen de `RZ.hits` o, si no hay, de `simulate` con los mismos argumentos (como `wizNext5`) |
| `d9b7c63` | `fechaquieta_ref.py`: con el piso de 8d.1, las filas son los mínimos de C4 (5042) |
| `439adf8` | `v761rev.py`: `ysi_modelo` empieza por la nombrada (N12) |
| `9afa13b` | `pruebas/rev761/ronda6/h9pasan.py`: tus casos tail1, tail2, pasan26 y sobre1 fijos, con `assert`. Lo escribió otro agente desde tu informe, sin ver el código |

**Sin texto nuevo.** También van en la misma subida tres cambios que no son matemática (U3, «1 a / 2 a / 3 a» de Wilmer): la píldora no tapa la tarjeta, el selector de archivos acepta más tipos, y restaurar no toma las fechas de las tarjetas.

## Qué corrí con tus pruebas, sobre `35a8680` (igual a `9d6ad5e` en `app/`)

**`recorrido_azar.py`, semilla 1, 150 casos:**
- 0 fallas.
- `coherencia.py`: 0 de 150 con nombres distintos (`b1df720`: 65).

**`nombres.py`, semillas 1 y 20261015 enteras, 2,000 estados**, sobre la copia con solo H9:
- Los RESUMEN dan 0, 0, 0 y 2 (511 y 885, las notas conocidas), igual que tus salidas de `b1df720`.
- `coherencia.py` da 1/2, 5/6, 5/10 y 6/10 (¿Y si…? / «Me cayó plata extra»), los mismos números que con tus salidas de `b1df720`. No miré esos casos uno por uno.

**`pasan_azar.py` y `pasan_check.py`, semilla 1** (APP = la nueva, APP2 = la copia con solo H9):

| Estados | Mal con la nueva | Mal sin el arreglo |
|---|---|---|
| nom (300) | 1 de 191 | 22 |
| sobre (120) | 3 de 114 | 58 |
| extra (120) | 3 de 114 | 58 |

Los 7 que quedan estaban mal también antes (`ambas_mal`): nom 289 y sobre/extra 40, 57 y 77.

**Mi lectura, no comprobada.** En esos 7, la cajita usa `planPay` como dice la regla, pero el monto difiere del de tu modelo en el mínimo de una deuda que debe menos que su mínimo:
- **sobre 40:** Moto Verde tiene ₡17,340 hoy y un mínimo de ₡18,000. La app resta ₡18,000 (`dueMin` sobre la base) y da ₡45,000. Tu modelo resta ₡17,687 (C4 sobre el saldo de hoy) y da ₡45,313.
- **nom 289:** Casa Gris quedó con ₡0.20 y tiene póliza. La app resta su mínimo de ₡6,000 y tu modelo ₡1,501.

No sé cuál de los dos está bien. Te pido tu lectura.

**`h9pasan.py`:**
- Falla con `7ebd3dd` y con `b1df720`. Pasa con `0cce85a`, con `35a8680` y con `9d6ad5e`.
- tail1: «Esa plata va a» pasa de Moto Verde a Banco Azul.
- tail2: pasa de Banco Azul a Moto Verde.
- pasan26: pasa de ₡8,000 a ₡182,000.
- sobre1: pasa de ₡5,000 a ₡25,000.

**Ojo con tail1.** El nombre cambió, pero «Pagás ₡1,041 menos de intereses» quedó igual. Puede ser porque Banco Azul y Moto Verde tienen la misma tasa; no lo comprobé. En tail2 el ahorro sí cambió (de ₡1,593 a ₡930).

**Suite de App sobre `35a8680`:** 76 corridas (64 con la letra del contenedor y 10 de medidas con la angosta), todas salen con 0.
- `v761rev`: 214 de 214.
- `cazatest`: 0 escenarios con diferencias.
- `v729test` pasa.

## Lo que encontró la revisión independiente de App (para que lo mires si toca la matemática)

1. **Con `first`, el mes 1 hace `continue` y `ord1` queda vacío.** Pasa igual si el plan no alcanza (short) o si todo está en cero: ahí `wiOrder` usa el orden de la base, como antes. `wiOrder` ordena con `simulate(E, …, {firstLess, int1})` y `targetDebt` con `monthSplit(F, bud1(…))`. Solo pueden dar distinto con `bud1` por debajo de los mínimos.
2. **Con `e5.q`, si `firstToFall(Z…)` da null, `fz` cae en `f`, que es de W.** Entonces `Z.indexOf(fz)` da −1, y `wizGotMore` y `spz.amount` cuentan mal. Viene de antes. No se reprodujo.
3. **`cazatest`, tanda desde 5000:** con `fechaquieta_ref` arreglado, 5042 da 0 diferencias. Queda la semilla 5026 (filas del paso 5, de `cazamodelo`: Tarjeta 2 con el saldo corregido a mano y ₡200 de interés anotado). Nadie la ha investigado. Esa tanda no se había corrido de ese tamaño, así que no sé desde cuándo falla.

## No comprobado

iPhone, Safari y SF Pro.
