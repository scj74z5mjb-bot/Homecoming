# Revisión 2 de 6t (34b7f1a) · 28 oct 2026

`r6t_regla.py` es la de `../` con la regla de 6t.2 b: un gasto marcado 1 o 2 meses después de su mes de cobro cuenta para el cobro que pasó, salvo `y.next = 1` («El próximo»). Ese es el dato que propone el revisor. El grupo nuevo `regla_6t2b_gracia` decide la salida. `GRACIA=2` por defecto. Se corre igual que la de `../`, con `REGLA_DEUDAS=mes`, que es lo que eligió Wil.

## La copia «gracia»

Es la app de la v7.70.1 con una sola línea cambiada en `yearlyMonthly`:

```
(((y.once&&y.paid)||(!y.once&&y.paid&&(()=>{const M=y.month,pm=+String(y.paid).slice(5,7),py=+String(y.paid).slice(0,4),k=(pm-M+12)%12;return (py+(pm>M?1:0)-((k>=1&&k<=2&&!y.next)?1:0))===yrNextYear(y);})()))?0:Math.round(y.amount/12))
```

No es la construcción de App: solo sirve para probar la regla.

## Salidas (600 estados, semilla 628)

| Archivo | Versión | Resultado |
|---|---|---|
| `mio_gracia.json` | copia «gracia» | 6t.2 y 6t.2 b pasan: 0 de 600, 0 de 9 y 0 de 3 |
| `mio_escrita.json` | copia de 6t.2 sin gracia | falla 174 de 600 y 2 de 3 |
| `mio_v7701.json` | v7.70.1 | falla 103, 4 y 1 |

En las tres, `regla_6t1_pantalla` falla porque 6t.1 no está construida.
