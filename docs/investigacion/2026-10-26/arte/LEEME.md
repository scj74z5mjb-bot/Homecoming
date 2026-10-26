# Arte de las tarjetas grandes (spec 6r.7, v7.66.2) · fotos antes y después

- **antes/**: la v7.66.1 tal como estaba en la rama proto/v7662 antes de este cambio (commit 9f98a74): reloj de arena, billetera y la ventana de noche de antes.
- **despues/**: la v7.66.2 con el arte nuevo (rama proto/v7662, commit 515f14b): carreta en Deudas, repisa con el chanchito en Tu plata, ventana A de noche en Hoy.

Cómo se sacaron:
- Con los datos de ejemplo («base», Ajustes › Datos de ejemplo), sin nombre, reloj fijo en el 2 oct 2026, 10:00 hora de Costa Rica.
- A 2× (cada foto mide el doble de los px de la pantalla). Sin movimiento.
- El aviso «Logro nuevo: Tu plan armado», que sale al cargar el ejemplo, se escondió para que no tape la pantalla.
- Con `fotos.py`: `python fotos.py <carpeta app> <carpeta salida>`.

| Archivo | Qué es |
|---|---|
| `hoy-440x956-dia/noche`, `hoy-320x568-dia/noche` | Hoy, la tarjeta del pago. De día no cambia; de noche, la ventana A |
| `deudas-440x956-…`, `deudas-320x568-…` | Deudas, «Debés en total»: la carreta en vez del reloj de arena |
| `tuplata-440x956-…`, `tuplata-320x568-…` | Tu plata, «Lo que te queda»: la repisa de borde a borde, sin tiras (antes: billetera con tiras a los lados) |
| `bienvenida-paso5-390x844-…` | Otro uso de `hourglass`: la bienvenida, paso 4 de 4 («¿Cómo es tu semana de trabajo?»). Ahora sale la carreta chica, como un cuadrito con fondo. **Para Wilmer: no se tocó.** |
| `hoja-por-dia-390x844-…`, `hoja-mover-390x844-…`, `hoja-basicos-390x844-…` | Otros usos de `wallet`: el dibujo chico arriba a la derecha de las hojas «Por día», «Qué podés mover» y «Lo básico». Ahora sale la repisa entera en chiquito (muchos frascos, se lee poco). **Para Wilmer: no se tocó.** |

La letra es la del contenedor (Chromium en Linux), no SF Pro: **no comprobado en iPhone**.
