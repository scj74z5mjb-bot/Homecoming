# La v7.87 publicada: nota E, pruebas al día y medianoche.py · Revisión, 2 nov 2026, 00:16Z

**Pedido.** La directora, 1 nov 23:13:21Z: correr la sonda de la nota E y las pruebas gratis, v780 y v770 sobre `beta-prueba` @ 1d030a22, y revisar `pruebas/v787/medianoche.py` con los 3 mutantes. El pedido viene de Wil, 22:53:00Z: «gastémoslo». Solo leí.

## Veredicto

**Nada bloquea. La v7.87 publicada es el código que revisé el 1 nov, y sus pruebas ya están al día.**

## Lo que comprobé

| Prueba | Resultado |
|---|---|
| `app/index.html` y `app/sw.js` de 1d030a22 contra ce596867 (lo revisado en la nota E) | iguales byte por byte (md5 54ce8442 y cf6c4b67, caché `homecoming-v7.87`) |
| `v787/gratis.py` (11 casos) | PASA, 102.311 comprobaciones, 0 errores de consola. El B1 del 1 nov quedó resuelto |
| `v780test.py` | PASA (con c10 al día) |
| `v770test.py` | PASA (con t70-r10b al día) |
| `v787/medianoche.py` | PASA, 8 de 8 relojes |
| Mi sonda: `casos_fijos_c.py` | 15 de 15 casos iguales al modelo, con la hoja; 0 errores |
| Mi sonda: `toggle_v787c.py` + `compara_v787c.py`, 112 estados | 0 diferencias contra el modelo; PRO prendido = PRO apagado; la suma cuadra; 0 errores de consola |
| Mi sonda: `frases_c.py` | 0 fallas |

## La prueba nueva contra los mutantes

| Mutante | g11 (`gratis.py`) | `medianoche.py` |
|---|---|---|
| mE1 · G1 cuenta hasta el 16 | **lo atrapa** («₡50,000 el 16, hoy el 16» y «pago el 15, hoy el 16») | no (no es su trabajo) |
| mE2 · G1 sin los gastos del mes pasado | **lo atrapa** («pago el 24, ₡80,000 el 26 sep» y el caso «revisión (b)») | no |
| mE3 · la segunda caja con todo «Otros» en el nombre | **lo atrapa** (caso «revisión (c)» y estados al azar) | no |
| mU · `proQuin` toma la fecha UTC (lo hice yo) | no (g11 usa siempre las 10:00) | **lo atrapa**: 5 de 8 relojes, lo mismo que dice App |

Entre las dos pruebas cubren los cuatro errores. Cada una falla por la razón correcta: la lista de fallas nombra el caso y el número esperado, no un error del script.

## medianoche.py, leída (es la segunda revisión que faltaba)

App dijo que los arreglos que pidió Fable no tenían segunda revisión. Los revisé:
- **Cambio de mes.** Los tres casos están bien según 6ad.2. Con pago el 30, el 31 oct cae en la segunda quincena (G2): Primera ₡100,000 y Segunda −₡150,000. El 1 nov a las 00:00 CR es la primera quincena: Primera −₡200,000 y sale «no alcanza».
- **La frase se lee debajo de las cajitas** (`#pfQPh`) cuando debe salir. Cuando no debe salir, se busca en toda la página.
- **Segunda exacta.** Compara el monto seguido de un espacio, así que «₡150,000» no pasa por «₡150,0001».

Dos notas, ninguna bloquea:
- **M1.** El caso `1nov_00h00_cr` fija la regla de hoy: un gasto del 31 oct entra en «Del 1 al 15» de noviembre cuando el pago es el 30. Es la N1 de la nota E, y su tarjeta sigue abierta para Wil. Si Wil la cambia, este caso cambia con ella.
- **M2.** Guarda `hoy_en_la_app` pero no lo comprueba. No hace falta, porque lo que se mide son las cajitas y la frase.

## Archivos

Logs y guion (`corre.sh`): `/mnt/project-files/revision/v787-publicada-pruebas/`. Los mutantes mE1–mE3 son los de `v787-nota-e-pruebas/`. mU es `index.html` con `const hoy=localISO()` cambiado por `const hoy=new Date().toISOString().slice(0,10)`, solo dentro de `proQuin`.

Llamadas (modelo claude-opus-5-5, esfuerzo xhigh, sin subagentes): la corrida es toolu_0139cuVyiSYYr1KqaQ7EL6tQ (23:15:46Z a 00:14:40Z).

## Fuentes

- `beta-prueba` @ 1d030a22 y ce596867 (git). Primarias.
- `pruebas/v787/LEEME.md`, de App. Lo usé para saber qué afirma App de su prueba, y lo comprobé corriendo cada cosa.
- El spec 6ad.2 en 1d030a22. Es la regla contra la que leí los casos de medianoche.

## Cómo llegué aquí

Como `index.html` es idéntico a ce596867, el resultado de 840 estados del 1 nov sigue valiendo. Esta vez corrí 112 estados y 15 casos solo para confirmar que la copia y el entorno están bien. Pesé más los mutantes, porque muestran que la prueba puede fallar. No probé un mutante con la fecha UTC fuera de `proQuin` (por ejemplo, en `bgState`). Supongo que medianoche también lo atraparía, pero no lo comprobé. Nada de esto se probó en un iPhone.
